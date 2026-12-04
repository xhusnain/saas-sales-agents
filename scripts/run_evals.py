#!/usr/bin/env python3
"""Run the plugin's evals with the Claude Code CLI.

For each case in skills/*/evals/evals.json:
  1. Runs `claude -p <prompt> --plugin-dir <repo>` and records which skills Claude
     loaded (Skill tool calls) and its final answer.
  2. Trigger check: a case with should_trigger=true passes when this skill was loaded;
     should_trigger=false passes when it was not.
  3. Assertion check (should_trigger cases only): a second, separate `claude -p` call
     grades the answer against each assertion and returns pass/fail with a reason.

Results go to evals/results/<timestamp>.json and a summary table is printed.

Usage:
  python3 scripts/run_evals.py                      # all skills
  python3 scripts/run_evals.py --skill cold-email   # one skill (repeatable)
  python3 scripts/run_evals.py --trigger-only       # skip grading (cheaper)
  python3 scripts/run_evals.py --model sonnet --judge-model sonnet --jobs 4
  python3 scripts/run_evals.py --crowded DIR        # also load other plugins from DIR,
                                                    # to test triggering next to other packs

Needs the `claude` CLI, logged in or with ANTHROPIC_API_KEY set. Each case costs one
or two model calls; run --trigger-only or --skill first to keep costs down.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT  # plugin folder under test; --plugin to test another (e.g. directory/saas-sales-agents)
PLUGIN = "saas-sales-agents"

JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "results": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "assertion": {"type": "string"},
                    "pass": {"type": "boolean"},
                    "reason": {"type": "string"},
                },
                "required": ["assertion", "pass", "reason"],
            },
        }
    },
    "required": ["results"],
}


def run_case(prompt, args):
    cmd = ["claude", "-p", prompt, "--plugin-dir", str(PLUGIN), "--add-dir", str(PLUGIN), "--output-format", "stream-json",
           "--verbose", "--no-session-persistence", "--max-turns", str(args.max_turns),
           "--permission-mode", "acceptEdits", "--disallowedTools", "Bash,NotebookEdit"]
    if args.model:
        cmd += ["--model", args.model]
    for d in args.crowded or []:
        cmd += ["--plugin-dir", d]
    # Each case runs in a fresh empty folder, so file writes (e.g. .agents/sales-context.md)
    # are harmless and Claude cannot read this repo directly instead of loading the skill.
    with tempfile.TemporaryDirectory(prefix="ssa-eval-") as work:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=args.timeout, cwd=work)
    skills, answer = [], ""
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "assistant":
            for block in ev.get("message", {}).get("content", []):
                if block.get("type") == "tool_use" and block.get("name") == "Skill":
                    skills.append(str(block.get("input", {}).get("skill", "")))
        if ev.get("type") == "result":
            answer = ev.get("result", "") or answer
    return skills, answer, proc.stderr[-500:]


def judge(prompt, answer, assertions, args):
    instr = (
        "You are grading an AI sales assistant's answer. For each assertion, decide strictly "
        "whether the answer satisfies it. Quote or point to the evidence in the reason.\n\n"
        f"USER REQUEST:\n{prompt}\n\nANSWER:\n{answer}\n\nASSERTIONS:\n"
        + "\n".join(f"- {a}" for a in assertions)
    )
    cmd = ["claude", "-p", instr, "--output-format", "json", "--no-session-persistence",
           "--json-schema", json.dumps(JUDGE_SCHEMA), "--max-turns", "2", "--tools", ""]
    if args.judge_model:
        cmd += ["--model", args.judge_model]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=args.timeout)
    try:
        out = json.loads(proc.stdout)
        data = out.get("structured_output") or json.loads(out.get("result", "{}"))
        return data.get("results", [])
    except Exception:
        return [{"assertion": a, "pass": False, "reason": "judge failed: " + proc.stderr[-200:]} for a in assertions]


def evaluate(skill, case, args):
    try:
        loaded, answer, stderr = run_case(case["prompt"], args)
    except subprocess.TimeoutExpired:
        return {"skill": skill, "id": case["id"], "error": "timeout"}
    hit = any(s.split(":")[-1] == skill for s in loaded)
    trigger_ok = hit if case["should_trigger"] else not hit
    res = {"skill": skill, "id": case["id"], "should_trigger": case["should_trigger"],
           "loaded": loaded, "trigger_ok": trigger_ok, "answer": answer}
    if case["should_trigger"] and not args.trigger_only and case.get("assertions"):
        res["assertions"] = judge(case["prompt"], answer, case["assertions"], args)
    if not answer:
        res["stderr"] = stderr
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skill", action="append", help="only these skills")
    ap.add_argument("--trigger-only", action="store_true")
    ap.add_argument("--model", default=None, help="model for the answering run")
    ap.add_argument("--judge-model", default="sonnet")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--max-turns", type=int, default=8)
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--plugin", default=None, help="plugin folder to test (default: repo root); evals still come from skills/*/evals")
    ap.add_argument("--crowded", action="append", help="extra plugin dir(s) to load alongside")
    args = ap.parse_args()
    global PLUGIN
    if args.plugin:
        PLUGIN = (ROOT / args.plugin).resolve()

    jobs = []
    for ev in sorted(ROOT.glob("skills/*/evals/evals.json")):
        data = json.loads(ev.read_text())
        if args.skill and data["skill"] not in args.skill:
            continue
        jobs += [(data["skill"], c) for c in data["cases"]]
    if not jobs:
        sys.exit("no eval cases found")
    print(f"running {len(jobs)} cases with {args.jobs} workers...")

    results = []
    with cf.ThreadPoolExecutor(args.jobs) as ex:
        futs = [ex.submit(evaluate, s, c, args) for s, c in jobs]
        for f in cf.as_completed(futs):
            r = f.result()
            results.append(r)
            a = r.get("assertions") or []
            mark = "ERR " if "error" in r else ("ok  " if r["trigger_ok"] else "MISS")
            print(f"{mark} {r['skill']:<24} {r['id']:<28} assertions {sum(x['pass'] for x in a)}/{len(a)}")

    out_dir = ROOT / "evals" / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{dt.datetime.now():%Y%m%d-%H%M%S}.json"
    out.write_text(json.dumps(results, indent=2))

    summary = {}
    for r in results:
        s = summary.setdefault(r["skill"], {"cases": 0, "trigger_ok": 0, "a_pass": 0, "a_total": 0})
        s["cases"] += 1
        s["trigger_ok"] += int(r.get("trigger_ok", False))
        for a in r.get("assertions") or []:
            s["a_total"] += 1
            s["a_pass"] += int(a["pass"])
    print("\n| Skill | Trigger | Assertions |\n|---|---|---|")
    tt = ta = tp = tc = 0
    for k in sorted(summary):
        s = summary[k]
        tc += s["cases"]; tt += s["trigger_ok"]; tp += s["a_pass"]; ta += s["a_total"]
        print(f"| {k} | {s['trigger_ok']}/{s['cases']} | {s['a_pass']}/{s['a_total']} |")
    print(f"| **Total** | {tt}/{tc} | {tp}/{ta} |\n\nfull results: {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
