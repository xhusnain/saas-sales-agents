# Measuring and testing outbound: positive reply rate, experiments, sample sizes

Read this when choosing the headline metric for outbound, setting up an A/B test of
emails or call openers, deciding whether a result is real, or running the end-of-campaign
review. The maths in section 4 is ours and was checked against a standard published
formula (sources at the end).

## 1. The headline metric: positive reply rate

**Positive reply rate = positive replies ÷ prospects contacted.** Count per prospect, not
per email: a prospect who got four touches is one person.

Why not open rate or total reply rate:
- **Opens are not reliable.** Apple's Mail Privacy Protection loads remote content
  (including tracking pixels) privately, so a sender cannot tell whether the person opened
  the email, and other mail clients proxy images too. Open-rate benchmarks are unusable;
  many senders turn open tracking off, which also helps deliverability.
- **Total replies mix good and bad.** A 5% reply rate where most replies are "remove me"
  is worse than 1% where most say "yes, Tuesday works". Worked example: 1% replies at 70%
  positive is 0.7% positive; 5% replies at 10% positive is 0.5%.

**Reply classes** (score only each prospect's first reply):

| Class | Counts as positive? |
|---|---|
| Interested: agrees to talk, asks for times | yes |
| Soft interest: "send more info", "try me next quarter" | yes, tracked separately |
| Referral: "talk to [colleague]" | yes |
| Question about the product or price | judgement; count as positive if they engage further |
| Not now (no date) | no |
| Not a fit | no (useful list feedback) |
| Unsubscribe / remove me | no; risk metric; honour at once across every channel |
| Hostile | no; risk metric |
| Out of office, bounce | excluded from reply counts entirely |
| Unclear | no; review by hand |

**Risk metrics** sit beside the headline: unsubscribe rate and hostile-reply rate per
prospect contacted, plus bounce rate (see `email-deliverability`). A variant that lifts
positive replies but doubles unsubscribes is not a winner.

**Benchmarks are someone's.** One cold-email agency's open-source playbook
(GrowthEngineX) calls a positive reply rate of 1% good and 2% great, and pauses a
campaign when hostile replies pass 0.3% or unsubscribes pass 2% of sends. Treat these as
that agency's figures for its own lists, not industry standards. Your own baseline after
three weeks of one campaign is the number that matters.

Further down the funnel, judge outbound on meetings held and qualified opportunities per
1,000 prospects contacted, not on replies alone (Sell Better's Buckley: a record month of
meetings converted little).

## 2. Before any test

- **Get a baseline first.** Run one campaign unchanged for about three weeks (the full
  sequence plus a reply grace period) before testing anything.
- **Test in priority order:** list (who), offer (what you propose), then subject line,
  opener, call to action, timing, length. Who you write to moves results far more than
  wording.
- **One variable at a time** (Finch: reps who change everything every week learn nothing).
  A test that changes list and copy together can generate ideas but cannot prove either.
- **At small volume, test bold changes.** A different offer, angle or persona can show up
  in a few hundred sends; a word swap never will (section 4).

## 3. Experiment template

```
Name and date:
Hypothesis (one sentence): Changing [X] for [segment] will raise positive reply rate
  from [baseline]% to [target]% because [reason].
Changes: [exactly what differs between A and B]
Held constant: list source and filters, offer, sending infrastructure, days and times,
  sequence length, sender
Type: list-only / copy-only / offer-only / combined (combined = idea generation only)
Sample: [n] prospects per arm (from section 4), randomly split from one list
Run: both arms on the same days, same inboxes or callers, as two campaigns
Read on: [date] = end of sequence + about 7 days for late replies
Decide before launch:
  Win:          B beats A by at least [x] points with the planned sample
  Lose:         B is worse than A by [x] points, or a risk metric breaches [limit]
  Inconclusive: anything else -> keep A, log the learning, do not re-run with tiny tweaks
Result and confidence:
What we will do next:
```

Keep a dated experiment log (one file per test) so a quarterly review can see which list
sources, angles and personas worked.

**Campaign review at about day 21:** compare each campaign's positive reply rate with the
programme baseline. Roughly 2x baseline: scale it. Near baseline: change one variable and
re-test. Under half: stop it and write down why. (The thresholds are a common working
rule, not a statistical test; use section 4 before calling a winner.)

**Call openers** follow the same rules: same caller, same time window, comparable lists;
judge only after about 100 real conversations per variant (not dials), and measure early
hang-ups from call duration rather than the dialler's disposition.

## 4. Sample size: how many prospects per variant

Prospects needed **per arm** to detect the difference, two-sided test, 95% confidence,
80% power, equal arms (two-proportion test, Fleiss formula without continuity
correction; our own calculation).

| Baseline rate | Rate you hope to detect | Per arm | Total |
|---|---|---|---|
| 1% | 1.2% | ~42,700 | ~85,400 |
| 1% | 1.5% | ~7,750 | ~15,500 |
| 1% | 2% | ~2,300 | ~4,600 |
| 1% | 3% | ~770 | ~1,540 |
| 2% | 3% | ~3,800 | ~7,650 |
| 2% | 4% | ~1,150 | ~2,300 |
| 3% | 4.5% | ~2,500 | ~5,040 |
| 3% | 6% | ~750 | ~1,500 |
| 5% | 7.5% | ~1,500 | ~2,950 |
| 5% | 10% | ~440 | ~870 |
| 10% (e.g. a set rate) | 15% | ~690 | ~1,370 |

Formula, for anyone who wants another row (p1 and p2 the two rates, p̄ their average,
z = 1.96 for 95% two-sided, z = 0.84 for 80% power):

n per arm = [1.96 × √(2 p̄ (1 − p̄)) + 0.84 × √(p1(1 − p1) + p2(1 − p2))]² ÷ (p1 − p2)²

What this means in practice:
- **"500 per variant" is far too few** for reply rates around 1–2%. At 500 per arm you can
  only detect jumps like 1% to 4%.
- **Small senders cannot prove small wins.** Under a few thousand prospects a month,
  test only big swings (offer, angle, persona), and judge partly by the content of
  replies: what people say yes to, and what they object to.
- **Zero replies is weak evidence.** If the true reply rate is 1%, there is about a 22%
  chance of zero replies in 150 sends (0.99^150), and about 5% in 300. Low replies make a
  domain, list or message a suspect; deliverability checks and a larger sample decide.
- Stopping a test early because one arm "looks ahead" inflates false winners. Read it on
  the date you set.

## 5. Report

One line per test in the log: date, hypothesis, n per arm, positive reply rate A vs B
with counts ("14 of 2,350 vs 31 of 2,340"), risk metrics, verdict (win / lose /
inconclusive), and what changes next. Say n every time.

## Sources (checked 2026-12-03)

- Two-proportion sample size, Fleiss formula, cross-checked against the worked example on
  the Chinese University of Hong Kong calculator (p1 0.5, p2 0.4, 95%, 80% power: 388 per
  group; our formula gives 387.3): https://www2.ccrb.cuhk.edu.hk/stat/epistudies/x2.htm
  and Fleiss, Levin and Paik, *Statistical Methods for Rates and Proportions*, 3rd ed.,
  2003.
- SAS documentation, POWER procedure (two-sample proportions):
  https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_power_details67.htm
- Apple, Mail Privacy Protection and privacy:
  https://www.apple.com/legal/privacy/data/en/mail-privacy-protection/
- Positive-reply benchmarks and risk thresholds: GrowthEngineX "coldoutboundskills"
  repository (MIT), read 2026-12-03; figures are that agency's claims.
