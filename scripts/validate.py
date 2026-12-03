#!/usr/bin/env python3
"""Validate the saas-sales-agents plugin structure.

Checks, for every skill and agent:
  - SKILL.md frontmatter has name (matching the folder) and description
  - description is 500 characters or fewer
  - SKILL.md has a "Related playbooks" section (except sales-team, the router)
  - every references/... and scripts/... path mentioned in a skill exists
  - every ${CLAUDE_PLUGIN_ROOT}/... path mentioned anywhere exists
  - every sibling skill named in backticks in "Related playbooks" exists
  - evals/evals.json, when present, parses and follows the schema
  - no banned terms (crude labels, private project names)
  - agents have name, description and tools in frontmatter

Usage: python3 scripts/validate.py [plugin_root]
Exit code 0 when clean, 1 when any check fails.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent)
MAX_DESC = 500
BANNED = [r"\bretard", r"keplaris", r"clickfortify", r"pedibee"]
errors, warnings = [], []


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def err(path, msg):
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


skills_dir = ROOT / "skills"
skill_names = sorted(p.name for p in skills_dir.iterdir() if (p / "SKILL.md").exists())

for name in skill_names:
    sdir = skills_dir / name
    sk = sdir / "SKILL.md"
    text = sk.read_text()
    fm = frontmatter(text)
    if not fm:
        err(sk, "missing frontmatter")
        continue
    if fm.get("name") != name:
        err(sk, f"frontmatter name {fm.get('name')!r} does not match folder {name!r}")
    desc = fm.get("description", "")
    if not desc:
        err(sk, "missing description")
    elif len(desc) > MAX_DESC:
        err(sk, f"description is {len(desc)} chars (max {MAX_DESC})")
    if name != "sales-team" and "## Related playbooks" not in text:
        err(sk, "no '## Related playbooks' section")
    lines = text.count("\n")
    if lines > 400:
        warnings.append(f"{sk.relative_to(ROOT)}: {lines} lines (aim for under ~350)")

    # local reference/script links
    for f in [sk] + list(sdir.glob("references/*.md")):
        for rel in set(re.findall(r"(?<![\w/])((?:references|scripts)/[\w.\-]+\.(?:md|py|json|csv))", f.read_text())):
            if not (sdir / rel).exists():
                err(f, f"links to missing file {rel}")

    # sibling skills named in Related playbooks
    rel_sec = re.search(r"## Related playbooks\n(.*?)(?:\n## |\Z)", text, re.S)
    if rel_sec:
        for ref in re.findall(r"`([a-z][a-z0-9-]+)`", rel_sec.group(1)):
            if ref not in skill_names and not ref.startswith("sales:"):
                err(sk, f"Related playbooks names unknown skill `{ref}`")

    # evals
    ev = sdir / "evals" / "evals.json"
    if ev.exists():
        try:
            data = json.loads(ev.read_text())
            if data.get("skill") != name:
                err(ev, f"skill field {data.get('skill')!r} should be {name!r}")
            cases = data.get("cases", [])
            if len(cases) < 3:
                err(ev, f"only {len(cases)} cases (want 5-8)")
            ids = set()
            for c in cases:
                for key in ("id", "prompt", "should_trigger"):
                    if key not in c:
                        err(ev, f"case missing {key!r}: {str(c)[:60]}")
                if c.get("id") in ids:
                    err(ev, f"duplicate case id {c.get('id')!r}")
                ids.add(c.get("id"))
                if c.get("should_trigger") and not c.get("assertions"):
                    err(ev, f"case {c.get('id')!r} should trigger but has no assertions")
        except json.JSONDecodeError as e:
            err(ev, f"invalid JSON: {e}")
    else:
        warnings.append(f"skills/{name}: no evals/evals.json")

# agents
for ag in sorted((ROOT / "agents").glob("*.md")):
    fm = frontmatter(ag.read_text())
    if not fm:
        err(ag, "missing frontmatter")
        continue
    for key in ("name", "description", "tools"):
        if not fm.get(key):
            err(ag, f"missing {key}")
    if fm.get("name") != ag.stem:
        err(ag, f"name {fm.get('name')!r} does not match file name")

# plugin-root paths and banned terms everywhere
for f in list(ROOT.glob("skills/**/*.md")) + list(ROOT.glob("agents/*.md")) + [ROOT / "README.md", ROOT / "CREDITS.md"]:
    if not f.exists():
        continue
    t = f.read_text()
    for p in set(re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./\-]+[\w])", t)):
        if "<" in p or not (ROOT / p).exists():
            if "<" not in p:
                err(f, f"plugin path does not exist: {p}")
    for pat in BANNED:
        if re.search(pat, t, re.I):
            err(f, f"banned term matches /{pat}/")

for path in (ROOT / ".claude-plugin" / "plugin.json", ROOT / ".claude-plugin" / "marketplace.json"):
    try:
        json.loads(path.read_text())
    except Exception as e:
        err(path, f"invalid JSON: {e}")

print(f"{len(skill_names)} skills, {len(list((ROOT / 'agents').glob('*.md')))} agents checked")
for w in warnings:
    print("WARN ", w)
for e in errors:
    print("ERROR", e)
print("OK" if not errors else f"{len(errors)} error(s)")
sys.exit(1 if errors else 0)
