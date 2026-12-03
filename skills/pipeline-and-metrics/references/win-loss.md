# Win/loss review: why deals are won, lost or never decided

Read this when reviewing a single closed deal, looking for patterns across a quarter's
closed deals, or preparing a buyer interview. The aim is a change in how the team sells
(a discovery question, a stage exit, a battlecard, the ICP), not a report. For one live
deal, use `deal-review` instead.

## 1. Four outcomes, not two

| Outcome | Meaning | Usually points to |
|---|---|---|
| Won | signed | what to repeat |
| Lost to a rival | they bought something else (including building it themselves) | positioning, proof, price-to-value, the competitive plan |
| Lost: no fit | we or they found a real mismatch (should have been disqualified) | ICP and qualification |
| No decision | project stopped, postponed indefinitely, or went silent | urgency, cost of inaction, economic buyer access, champion strength |

Keep **no decision** as its own outcome. Folding it into "lost" hides the most common
competitor in B2B: doing nothing. Its fix (stronger cost of inaction, earlier economic
buyer access, a real compelling event) is different from beating a rival.

Context for expectations: Eric Finch's claim is that good B2B tech reps close about 30%
of deals, so seven losses in ten is normal. Losses are not failures to hide; they are the
cheapest data the team has.

## 2. Where the evidence comes from, and its bias

| Source | Strength | Bias |
|---|---|---|
| CRM loss reason | covers every deal | entered by the rep, skews to "price" and "timing", which protect the rep |
| Call recordings and emails | the buyer's own words, time-stamped | shows what was said, not what was decided behind closed doors |
| Buyer interview after the decision | candid, explains the real decision | few in number; the buyer may be polite |
| Rep's own account | knows the detail | memory and self-protection |

Use at least two sources for any deal you code. Always include **wins against the same
competitor** when studying losses to them; a pattern that also appears in wins is not the
cause.

## 3. Reason codes

One **primary** reason per deal, optional secondary reasons, each with evidence.

**Loss reasons**

| Category | Sub-reasons |
|---|---|
| Competitive | product gap, price-to-value, incumbent relationship, rival shaped the requirements first, better proof |
| No decision | no compelling event, priority changed, budget moved, champion left, cost of inaction never established |
| Qualification miss | wrong ICP, no real pain, no access to power, wrong size or timing from the start |
| Our execution | slow follow-up, single-threaded, demo not tied to their needs, late security or legal, pricing surprise |

**Win reasons:** fit to a stated need, value proven in their terms, trust in the people,
a competitive edge the buyer named, timing (a real event), a champion who sold for us.

**Evidence rule.** Every reason carries:
- a quote or event from the deal ("CFO, 12 Nov: 'we can't justify a second tool this
  year'"),
- its source (interview, call, email, CRM),
- a confidence tag: high (buyer said it, two sources agree), medium (one buyer source),
  low (rep's view only).

**Re-read "price" and "timing".** They are the easy answers. Check them against
`objection-handling`'s diagnosis: was price a smoke screen for a value gap or a missing
economic buyer, or a true budget limit? Was "timing" a priority that was never
established? Code the cause, not the symptom. If the evidence cannot separate them, code
the reason as stated with low confidence and put the question in the next interview.

## 4. Counting rules

- **Always "x of n".** "6 of 9 losses to Rival A cite onboarding time", never "most
  losses".
- **Segment before counting.** Win rates by deal size, segment, source or rival differ;
  an overall rate can hide all of them.
- **Small n.** Under about 5 deals, a pattern is a signal to watch. Under about 10 deals
  in a cut, label any rate as an anecdote. Say so in the report.
- **Win rate from closed deals only:** won ÷ (won + lost + no decision). Open deals never
  enter the denominator. Report the rate with and without no-decision so the team sees
  both.
- **Facts apart from interpretation.** Counts and quotes in one column, what we think it
  means in another.
- Do not let the latest painful loss outweigh a quarter's pattern.

`scripts/winloss_calc.py` computes the cuts from a closed-deals CSV: win rate overall and
by any column with n, the outcome split, the stage where losses and no-decisions ended,
median cycle length and amount for wins vs losses, and reason counts.

## 5. Which stage should have caught it

Link every loss to the stage exit in `deal-review/references/stage-model.md` that should
have stopped or fixed it:

| Loss pattern | Stage exit that failed | Fix |
|---|---|---|
| Lost at proposal, economic buyer never met | Proposal exit (price walked through with economic buyer) | enforce the exit; no proposal without economic buyer access |
| No decision after a good trial | Evaluation entry (success criteria agreed before trial) and Qualified exit (dated reason to act) | agree criteria and the decision that follows before any trial |
| Lost: no fit, found late | Discovery exit (problem and cost in their words) | tighten ICP and discovery questions |
| Lost to a rival who wrote the requirements | Qualified (decision criteria shaped with us) | arrive earlier; challenge criteria or walk away (Murray's RFP loss) |
| Lost after champion went silent | Qualified exit (second stakeholder engaged) | multi-thread by meeting two |

## 6. Buyer interview guide

**Who and when.** Interview after big deals, losses to key rivals, surprising outcomes
and a sample of wins. Ask 2–4 weeks after the decision, by someone other than the deal's
rep (a manager, founder or a neutral colleague). About 30 minutes, framed as learning:
"We want to get better. Nothing you say will be used to reopen the deal." Never use the
call to re-pitch; if they ask to reopen, hand it back to the rep afterwards.

**Questions** (ask in your own words, follow the answers):
1. What was happening that made you look at this in the first place?
2. Who was involved in the decision, and who had the final say?
3. What did you compare? (Include doing nothing and building it yourselves.)
4. What were the two or three things that mattered most in the end?
5. Where did we fall short on those? Where did we do well?
6. Was there a moment you leaned one way or the other? What happened?
7. How did price compare with what you expected to pay for the value?
8. What did we not know about your situation that would have changed how we sold?
   (Finch's "what do I not know?" turned outward.)
9. If you were advising us, what one thing would you change?
10. (Wins) What nearly stopped you from buying?

Write up within a day: outcome, primary reason with a quote, secondary reasons, the
stage that should have caught it, and one change to try.

Fisher's per-deal loss review, for the rep: were the right relationships in place, was
there a relationship we did not know about, and was there enough other pipeline that
this loss did not decide the quarter? He also sends a handwritten thank-you after a loss;
the relationship outlives the deal.

## 7. Pattern to action

| Pattern (with n) | Action | Feeds |
|---|---|---|
| The same rival keeps winning in one segment | refresh the battlecard; train the landmine questions; check whether to compete there at all | `competitive-selling` |
| One objection appears in about half of losses or more | treat it as a positioning, pricing or discovery problem, not a handling problem; add a discovery question that surfaces it early | `objection-handling`, `discovery` |
| High no-decision rate | tighten the Qualified exit (dated reason to act); quantify cost of inaction in discovery | `discovery`, `deal-review` |
| Losses cluster in one segment, size or source | narrow or re-weight the ICP; change list sources | `offer-and-icp` |
| Losing to a cheaper option | fix the value message and packaging before discounting; offer a smaller first scope | `offer-and-icp`, `closing` |
| Wins share a trait (a trigger, a persona, a champion type) | target more of it; write it into the ICP and research brief | `offer-and-icp`, `prospect-research` |
| Late legal or security keeps killing deals | start those reviews during evaluation; prepare a security pack | `closing` |
| A pattern is suspected but n is too small | start capturing the field that would prove it | CRM fields |

Split actions into **systemic** (process, ICP, pricing), **coaching** (a skill one rep
lacks) and **data** (start recording X). Add confirmed learnings to the Learnings table
in `.agents/sales-context.md`.

## 8. Report formats

**Per deal (half a page):** outcome; amount; cycle length; primary reason, quote, source,
confidence; secondary reasons; stage that should have caught it; one change.

**Quarterly:**
```
Headline (two sentences): [the pattern and the change it calls for]
Outcomes: won x / lost to rival x / lost no fit x / no decision x  (n = total)
Win rate: x% including no decision, y% excluding (n)
By cut: [table: segment / source / rival, wins, n, win rate, "anecdote" if n < 10]
Where losses ended: [stage: count of n]
Cycle and size: median days and amount, wins vs losses
Top reasons: [reason: x of n, confidence, one quote]
Actions: systemic / coaching / data, each with an owner and a date
Not enough data yet: [patterns to keep watching]
```
