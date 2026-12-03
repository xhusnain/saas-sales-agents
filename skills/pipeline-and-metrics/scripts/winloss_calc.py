#!/usr/bin/env python3
"""Win/loss cuts from a closed-deals CSV export, with n on every number.

Python 3 standard library only. Reads one local file, makes no network calls, changes
nothing.

USAGE
  python3 winloss_calc.py closed_deals.csv --by "Segment,Lead Source,Owner,Competitor"

COLUMNS (matched by header, case-insensitive; override with --map)
  name          deal name
  outcome       outcome or stage, e.g. Closed Won / Closed Lost / No Decision   (required)
  amount        deal value
  created       date the opportunity was created (cycle length)
  closed_date   date it was closed (cycle length, --since/--until filter)
  loss_stage    last open stage before the deal closed (where losses end)
  reason        primary win or loss reason

  --map "outcome=Stage,reason=Closed Lost Reason,loss_stage=Stage Before Close"

OUTCOMES
  Classified from the outcome text: contains "won" -> won; "no decision", "no-decision",
  "status quo" -> no decision; "no fit" or "disqualif" -> lost: no fit; other "lost" ->
  lost to rival / told no. Anything else is treated as OPEN and excluded (counted and
  reported, never used in a rate).

OUTPUT
  - outcome split and win rate, with and without no decision (closed deals only)
  - win rate by each --by column, with n; cuts with n < --min-n (default 10) are
    labelled "anecdote"
  - where lost and no-decision deals ended (loss_stage), as x of n
  - median cycle days and median amount: won vs lost vs no decision
  - reason counts per outcome, as x of n

OPTIONS
  --by        comma-separated column names to cut by
  --min-n     n below which a cut is labelled an anecdote (default 10)
  --since / --until   only deals with closed_date in this range (YYYY-MM-DD)
  --date-format       if dates are not ISO or US format
"""
import argparse
import csv
import datetime as dt
import statistics
import sys

SYNONYMS = {
    "name": ["name", "deal", "deal name", "opportunity", "opportunity name", "account"],
    "outcome": ["outcome", "result", "stage", "deal stage", "status", "won/lost"],
    "amount": ["amount", "value", "deal value", "arr", "acv"],
    "created": ["created", "created date", "create date", "date created", "opened"],
    "closed_date": ["closed date", "closed_date", "close date", "date closed", "closed"],
    "loss_stage": ["loss stage", "loss_stage", "stage lost", "stage before close", "last stage",
                   "lost at stage"],
    "reason": ["reason", "primary reason", "loss reason", "win/loss reason", "closed lost reason",
               "closed reason"],
}
FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d", "%d %b %Y", "%b %d, %Y"]
LABELS = {"won": "Won", "lost": "Lost to rival / told no", "no_fit": "Lost: no fit",
          "no_decision": "No decision"}


def pdate(s, fmt=None):
    s = (s or "").strip()[:10] if (s or "").strip()[:4].isdigit() else (s or "").strip()
    if not s:
        return None
    for f in ([fmt] if fmt else FORMATS):
        try:
            return dt.datetime.strptime(s, f).date()
        except ValueError:
            pass
    return None


def pnum(s):
    s = (s or "").replace(",", "").replace("$", "").replace("£", "").replace("€", "").strip()
    try:
        return float(s) if s else None
    except ValueError:
        return None


def classify(text):
    t = (text or "").strip().lower()
    if "won" in t:
        return "won"
    if "no decision" in t or "no-decision" in t or "status quo" in t or "nodecision" in t:
        return "no_decision"
    if "no fit" in t or "disqualif" in t:
        return "no_fit"
    if "lost" in t:
        return "lost"
    return "open"


def rate(won, n):
    return f"{won / n * 100:.0f}%" if n else "-"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--map", default="")
    p.add_argument("--by", default="")
    p.add_argument("--min-n", type=int, default=10)
    p.add_argument("--since")
    p.add_argument("--until")
    p.add_argument("--date-format")
    a = p.parse_args()

    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        headers = r.fieldnames or []
        rows = list(r)
    lower = {h.strip().lower(): h for h in headers}
    over = dict(kv.split("=", 1) for kv in a.map.split(",") if "=" in kv)
    over = {k.strip(): v.strip() for k, v in over.items()}
    cols = {}
    for key, syns in SYNONYMS.items():
        if key in over:
            if over[key] not in headers:
                sys.exit(f"--map: column '{over[key]}' not found. Headers: {', '.join(headers)}")
            cols[key] = over[key]
        else:
            for s in syns:
                if s in lower:
                    cols[key] = lower[s]
                    break
    if "outcome" not in cols:
        sys.exit(f"Missing outcome column. Use --map outcome=<header>. Headers: {', '.join(headers)}")
    by = [b.strip() for b in a.by.split(",") if b.strip()]
    for b in by:
        if b not in headers:
            sys.exit(f"--by: column '{b}' not found. Headers: {', '.join(headers)}")

    since = pdate(a.since) if a.since else None
    until = pdate(a.until) if a.until else None

    def g(row, k):
        return row.get(cols[k], "") if k in cols else ""

    deals, open_count, filtered = [], 0, 0
    for row in rows:
        oc = classify(g(row, "outcome"))
        if oc == "open":
            open_count += 1
            continue
        closed = pdate(g(row, "closed_date"), a.date_format)
        if (since and (closed is None or closed < since)) or (until and (closed is None or closed > until)):
            filtered += 1
            continue
        created = pdate(g(row, "created"), a.date_format)
        deals.append({
            "row": row, "outcome": oc, "amount": pnum(g(row, "amount")),
            "cycle": (closed - created).days if closed and created else None,
            "loss_stage": g(row, "loss_stage").strip(), "reason": g(row, "reason").strip(),
        })

    out = [f"# Win/loss cuts ({a.csv})\n"]
    n = len(deals)
    out.append(f"Closed deals analysed: n={n}. Open deals excluded: {open_count}."
               + (f" Outside the date range: {filtered}." if filtered else ""))
    missing = [k for k in ("amount", "created", "closed_date", "loss_stage", "reason") if k not in cols]
    if missing:
        out.append(f"Columns not found, so those cuts were skipped: {', '.join(missing)}.")
    if not n:
        out.append("\nNo closed deals: nothing to compute. A win rate cannot come from open deals.")
        print("\n".join(out))
        return
    if n < a.min_n:
        out.append(f"n={n} is below {a.min_n}: every rate below is an anecdote, not a finding.")
    out.append("")

    cnt = {k: sum(1 for d in deals if d["outcome"] == k) for k in LABELS}
    won = cnt["won"]
    out.append("## Outcomes\n")
    out.append("| Outcome | Count | Share |")
    out.append("|---|---|---|")
    for k, lab in LABELS.items():
        out.append(f"| {lab} | {cnt[k]} of {n} | {rate(cnt[k], n)} |")
    excl = n - cnt["no_decision"]
    out.append(f"\nWin rate including no decision: {rate(won, n)} ({won} of {n}).")
    out.append(f"Win rate excluding no decision: {rate(won, excl)} ({won} of {excl}).")
    out.append("")

    for b in by:
        groups = {}
        for d in deals:
            groups.setdefault(d["row"].get(b, "").strip() or "(blank)", []).append(d)
        out.append(f"## Win rate by {b}\n")
        out.append("| " + b + " | Won | Lost | No fit | No decision | n | Win rate | Note |")
        out.append("|---|---|---|---|---|---|---|---|")
        for key, ds in sorted(groups.items(), key=lambda kv: -len(kv[1])):
            c = {k: sum(1 for d in ds if d["outcome"] == k) for k in LABELS}
            note = "anecdote" if len(ds) < a.min_n else ""
            out.append(f"| {key} | {c['won']} | {c['lost']} | {c['no_fit']} | {c['no_decision']} | "
                       f"{len(ds)} | {rate(c['won'], len(ds))} | {note} |")
        out.append("")

    if "loss_stage" in cols:
        for k in ("lost", "no_fit", "no_decision"):
            ds = [d for d in deals if d["outcome"] == k]
            if not ds:
                continue
            st = {}
            for d in ds:
                st[d["loss_stage"] or "(blank)"] = st.get(d["loss_stage"] or "(blank)", 0) + 1
            out.append(f"## Where '{LABELS[k]}' deals ended (n={len(ds)})\n")
            for s, c in sorted(st.items(), key=lambda kv: -kv[1]):
                out.append(f"- {s}: {c} of {len(ds)}")
            out.append("")

    if "amount" in cols or ("created" in cols and "closed_date" in cols):
        out.append("## Cycle length and size by outcome\n")
        out.append("| Outcome | n | Median cycle (days) | Median amount |")
        out.append("|---|---|---|---|")
        for k, lab in LABELS.items():
            ds = [d for d in deals if d["outcome"] == k]
            if not ds:
                continue
            cy = [d["cycle"] for d in ds if d["cycle"] is not None]
            am = [d["amount"] for d in ds if d["amount"] is not None]
            cy_txt = f"{statistics.median(cy):.0f} (n={len(cy)})" if cy else "-"
            am_txt = f"{statistics.median(am):,.0f} (n={len(am)})" if am else "-"
            out.append(f"| {lab} | {len(ds)} | {cy_txt} | {am_txt} |")
        out.append("")

    if "reason" in cols:
        for k, lab in LABELS.items():
            ds = [d for d in deals if d["outcome"] == k]
            if not ds:
                continue
            rc = {}
            for d in ds:
                rc[d["reason"] or "(no reason recorded)"] = rc.get(d["reason"] or "(no reason recorded)", 0) + 1
            out.append(f"## Reasons: {lab} (n={len(ds)})\n")
            for s, c in sorted(rc.items(), key=lambda kv: -kv[1]):
                out.append(f"- {s}: {c} of {len(ds)}")
            out.append("")
        out.append("CRM reasons are usually rep-entered and skew to price and timing; check the top "
                   "reasons against calls or buyer interviews before acting (references/win-loss.md).")

    print("\n".join(out))


if __name__ == "__main__":
    main()
