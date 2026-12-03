#!/usr/bin/env python3
"""Deal desk calculator: what a discount and its terms really cost.

Give it the list price, the discount and the commercial terms of a SaaS deal.
It prints the effective price, gross margin before and after, the share of
margin dollars the discount removes, the cash cost of billing and payment
terms, payback on acquisition cost, and what discount each common concession
is worth, so a rep can trade like for like.

Standard library only. No network. Nothing is sent, saved or approved: the
output is a recommendation for a person to check.

Examples
  python3 deal_margin.py --list-price 48000 --discount 20 --gross-margin 80
  python3 deal_margin.py --list-price 48000 --discount 15 --term-years 2 \\
      --gross-margin 78 --billing monthly --payment-days 60 --cac 18000 \\
      --approval-bands "10:rep,20:sales manager,30:VP sales,100:CFO"
  python3 deal_margin.py --sample
"""
import argparse
import json
import sys

BILLING_PERIODS = {"annual": 1, "quarterly": 4, "monthly": 12, "upfront": 0}


def parse_bands(text):
    """'10:rep,20:manager' -> [(10.0, 'rep'), (20.0, 'manager')] sorted."""
    bands = []
    if not text:
        return bands
    for part in text.split(","):
        part = part.strip()
        if not part:
            continue
        if ":" not in part:
            raise ValueError(f"approval band '{part}' must look like 20:manager")
        limit, who = part.split(":", 1)
        bands.append((float(limit), who.strip()))
    return sorted(bands)


def cash_flows(annual_price, term_years, billing, payment_days, free_months):
    """Return a list of (month_received, amount) for the whole term.

    Billing is in advance at the start of each period. Payment arrives
    payment_days after the invoice. Free months are taken at the start of the
    term (the usual way they are given) and reduce the first invoices.
    """
    months = int(round(term_years * 12))
    monthly = annual_price / 12.0
    lag = payment_days / 30.4375
    # Amount billed per month of service, free months removed at the start.
    service = [0.0 if m < free_months else monthly for m in range(months)]
    flows = []
    if billing == "upfront":
        flows.append((lag, sum(service)))
        return flows
    per_year = BILLING_PERIODS[billing]
    step = 12 // per_year
    for start in range(0, months, step):
        amount = sum(service[start:start + step])
        if amount:
            flows.append((start + lag, amount))
    return flows


def npv(flows, annual_rate):
    monthly_rate = (1 + annual_rate) ** (1 / 12.0) - 1
    return sum(a / (1 + monthly_rate) ** m for m, a in flows)


def analyse(a):
    if a.list_price <= 0:
        raise ValueError("--list-price must be above zero")
    if not 0 <= a.discount < 100:
        raise ValueError("--discount must be from 0 to under 100 (percent)")
    if a.term_years <= 0:
        raise ValueError("--term-years must be above zero")
    if a.annual_cost is None and a.gross_margin is None:
        raise ValueError("give --gross-margin (percent at list) or --annual-cost")

    rate = a.cost_of_capital / 100.0
    d = a.discount / 100.0
    list_annual = a.list_price
    eff_annual = list_annual * (1 - d)
    if a.annual_cost is not None:
        cost = a.annual_cost
        gm_list = (list_annual - cost) / list_annual
    else:
        gm_list = a.gross_margin / 100.0
        cost = list_annual * (1 - gm_list)

    months = int(round(a.term_years * 12))
    free = min(a.free_months, months)
    paid_share = (months - free) / months
    tcv_list = list_annual * a.term_years
    tcv = eff_annual * a.term_years * paid_share
    avg_annual_revenue = tcv / a.term_years

    margin_list = list_annual - cost
    margin_deal = avg_annual_revenue - cost
    gm_deal = margin_deal / avg_annual_revenue if avg_annual_revenue else float("-inf")
    margin_lost_share = (margin_list - margin_deal) / margin_list if margin_list > 0 else None

    # Time value: compare the deal's cash to list price on standard terms.
    base_flows = cash_flows(list_annual, a.term_years, a.standard_billing,
                            a.standard_payment_days, 0)
    deal_flows = cash_flows(eff_annual, a.term_years, a.billing, a.payment_days, free)
    npv_base = npv(base_flows, rate)
    npv_deal = npv(deal_flows, rate)
    total_effective_discount = 1 - npv_deal / npv_base

    # What each concession is worth, as a discount on this deal's price.
    def worth(**changes):
        kw = dict(annual_price=eff_annual, term_years=a.term_years, billing=a.billing,
                  payment_days=a.payment_days, free_months=free)
        ref = npv(cash_flows(**kw), rate)
        kw.update(changes)
        return 1 - npv(cash_flows(**kw), rate) / ref

    equivalents = []
    for days in (a.payment_days + 30, a.payment_days + 60):
        equivalents.append((f"Payment terms net {a.payment_days} -> net {days}",
                            worth(payment_days=days)))
    if a.billing != "monthly":
        equivalents.append((f"Billing {a.billing} -> monthly in advance",
                            worth(billing="monthly")))
    if a.billing != "upfront" and a.term_years > 1:
        equivalents.append(("Whole term paid up front instead (a gain, so negative)",
                            worth(billing="upfront")))
    equivalents.append(("One extra free month at the start",
                        worth(free_months=min(free + 1, months))))
    equivalents.append(("Three extra free months at the start",
                        worth(free_months=min(free + 3, months))))

    payback = None
    if a.cac is not None:
        monthly_margin = margin_deal / 12.0
        payback = a.cac / monthly_margin if monthly_margin > 0 else None

    # Discount needed for the same cash, if the buyer prepays the whole term.
    flags = []
    if margin_deal <= 0:
        flags.append("Gross margin is zero or negative at this price: do not sign without finance.")
    if a.min_margin is not None and gm_deal * 100 < a.min_margin:
        flags.append(f"Gross margin {gm_deal*100:.1f}% is below your floor of {a.min_margin:.0f}%.")
    if a.max_discount is not None and total_effective_discount * 100 > a.max_discount:
        flags.append(f"Effective discount {total_effective_discount*100:.1f}% (price plus terms) is above "
                     f"your policy ceiling of {a.max_discount:.0f}%.")
    if a.payment_days > 60:
        flags.append("Payment terms over 60 days: cash cost rises and, for EU buyers, longer than the "
                     "Late Payment Directive's default; see references/contract-terms.md.")
    if free and d > 0:
        flags.append("Free months stacked on a discount: count both in the effective discount, "
                     "and check your policy allows stacking.")
    if payback is not None and payback > 24:
        flags.append(f"Payback on acquisition cost is {payback:.0f} months, past two years.")
    if payback is None and a.cac is not None:
        flags.append("No payback: monthly margin is zero or negative.")

    approver = None
    bands = parse_bands(a.approval_bands)
    if bands:
        pct = total_effective_discount * 100
        approver = "above every band you gave: escalate to whoever owns pricing"
        for limit, who in bands:
            if pct <= limit + 1e-9:
                approver = who
                break

    return {
        "inputs": {
            "list_price_per_year": list_annual, "discount_pct": a.discount,
            "term_years": a.term_years, "free_months": free, "billing": a.billing,
            "payment_days": a.payment_days, "annual_delivery_cost": round(cost, 2),
            "cost_of_capital_pct": a.cost_of_capital,
            "standard_terms": f"{a.standard_billing} in advance, net {a.standard_payment_days}",
        },
        "effective_price_per_year": round(eff_annual, 2),
        "average_revenue_per_year_after_free_months": round(avg_annual_revenue, 2),
        "contract_value_list": round(tcv_list, 2),
        "contract_value_deal": round(tcv, 2),
        "gross_margin_pct_list": round(gm_list * 100, 1),
        "gross_margin_pct_deal": round(gm_deal * 100, 1),
        "gross_margin_per_year_list": round(margin_list, 2),
        "gross_margin_per_year_deal": round(margin_deal, 2),
        "share_of_margin_dollars_removed_pct": None if margin_lost_share is None else round(margin_lost_share * 100, 1),
        "headline_discount_pct": a.discount,
        "effective_discount_incl_terms_pct": round(total_effective_discount * 100, 1),
        "payback_months_on_cac": None if payback is None else round(payback, 1),
        "concession_equivalents_pct": [(name, round(v * 100, 1)) for name, v in equivalents],
        "approver_suggested": approver,
        "flags": flags,
    }


def money(x):
    return f"{x:,.0f}"


def to_markdown(r):
    i = r["inputs"]
    out = []
    out.append("# Deal margin check (a recommendation, not an approval)\n")
    out.append(f"List {money(i['list_price_per_year'])}/yr, {i['discount_pct']:g}% off, "
               f"{i['term_years']:g} yr term, {i['free_months']} free months, billed {i['billing']}, "
               f"net {i['payment_days']}. Delivery cost {money(i['annual_delivery_cost'])}/yr. "
               f"Cost of capital {i['cost_of_capital_pct']:g}% (your input or the default).\n")
    out.append("| Measure | At list, standard terms | This deal |")
    out.append("|---|---|---|")
    out.append(f"| Price per year | {money(i['list_price_per_year'])} | {money(r['effective_price_per_year'])} |")
    out.append(f"| Contract value | {money(r['contract_value_list'])} | {money(r['contract_value_deal'])} |")
    out.append(f"| Gross margin per year | {money(r['gross_margin_per_year_list'])} | {money(r['gross_margin_per_year_deal'])} |")
    out.append(f"| Gross margin % | {r['gross_margin_pct_list']}% | {r['gross_margin_pct_deal']}% |")
    out.append("")
    if r["share_of_margin_dollars_removed_pct"] is not None:
        out.append(f"**Margin rule:** the price cut removes {r['share_of_margin_dollars_removed_pct']}% of gross-margin "
                   f"dollars, not {r['headline_discount_pct']:g}%, because delivery cost does not fall with the price.")
    out.append(f"**Effective discount including billing, payment terms and free months:** "
               f"{r['effective_discount_incl_terms_pct']}% (vs {i['standard_terms']} at list).")
    if r["payback_months_on_cac"] is not None:
        out.append(f"**Payback on acquisition cost:** {r['payback_months_on_cac']} months of gross margin.")
    if r["approver_suggested"]:
        out.append(f"**Who should approve, from your bands:** {r['approver_suggested']}.")
    out.append("\n## What each concession is worth, as a discount on this deal")
    out.append("| Concession | Equivalent discount |")
    out.append("|---|---|")
    for name, v in r["concession_equivalents_pct"]:
        out.append(f"| {name} | {v}% |")
    out.append("\nUse it to trade like for like: a buyer asking for both net 90 and a discount is asking for the sum.")
    if r["flags"]:
        out.append("\n## Flags")
        for f in r["flags"]:
            out.append(f"- {f}")
    out.append("\nAssumptions: billing in advance; payment arrives the stated days after each invoice; "
               "delivery cost is fixed per year; free months are taken at the start; cost of capital "
               "discounts the cash. Check against your own finance model before quoting.")
    return "\n".join(out)


SAMPLE = ["--list-price", "48000", "--discount", "20", "--term-years", "2",
          "--gross-margin", "80", "--billing", "quarterly", "--payment-days", "60",
          "--cac", "15000", "--max-discount", "20",
          "--approval-bands", "10:rep,20:sales manager,30:VP sales,100:CFO"]


def build_parser():
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--list-price", type=float, help="List price per year for this scope (currency units).")
    p.add_argument("--discount", type=float, default=0.0, help="Headline discount, percent (default 0).")
    p.add_argument("--term-years", type=float, default=1.0, help="Contract term in years (default 1).")
    p.add_argument("--gross-margin", type=float, help="Gross margin at list price, percent (e.g. 80).")
    p.add_argument("--annual-cost", type=float,
                   help="Instead of --gross-margin: yearly cost to serve this customer (hosting, support, "
                        "third-party fees). Treated as fixed whatever the price.")
    p.add_argument("--free-months", type=int, default=0, help="Free months given at the start (default 0).")
    p.add_argument("--billing", choices=list(BILLING_PERIODS), default="annual",
                   help="How the deal is billed, in advance: annual, quarterly, monthly, or upfront "
                        "(whole term at signature). Default annual.")
    p.add_argument("--payment-days", type=int, default=30, help="Payment terms in days, e.g. 30 for net 30.")
    p.add_argument("--standard-billing", choices=list(BILLING_PERIODS), default="annual",
                   help="Your standard billing, used as the baseline (default annual).")
    p.add_argument("--standard-payment-days", type=int, default=30,
                   help="Your standard payment terms in days (default 30).")
    p.add_argument("--cost-of-capital", type=float, default=10.0,
                   help="Yearly rate used to value earlier or later cash, percent. Default 10 is a "
                        "placeholder: ask finance for yours.")
    p.add_argument("--cac", type=float,
                   help="One-off cost to win and onboard this customer, for payback months.")
    p.add_argument("--max-discount", type=float, help="Your policy ceiling for effective discount, percent.")
    p.add_argument("--min-margin", type=float, help="Your gross-margin floor, percent.")
    p.add_argument("--approval-bands", type=str,
                   help='Who approves up to which effective discount, e.g. "10:rep,20:manager,30:VP,100:CFO".')
    p.add_argument("--json", action="store_true", help="Print JSON instead of Markdown.")
    p.add_argument("--sample", action="store_true", help="Run on a built-in sample deal.")
    return p


def main(argv=None):
    p = build_parser()
    a = p.parse_args(argv)
    if a.sample:
        a = p.parse_args(SAMPLE + (["--json"] if a.json else []))
    if a.list_price is None:
        p.error("--list-price is required (or use --sample)")
    try:
        r = analyse(a)
    except ValueError as e:
        p.error(str(e))
    print(json.dumps(r, indent=2) if a.json else to_markdown(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
