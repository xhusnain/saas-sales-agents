#!/usr/bin/env python3
"""Check a pipeline CSV export: flags per deal, coverage, weighted pipeline, win rate.

Reads any CRM opportunity export (Salesforce, HubSpot, Pipedrive, a spreadsheet) using
the file's own column headers. Python 3 standard library only; reads one local file,
makes no network calls and changes nothing.

USAGE
  python3 pipeline_calc.py deals.csv --today 2026-12-03 --target 250000 \
      --period-start 2026-10-01 --period-end 2026-12-31

COLUMNS (matched by header, case-insensitive; override with --map)
  name            deal / opportunity name                      (required)
  stage           current stage, including Closed Won / Lost   (required)
  amount          deal value                                   (required)
  close_date      expected or actual close date
  last_activity   date of last two-way contact or activity
  next_step       text of the next step (blank = missing)
  next_step_date  date of the next step
  contacts        number of buyer contacts engaged (single-thread check)
  stage_entered   date the deal entered its current stage (stage-age check)
  pushes          number of times the close date has moved
  owner           rep
  category        forecast category (Commit / Best case / Pipeline / Omitted)
  closed_date     date a closed deal was closed (win rate by period)

  --map "name=Opportunity Name,amount=ARR,last_activity=Last Contacted"

STAGES
  Closed stages are found by name: "won" -> won; "lost" -> lost; "no decision" or
  "no-decision" -> no decision. Override with --won-stages / --lost-stages /
  --nodecision-stages (comma-separated, exact names).
  --stage-order "Discovery,Qualified,Evaluation,Proposal,Commit" sets the open-stage
  order (used for the early-stage check, single-thread check and substitutes). Without
  it, the default B2B SaaS model from references/stage-model.md is matched by keyword.
  --weights "Discovery=0.1,Qualified=0.2,..." sets stage probabilities. Without it the
  script uses PLACEHOLDER weights and says so in the output.

FLAGS (defaults; scale with your cycle)
  stale            no activity for --stale-days (14)
  past close date  close_date before --today
  pushed           pushes >= --push-limit (2)
  no next step     next_step blank, or next_step_date before today
  single-threaded  contacts < --min-contacts (2), from the 2nd open stage on
  stuck            days in stage > --stuck-multiple (2) x the stage median. The median
                   comes from --stage-norms "Discovery=21,..." (days, from your closed
                   history) if given; otherwise from the open deals in this file, which
                   is a snapshot and is labelled as such. Stages with fewer than 3 deals
                   are not tested.
  early, near date close within --near-days (21) but stage in the first half of the order

WIN RATE
  Only closed deals count: won / (won + lost + no decision). Open deals are excluded.
  With --period-start/--period-end and a closed_date column, only deals closed in the
  period count. n is always printed.

SLIP SCENARIO
  --slip "Acme" recomputes commit, gap and coverage with that deal slipped/lost, and
  --shrink-to 20000 adds a shrink case. Lists substitutes: open, active within the stale
  window, closing in the period, at most one stage below commit, not flagged stale.

OTHER
  --date-format "%d/%m/%Y" if dates are not ISO (YYYY-MM-DD) or US (MM/DD/YYYY).
  --today defaults to the system date.
"""
import argparse
import csv
import datetime as dt
import statistics
import sys

SYNONYMS = {
    "name": ["name", "deal", "deal name", "opportunity", "opportunity name", "opp", "account"],
    "stage": ["stage", "deal stage", "opportunity stage", "status"],
    "amount": ["amount", "value", "deal value", "arr", "acv", "amount (usd)", "opportunity amount"],
    "close_date": ["close date", "close_date", "expected close date", "closing date", "close"],
    "last_activity": ["last activity", "last activity date", "last_activity", "last contacted",
                      "last contact", "last touch", "last activity at"],
    "next_step": ["next step", "next_step", "next steps"],
    "next_step_date": ["next step date", "next_step_date", "next activity date", "next meeting"],
    "contacts": ["contacts", "contacts engaged", "engaged contacts", "number of contacts",
                 "contact count", "stakeholders"],
    "stage_entered": ["stage entered", "stage_entered", "date entered stage", "stage date",
                      "in stage since", "stage change date"],
    "pushes": ["pushes", "close date changes", "push count", "times pushed", "slips"],
    "owner": ["owner", "deal owner", "opportunity owner", "rep", "ae"],
    "category": ["category", "forecast category", "forecast"],
    "closed_date": ["closed date", "closed_date", "date closed", "won date", "closed at"],
}

DEFAULT_STAGES = [  # (label, keywords, placeholder weight)
    ("Discovery", ["discover", "meeting", "intro"], 0.10),
    ("Qualified", ["qualif"], 0.20),
    ("Evaluation", ["evaluat", "demo", "trial", "pilot", "poc", "solution"], 0.35),
    ("Proposal", ["proposal", "quote", "pricing"], 0.55),
    ("Commit", ["commit", "negotiat", "contract", "legal", "procure", "verbal"], 0.80),
]

DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d", "%d %b %Y", "%b %d, %Y", "%Y-%m-%dT%H:%M:%S"]


def parse_date(s, fmt=None):
    s = (s or "").strip()
    if not s:
        return None
    fmts = [fmt] if fmt else DATE_FORMATS
    for f in fmts:
        try:
            return dt.datetime.strptime(s[:19] if "T" in s else s, f).date()
        except ValueError:
            continue
    return None


def parse_num(s):
    s = (s or "").strip().replace(",", "").replace("$", "").replace("£", "").replace("€", "")
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None


def money(x):
    return f"{x:,.0f}"


def pct(x):
    return f"{x * 100:.0f}%"


def parse_kv(s, cast=str):
    out = {}
    if not s:
        return out
    for part in s.split(","):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = cast(v.strip())
    return out


def build_columns(headers, overrides):
    lower = {h.strip().lower(): h for h in headers}
    cols = {}
    for key, syns in SYNONYMS.items():
        if key in overrides:
            if overrides[key] not in headers:
                sys.exit(f"--map: column '{overrides[key]}' not found. Headers: {', '.join(headers)}")
            cols[key] = overrides[key]
            continue
        for syn in syns:
            if syn in lower:
                cols[key] = lower[syn]
                break
    for req in ("name", "stage", "amount"):
        if req not in cols:
            sys.exit(f"Missing required column '{req}'. Use --map {req}=<header>. Headers: {', '.join(headers)}")
    return cols


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--map", default="")
    p.add_argument("--today")
    p.add_argument("--target", type=float)
    p.add_argument("--period-start")
    p.add_argument("--period-end")
    p.add_argument("--stage-order", default="")
    p.add_argument("--weights", default="")
    p.add_argument("--stage-norms", default="")
    p.add_argument("--won-stages", default="")
    p.add_argument("--lost-stages", default="")
    p.add_argument("--nodecision-stages", default="")
    p.add_argument("--commit-stages", default="", help="open stages that count as commit when no category column")
    p.add_argument("--stale-days", type=int, default=14)
    p.add_argument("--push-limit", type=int, default=2)
    p.add_argument("--min-contacts", type=int, default=2)
    p.add_argument("--stuck-multiple", type=float, default=2.0)
    p.add_argument("--near-days", type=int, default=21)
    p.add_argument("--slip", default="")
    p.add_argument("--shrink-to", type=float)
    p.add_argument("--date-format")
    a = p.parse_args()

    today = parse_date(a.today) if a.today else dt.date.today()
    pstart = parse_date(a.period_start) if a.period_start else None
    pend = parse_date(a.period_end) if a.period_end else None

    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        rows = list(reader)
    cols = build_columns(headers, parse_kv(a.map))

    def get(r, key):
        return r.get(cols[key], "") if key in cols else ""

    won_set = {s.strip().lower() for s in a.won_stages.split(",") if s.strip()}
    lost_set = {s.strip().lower() for s in a.lost_stages.split(",") if s.strip()}
    nd_set = {s.strip().lower() for s in a.nodecision_stages.split(",") if s.strip()}

    def status(stage):
        s = stage.strip().lower()
        if s in won_set or (not won_set and "won" in s):
            return "won"
        if s in nd_set or (not nd_set and ("no decision" in s or "no-decision" in s)):
            return "no_decision"
        if s in lost_set or (not lost_set and "lost" in s):
            return "lost"
        return "open"

    order = [s.strip() for s in a.stage_order.split(",") if s.strip()]
    user_weights = parse_kv(a.weights, float)
    placeholder_weights = not user_weights

    def stage_index(stage):
        """0-based position in the open-stage order, or None."""
        if order:
            low = [o.lower() for o in order]
            return low.index(stage.strip().lower()) if stage.strip().lower() in low else None
        s = stage.lower()
        for i, (_, kws, _) in enumerate(DEFAULT_STAGES):
            if any(k in s for k in kws):
                return i
        return None

    n_stages = len(order) if order else len(DEFAULT_STAGES)

    def weight(stage):
        if user_weights:
            for k, v in user_weights.items():
                if k.lower() == stage.strip().lower():
                    return v
            return None
        i = stage_index(stage)
        if i is None:
            return None
        if order:  # spread placeholder weights over the user's order
            return round(0.1 + 0.7 * i / max(1, n_stages - 1), 2)
        return DEFAULT_STAGES[i][2]

    commit_set = {s.strip().lower() for s in a.commit_stages.split(",") if s.strip()}

    def is_commit(d):
        if d["category"]:
            return d["category"].strip().lower() == "commit"
        if commit_set:
            return d["stage"].strip().lower() in commit_set
        i = stage_index(d["stage"])
        return i is not None and i == n_stages - 1

    deals = []
    for r in rows:
        d = {
            "name": get(r, "name").strip(),
            "stage": get(r, "stage").strip(),
            "amount": parse_num(get(r, "amount")) or 0.0,
            "close": parse_date(get(r, "close_date"), a.date_format),
            "last": parse_date(get(r, "last_activity"), a.date_format),
            "next": get(r, "next_step").strip(),
            "next_date": parse_date(get(r, "next_step_date"), a.date_format),
            "contacts": parse_num(get(r, "contacts")),
            "entered": parse_date(get(r, "stage_entered"), a.date_format),
            "pushes": parse_num(get(r, "pushes")),
            "owner": get(r, "owner").strip(),
            "category": get(r, "category").strip(),
            "closed": parse_date(get(r, "closed_date"), a.date_format),
        }
        if not d["name"] and not d["stage"]:
            continue
        d["status"] = status(d["stage"])
        deals.append(d)

    open_deals = [d for d in deals if d["status"] == "open"]
    closed = [d for d in deals if d["status"] != "open"]

    def in_period(date):
        if date is None:
            return False
        if pstart and date < pstart:
            return False
        if pend and date > pend:
            return False
        return True

    # Stage medians for the stuck test
    norms = parse_kv(a.stage_norms, float)
    snapshot_medians = {}
    by_stage = {}
    for d in open_deals:
        if d["entered"]:
            by_stage.setdefault(d["stage"], []).append((today - d["entered"]).days)
    for st, ages in by_stage.items():
        if len(ages) >= 3:
            snapshot_medians[st] = statistics.median(ages)

    def median_for(stage):
        for k, v in norms.items():
            if k.lower() == stage.lower():
                return v, "your history"
        if stage in snapshot_medians:
            return snapshot_medians[stage], "snapshot"
        return None, None

    missing_cols = [k for k in ("close_date", "last_activity", "next_step", "contacts", "stage_entered") if k not in cols]

    # Flags
    for d in open_deals:
        fl = []
        if d["last"] is not None and (today - d["last"]).days > a.stale_days:
            fl.append(f"stale {(today - d['last']).days}d")
        if d["close"] is not None and d["close"] < today:
            fl.append("past close date")
        if d["pushes"] is not None and d["pushes"] >= a.push_limit:
            fl.append(f"pushed {int(d['pushes'])}x")
        if "next_step" in cols or "next_step_date" in cols:
            if ("next_step" in cols and not d["next"]) or (d["next_date"] and d["next_date"] < today):
                fl.append("no next step")
        idx = stage_index(d["stage"])
        if d["contacts"] is not None and d["contacts"] < a.min_contacts and (idx is None or idx >= 1):
            fl.append("single-threaded")
        if d["entered"]:
            med, src = median_for(d["stage"])
            age = (today - d["entered"]).days
            d["age"] = age
            if med and age > a.stuck_multiple * med:
                fl.append(f"stuck {age}d vs median {med:.0f}d ({src})")
        if d["close"] is not None and 0 <= (d["close"] - today).days <= a.near_days and idx is not None and idx < n_stages / 2:
            fl.append("early stage, near close date")
        d["flags"] = fl

    out = []
    out.append(f"# Pipeline check ({a.csv}, as of {today.isoformat()})\n")
    out.append(f"Deals read: {len(deals)} ({len(open_deals)} open, {len(closed)} closed).")
    if missing_cols:
        out.append(f"Columns not found, so those checks were skipped: {', '.join(missing_cols)}.")
    unknown_stages = sorted({d['stage'] for d in open_deals if stage_index(d['stage']) is None})
    if unknown_stages:
        out.append(f"Open stages not in the stage order (no weight, no stage checks): {', '.join(unknown_stages)}.")
    out.append("")

    # Flags table
    flagged = [d for d in open_deals if d["flags"]]
    out.append(f"## Flags ({len(flagged)} of {len(open_deals)} open deals)\n")
    if flagged:
        out.append("| Deal | Owner | Stage | Amount | Close | Flags |")
        out.append("|---|---|---|---|---|---|")
        for d in sorted(flagged, key=lambda x: (-len(x["flags"]), -x["amount"])):
            out.append(f"| {d['name']} | {d['owner'] or '-'} | {d['stage']} | {money(d['amount'])} | "
                       f"{d['close'] or '-'} | {'; '.join(d['flags'])} |")
    else:
        out.append("No flags raised.")
    if any("snapshot" in f for d in open_deals for f in d["flags"]):
        out.append("\nStage medians marked 'snapshot' come from open deals in this file, not from closed "
                   "history; pass --stage-norms from your closed deals for a fair test.")
    out.append("")

    # Stage rollup
    out.append("## Open pipeline by stage\n")
    out.append("| Stage | Deals | Amount | Weight | Weighted |")
    out.append("|---|---|---|---|---|")
    stages_seen = sorted({d["stage"] for d in open_deals},
                         key=lambda s: (stage_index(s) if stage_index(s) is not None else 99, s))
    tot_amt = tot_w = 0.0
    for st in stages_seen:
        ds = [d for d in open_deals if d["stage"] == st]
        amt = sum(d["amount"] for d in ds)
        w = weight(st)
        wa = amt * w if w is not None else 0.0
        tot_amt += amt
        tot_w += wa
        out.append(f"| {st} | {len(ds)} | {money(amt)} | {pct(w) if w is not None else '-'} | {money(wa)} |")
    out.append(f"| **Total** | {len(open_deals)} | {money(tot_amt)} | | {money(tot_w)} |")
    if placeholder_weights:
        out.append("\nWeights are PLACEHOLDERS (stage-model.md section 4). Replace them with your own "
                   "stage-to-close rates via --weights.")
    out.append("")

    # Win rate
    def winrate(ds):
        w = sum(1 for d in ds if d["status"] == "won")
        l = sum(1 for d in ds if d["status"] == "lost")
        nd = sum(1 for d in ds if d["status"] == "no_decision")
        n = w + l + nd
        return w, l, nd, n

    wr_set = closed
    wr_note = "all closed deals in the file"
    if (pstart or pend) and "closed_date" in cols:
        wr_set = [d for d in closed if in_period(d["closed"])]
        wr_note = "deals closed in the period"
    w, l, nd, n = winrate(wr_set)
    out.append("## Win rate (closed deals only; open deals excluded)\n")
    if n:
        out.append(f"{w} won of n={n} closed ({wr_note}): win rate {pct(w / n)}. "
                   f"Lost to a rival or told no: {l}. No decision: {nd}.")
        if n < 10:
            out.append(f"n={n} is small: treat this rate as an anecdote, not a planning figure.")
        out.append(f"Coverage multiple implied by this win rate: about {1 / (w / n):.1f}x." if w else
                   "No wins in the sample, so no coverage multiple can be derived.")
    else:
        out.append("No closed deals in the file, so no win rate. Do not compute one from open deals.")
    out.append("")

    # Coverage and slip
    if a.target is not None:
        out.append("## Coverage against target\n")
        won_period = [d for d in deals if d["status"] == "won" and
                      in_period(d["closed"] if d["closed"] else d["close"])] if (pstart or pend) else \
            [d for d in deals if d["status"] == "won"]
        won_amt = sum(d["amount"] for d in won_period)
        open_period = [d for d in open_deals if (in_period(d["close"]) if (pstart or pend) else True)]

        def summary(ds, won_amount):
            gap = max(0.0, a.target - won_amount)
            raw = sum(d["amount"] for d in ds)
            wtd = sum(d["amount"] * (weight(d["stage"]) or 0) for d in ds)
            adj = sum(d["amount"] for d in ds if not any(
                f.startswith(("stale", "pushed", "single-threaded", "past close")) for f in d["flags"]))
            commit = sum(d["amount"] for d in ds if is_commit(d))
            return gap, raw, wtd, adj, commit

        def cov(x, gap):
            return "met" if gap == 0 else f"{x / gap:.1f}x"

        gap, raw, wtd, adj, commit = summary(open_period, won_amt)
        period_txt = (f"Period {pstart or 'start'} to {pend or 'end'}" if (pstart or pend)
                      else "No period set, so all open deals and all wins count")
        out.append(f"{period_txt}. Target {money(a.target)}; closed won {money(won_amt)}; "
                   f"remaining gap {money(gap)}.\n")
        out.append("| Measure | Amount | Coverage of gap |")
        out.append("|---|---|---|")
        out.append(f"| Raw open pipeline closing in period | {money(raw)} | {cov(raw, gap)} |")
        out.append(f"| Weighted{' (placeholder weights)' if placeholder_weights else ''} | {money(wtd)} | {cov(wtd, gap)} |")
        out.append(f"| Adjusted (minus stale, pushed, single-threaded, past-date) | {money(adj)} | {cov(adj, gap)} |")
        out.append(f"| Commit | {money(commit)} | {cov(commit, gap)} |")
        out.append("\nRule of thumb: required coverage is about 1 / win rate; 3x is a common heuristic "
                   "when no history exists.")
        top = max(open_period, key=lambda d: d["amount"], default=None)
        if top and raw and top["amount"] / raw > 0.3:
            out.append(f"Concentration: {top['name']} is {pct(top['amount'] / raw)} of the period's open pipeline.")
        out.append("")

        if a.slip:
            target_deals = [d for d in open_period if a.slip.lower() in d["name"].lower()]
            out.append(f"## Slip scenario: '{a.slip}'\n")
            if not target_deals:
                out.append("No open deal closing in the period matches that name.")
            else:
                sd = target_deals[0]
                rest = [d for d in open_period if d is not sd]
                out.append("| Case | Commit | Raw pipeline | Gap | Raw coverage |")
                out.append("|---|---|---|---|---|")
                out.append(f"| As forecast | {money(commit)} | {money(raw)} | {money(gap)} | {cov(raw, gap)} |")
                g2, r2, _, _, c2 = summary(rest, won_amt)
                out.append(f"| {sd['name']} slips or is lost | {money(c2)} | {money(r2)} | {money(g2)} | {cov(r2, g2)} |")
                if a.shrink_to is not None:
                    shr = dict(sd)
                    shr["amount"] = a.shrink_to
                    g3, r3, _, _, c3 = summary(rest + [shr], won_amt)
                    out.append(f"| {sd['name']} shrinks to {money(a.shrink_to)} | {money(c3)} | {money(r3)} | "
                               f"{money(g3)} | {cov(r3, g3)} |")
                ci = n_stages - 1
                subs = [d for d in rest if not is_commit(d)
                        and d["last"] is not None and (today - d["last"]).days <= a.stale_days
                        and stage_index(d["stage"]) is not None and stage_index(d["stage"]) >= ci - 1
                        and not any(f.startswith("stale") for f in d["flags"])]
                out.append("")
                if subs:
                    out.append("Realistic substitutes (active, closing in period, one stage below commit):")
                    for d in sorted(subs, key=lambda x: -x["amount"]):
                        out.append(f"- {d['name']} ({d['stage']}, {money(d['amount'])}, close {d['close']})")
                else:
                    out.append("No realistic substitute: nothing active, in period and one stage from commit. "
                               "Deals needing more than one stage advance in under two weeks do not count.")
                out.append("")

    out.append("Assumptions: thresholds are defaults (stale %d days, push limit %d, min contacts %d, "
               "stuck at %.0fx median, near-date %d days); flags are prompts to check the evidence, not verdicts."
               % (a.stale_days, a.push_limit, a.min_contacts, a.stuck_multiple, a.near_days))
    print("\n".join(out))


if __name__ == "__main__":
    main()
