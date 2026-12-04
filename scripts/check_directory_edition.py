#!/usr/bin/env python3
"""Check directory/saas-sales-agents against the plugin directory's limits for
unverified organisations: no scripts or code files, <= 500 KiB of non-image files,
local links resolve. Usage: python3 scripts/check_directory_edition.py"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent / "directory" / "saas-sales-agents"
LIMIT = 500 * 1024
IMG = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
OK_EXT = {".md", ".json", ".txt", ".yaml", ".yml", ""}
bad, total = [], 0
for f in sorted(ROOT.rglob("*")):
    if f.is_dir() or f.name == ".DS_Store":
        continue
    rel = f.relative_to(ROOT)
    if f.suffix.lower() in IMG:
        continue
    total += f.stat().st_size
    if f.suffix.lower() not in OK_EXT:
        bad.append(f"not allowed: {rel}")
    t = f.read_text("utf-8")
    if t.startswith("#!"):
        bad.append(f"shebang: {rel}")
    if f.suffix == ".md":
        if re.search(r"\b(python3?|bash|node|npx|uv run|sh) [^\s`]*\.(py|sh|js)", t):
            bad.append(f"runs a script: {rel}")
        if re.search(r"(?i)keplaris|clickfortify|pedibee", t):
            bad.append(f"private name: {rel}")
        for m in re.finditer(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+\.md)", t):
            if not (ROOT / m.group(1)).exists():
                bad.append(f"missing {m.group(1)} (from {rel})")
        for m in re.finditer(r"\]\(((?!https?:|#|\$)[^)\s]+)\)", t):
            if not (f.parent / m.group(1)).exists():
                bad.append(f"broken link {m.group(1)} (from {rel})")
print(f"non-image bytes: {total:,} / {LIMIT:,} ({total/LIMIT:.0%})")
if total > LIMIT:
    bad.append("over the 500 KiB limit")
print("\n".join(bad) or "OK")
sys.exit(1 if bad else 0)
