# Outbound experiments and win/loss method

## Reply classes (score each prospect's first reply only)

| Class | Positive? |
|---|---|
| Interested; referral ("talk to [colleague]") | yes |
| Soft interest ("send info", "next quarter") | yes, tracked separately |
| Product or price question | if they engage further |
| Not now (no date); not a fit (list feedback); unclear (review by hand) | no |
| Unsubscribe (honour at once on every channel); hostile | no; risk metrics |
| Out of office, bounce | excluded entirely |

A variant that lifts positive replies but doubles unsubscribes is not a winner. GrowthEngineX's
open-source playbook pauses a campaign when hostile replies pass 0.3% or unsubscribes 2% of
sends (that agency's figures, not a standard).

## Experiment template

```
Hypothesis: Changing [X] for [segment] will raise positive reply rate from [b]% to [t]% because [reason].
Changes: [exactly what differs]   Held constant: list, offer, infrastructure, days, sequence, sender
Type: list / copy / offer / combined (combined = idea generation only)
Sample: [n] per arm, randomly split from one list; both arms same days, two campaigns
Read on: end of sequence + ~7 days
Win / Lose (or a risk metric breaches [limit]) / Inconclusive -> keep A, log it, no tiny re-runs
```

Log each test: n per arm, "14 of 2,350 vs 31 of 2,340", risk metrics, verdict. **Day-21 review:** ~2x programme baseline scale; near baseline
change one variable; under half stop and write why (working rule, not a statistical test).
**Call openers:** same caller, window and comparable lists; judge after ~100 real conversations
per variant; measure early hang-ups from call duration.

## Sample size

n per arm = [1.96 × √(2 p̄(1 − p̄)) + 0.84 × √(p1(1 − p1) + p2(1 − p2))]² ÷ (p1 − p2)²,
p̄ = average of p1 and p2 (Fleiss, no continuity correction). Extra rows: 1%→1.2% ~42,700;
1%→3% ~770; 2%→3% ~3,800; 3%→4.5% ~2,500; 5%→7.5% ~1,500; 10%→15% (a set rate) ~690. At 500 per
arm you only detect jumps like 1% to 4%. Zero replies at a true 1%: ~22% chance in 150 sends,
~5% in 300; low replies make a domain, list or message a suspect, not guilty.

Sources (checked 2026-12-03): CUHK calculator (p1 0.5, p2 0.4: 388 per group; ours 387.3)
https://www2.ccrb.cuhk.edu.hk/stat/epistudies/x2.htm and Fleiss, Levin and Paik, *Statistical
Methods for Rates and Proportions*, 3rd ed., 2003; SAS POWER procedure
https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_power_details67.htm;
Apple Mail Privacy Protection https://www.apple.com/legal/privacy/data/en/mail-privacy-protection/;
GrowthEngineX "coldoutboundskills" repository (MIT), agency claims.

## Win/loss

Finch: good B2B tech reps close about 30%, so seven losses in ten is normal and cheap data.

**Evidence:** use two sources per coded deal (CRM reason, recordings, buyer interview, rep);
include **wins against the same
rival**, since a pattern also in wins is not the cause.

**Codes (one primary, optional secondary):** competitive (product gap, price-to-value,
incumbent, rival shaped requirements, better proof); no decision (no compelling event, priority
changed, budget moved, champion left, cost of inaction never set); qualification miss (wrong ICP,
no pain, no power, wrong size or timing); our execution (slow follow-up, single-threaded, demo
off-need, late security or legal, pricing surprise). Wins: fit to stated need, value in their
terms, trust, named edge, real event, champion who sold for us. Each carries a quote or event,
source, and confidence: high (buyer said it, two sources), medium (one buyer source), low (rep
only). If price vs value gap cannot be separated, code as stated, low, and ask next interview.
Segment before counting; keep facts apart from interpretation.

**Stage that should have caught it** (exits in `deal-review`): proposal without economic buyer
→ proposal exit; no decision after a good trial → success criteria before trial and dated reason
to act; no fit found late → discovery exit; rival wrote requirements → shape criteria earlier or
walk (Murray's RFP loss); champion went silent → second stakeholder by meeting two.

**Buyer interview:** 2–4 weeks on, not the rep, ~30 min, never re-pitch. Ask: what started the
look; who decided; what you compared (incl. nothing); what mattered most; where we fell short;
price vs expected value; what we did not know (Finch); (wins) what nearly stopped you. Fisher's
rep review: right relationships? one we missed? enough other pipeline?

**Pattern → action:** same rival wins a segment → battlecard, landmine questions, or stop
competing there (`competitive-selling`); one objection in ~half of losses → positioning, pricing
or discovery fix (`objection-handling`, `discovery`); high no decision → tighter Qualified exit,
cost of inaction; losses cluster by segment or source → ICP and lists (`offer-and-icp`); losing
to cheaper → value message and smaller first scope before discounting; wins share a trait →
target more, write into ICP (`prospect-research`); late legal/security → start in evaluation;
n too small → start capturing the field. Split actions into systemic, coaching, data; add
confirmed learnings to `.agents/sales-context.md`.

**Quarterly report:**
```
Headline (two sentences): pattern and the change it calls for
Outcomes: won x / lost to rival x / no fit x / no decision x (n)
Win rate: x% incl. no decision, y% excl. (n)
By cut: segment / source / rival: wins, n, rate, "anecdote" if n < 10
Where losses ended; median cycle and amount, wins vs losses
Top reasons: x of n, confidence, one quote
Actions: systemic / coaching / data, owner and date; not enough data yet: [watch list]
```
