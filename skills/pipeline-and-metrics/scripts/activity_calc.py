#!/usr/bin/env python3
"""Work back from a revenue target to the daily activity that produces it.

Usage (all rates as decimals, e.g. 0.25 for 25%):

  python3 activity_calc.py --target 300000 --deal 15000 --win 0.25 \
      --meeting-to-opp 0.5 --show 0.75 --set 0.15 --connect 0.08 \
      --days 60 --phone-share 0.6 --email-reply 0.03 --reply-to-meeting 0.3

--target            revenue to close in the period
--deal              average deal size (first-year value, or whatever the target counts)
--win               opportunity -> closed-won rate
--meeting-to-opp    held first meeting -> qualified opportunity rate
--show              booked meeting -> held meeting rate
--set               live conversation -> booked meeting rate (phone)
--connect           dial -> live conversation rate (phone)
--days              selling days in the period (about 20 a month)
--phone-share       share of booked meetings that must come from the phone (0..1)
--email-reply       email sent (incl. follow-ups) -> reply rate
--reply-to-meeting  reply -> booked meeting rate
--coverage          pipeline coverage multiple to check against (default 4, Fisher's rule)
--rep-dials         optional: dials one rep can sustain per day (capacity check)
--rep-emails        optional: emails one rep can sustain per day (capacity check)

Prints a Markdown table. Rounds every count up: a fraction of a meeting is a meeting
you still have to book.
"""
import argparse
import math


def up(x: float) -> int:
    return int(math.ceil(x - 1e-9))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--target", type=float, required=True)
    p.add_argument("--deal", type=float, required=True)
    p.add_argument("--win", type=float, required=True)
    p.add_argument("--meeting-to-opp", type=float, required=True)
    p.add_argument("--show", type=float, required=True)
    p.add_argument("--set", type=float, default=None)
    p.add_argument("--connect", type=float, default=None)
    p.add_argument("--days", type=float, default=20)
    p.add_argument("--phone-share", type=float, default=1.0)
    p.add_argument("--email-reply", type=float, default=None)
    p.add_argument("--reply-to-meeting", type=float, default=None)
    p.add_argument("--coverage", type=float, default=4.0)
    p.add_argument("--rep-dials", type=float, default=None,
                   help="dials one rep can make per day; prints reps needed for the phone line")
    p.add_argument("--rep-emails", type=float, default=None,
                   help="emails one rep can send per day; prints reps needed for the email line")
    a = p.parse_args()

    for name in ("win", "meeting_to_opp", "show"):
        v = getattr(a, name)
        if not 0 < v <= 1:
            raise SystemExit(f"--{name.replace('_', '-')} must be between 0 and 1")

    deals = up(a.target / a.deal)
    opps = up(deals / a.win)
    held = up(opps / a.meeting_to_opp)
    booked = up(held / a.show)

    rows = [
        ("Revenue target", f"{a.target:,.0f}", "", "input"),
        ("Deals to close", deals, deals / a.days, f"target / deal size {a.deal:,.0f}"),
        ("Qualified opportunities", opps, opps / a.days, f"deals / win rate {a.win:.0%}"),
        ("First meetings held", held, held / a.days, f"opps / meeting-to-opp {a.meeting_to_opp:.0%}"),
        ("Meetings booked", booked, booked / a.days, f"held / show rate {a.show:.0%}"),
    ]

    phone_booked = up(booked * a.phone_share)
    email_booked = booked - phone_booked

    if phone_booked:
        if a.set is None or a.connect is None:
            raise SystemExit("phone share > 0 needs --set and --connect")
        convs = up(phone_booked / a.set)
        dials = up(convs / a.connect)
        rows += [
            (f"  from phone ({a.phone_share:.0%})", phone_booked, phone_booked / a.days, "share of booked"),
            ("  Live conversations", convs, convs / a.days, f"/ set rate {a.set:.0%}"),
            ("  Dials", dials, dials / a.days, f"/ connect rate {a.connect:.0%}"),
        ]
    if email_booked:
        if a.email_reply is None or a.reply_to_meeting is None:
            raise SystemExit("email share > 0 needs --email-reply and --reply-to-meeting")
        replies = up(email_booked / a.reply_to_meeting)
        sends = up(replies / a.email_reply)
        rows += [
            (f"  from email ({1 - a.phone_share:.0%})", email_booked, email_booked / a.days, "share of booked"),
            ("  Replies", replies, replies / a.days, f"/ reply-to-meeting {a.reply_to_meeting:.0%}"),
            ("  Emails sent (incl. follow-ups)", sends, sends / a.days, f"/ reply rate {a.email_reply:.0%}"),
        ]

    print(f"| Step | Period total | Per selling day ({a.days:g} days) | How |")
    print("|---|---|---|---|")
    for step, total, per_day, how in rows:
        pd = "" if per_day == "" else f"{per_day:.1f}"
        tot = f"{total:,}" if isinstance(total, int) else total
        print(f"| {step} | {tot} | {pd} | {how} |")

    print()
    if phone_booked and a.rep_dials:
        print(f"Phone capacity: {dials / a.days:.0f} dials a day = {dials / a.days / a.rep_dials:.1f} reps at {a.rep_dials:g} dials each.")
    if email_booked and a.rep_emails:
        print(f"Email capacity: {sends / a.days:.0f} emails a day = {sends / a.days / a.rep_emails:.1f} reps at {a.rep_emails:g} emails each.")

    pipeline_needed = a.target * a.coverage
    implied = opps * a.deal
    print()
    print(f"Pipeline value created by {opps} opportunities: {implied:,.0f} "
          f"({implied / a.target:.1f}x target). Coverage rule checked: {a.coverage:g}x = {pipeline_needed:,.0f}.")
    if implied < pipeline_needed:
        print("Note: the conversion maths creates less pipeline than the coverage rule asks for. "
              "Either your win rate is optimistic or you should carry more pipeline; recheck the win rate first.")


if __name__ == "__main__":
    main()
