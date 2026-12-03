#!/usr/bin/env python3
"""Size a cold-email sending setup: target volume -> inboxes, domains, reserve, ramp.

Plain arithmetic, no network, nothing is bought or changed.

Inputs (give ONE way of stating volume):
  --daily-sends N            cold emails you want to send per sending day (all steps)
  --new-leads N --steps S    new leads started per sending day x emails per lead
  --monthly-sends N          emails per month (divided by --days-per-month)

Assumptions you can change (defaults are planning assumptions, not laws):
  --per-inbox-cap 30         cold sends per inbox per day once fully ramped
                             (common practice: ~30 for Google / Microsoft inboxes,
                             lower, ~15, for cheap reseller SMTP inboxes)
  --inboxes-per-domain 2     2-3 is common; start at 2
  --reserve 0.25             extra warmed capacity kept ready, as a share of the goal
                             (operators use anything from 10-20% spare domains to ~50%)
  --warmup-weeks 2           weeks of warm-up only, before any cold send
  --ramp-weeks 3             weeks to climb from first cold sends to the full cap
  --days-per-month 21        sending days per month (weekdays)
  --list-size N              optional: leads in a list, to estimate days to send it

Example:
  python3 capacity.py --new-leads 100 --steps 4
  python3 capacity.py --daily-sends 600 --per-inbox-cap 25 --inboxes-per-domain 3 --reserve 0.5
"""
import argparse
import math
import sys


def build_parser():
    p = argparse.ArgumentParser(
        description=__doc__.split("\n")[0],
        epilog=__doc__.split("\n", 2)[2],
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("--daily-sends", type=float)
    p.add_argument("--new-leads", type=float, help="new leads started per sending day")
    p.add_argument("--steps", type=int, help="emails per lead in the sequence")
    p.add_argument("--monthly-sends", type=float)
    p.add_argument("--per-inbox-cap", type=float, default=30)
    p.add_argument("--inboxes-per-domain", type=int, default=2)
    p.add_argument("--reserve", type=float, default=0.25)
    p.add_argument("--warmup-weeks", type=int, default=2)
    p.add_argument("--ramp-weeks", type=int, default=3)
    p.add_argument("--days-per-month", type=float, default=21)
    p.add_argument("--list-size", type=int)
    return p


def daily_target(a):
    given = [a.daily_sends is not None, a.new_leads is not None, a.monthly_sends is not None]
    if sum(given) != 1:
        sys.exit("error: give exactly one of --daily-sends, --new-leads (with --steps), --monthly-sends")
    if a.daily_sends is not None:
        return a.daily_sends, f"{a.daily_sends:g} sends/day (given)"
    if a.new_leads is not None:
        if not a.steps:
            sys.exit("error: --new-leads needs --steps")
        d = a.new_leads * a.steps
        return d, f"{a.new_leads:g} new leads/day x {a.steps} steps = {d:g} sends/day (steady state)"
    d = a.monthly_sends / a.days_per_month
    return d, f"{a.monthly_sends:g}/month / {a.days_per_month:g} days = {d:.0f} sends/day"


def main(argv=None):
    a = build_parser().parse_args(argv)
    if a.per_inbox_cap <= 0 or a.inboxes_per_domain <= 0 or a.reserve < 0:
        sys.exit("error: caps and inboxes must be positive, reserve >= 0")
    daily, how = daily_target(a)
    if daily <= 0:
        sys.exit("error: volume must be positive")

    active_inboxes = math.ceil(daily / a.per_inbox_cap)
    active_domains = math.ceil(active_inboxes / a.inboxes_per_domain)
    reserve_domains = math.ceil(active_domains * a.reserve)
    total_domains = active_domains + reserve_domains
    total_inboxes = total_domains * a.inboxes_per_domain
    active_capacity = active_domains * a.inboxes_per_domain * a.per_inbox_cap

    print("CAPACITY PLAN (planning arithmetic; check against your own results)")
    print(f"  Target: {how}")
    print(f"  Per-inbox cap {a.per_inbox_cap:g}/day, {a.inboxes_per_domain} inboxes/domain, reserve {a.reserve:.0%}")
    print()
    print(f"  Active inboxes needed : ceil({daily:.0f} / {a.per_inbox_cap:g}) = {active_inboxes}")
    print(f"  Active domains        : ceil({active_inboxes} / {a.inboxes_per_domain}) = {active_domains}")
    print(f"  Reserve domains       : ceil({active_domains} x {a.reserve:g}) = {reserve_domains}")
    print(f"  TOTAL to set up       : {total_domains} domains, {total_inboxes} inboxes")
    print(f"  Full-cap capacity of active fleet: {active_capacity:.0f} sends/day "
          f"({active_capacity - daily:+.0f} vs target)")
    if a.steps and a.new_leads is not None:
        print("  Note: in the first weeks of a new sequence only step 1 is going out, so real "
              "volume builds up to the steady state over the sequence length.")
    print()

    # Ramp: warm-up-only weeks, then a linear climb to the cap.
    print("RAMP SCHEDULE (whole active fleet, per sending day)")
    print(f"  {'Week':<6}{'Phase':<22}{'Cold/inbox/day':>15}{'Fleet cold/day':>16}")
    week = 0
    for _ in range(a.warmup_weeks):
        week += 1
        print(f"  {week:<6}{'warm-up only':<22}{0:>15}{0:>16}")
    for i in range(1, a.ramp_weeks + 1):
        week += 1
        per = round(a.per_inbox_cap * i / (a.ramp_weeks + 1))
        print(f"  {week:<6}{'ramp':<22}{per:>15}{per * active_inboxes:>16}")
    week += 1
    print(f"  {week:<6}{'full cap':<22}{a.per_inbox_cap:>15.0f}{a.per_inbox_cap * active_inboxes:>16.0f}")
    print(f"  -> Order domains about {week} weeks before you need full volume. "
          "Keep a light warm-up running on live inboxes.")

    if a.list_size:
        steps = a.steps or 1
        total = a.list_size * steps
        days = math.ceil(total / active_capacity)
        print()
        print(f"LIST THROUGHPUT: {a.list_size} leads x {steps} steps = {total} sends; "
              f"about {days} sending days at full cap (plus the gaps between steps).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
