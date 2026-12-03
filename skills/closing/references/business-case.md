# Business case and ROI one-pager

Read when a champion has to sell the deal internally, finance asks "what's the return?", a proposal needs an ROI block, or a price objection needs numbers instead of adjectives. The method here is general business-case practice adapted for SaaS selling; expert points carry the expert's name.

The case is the buyer's document, built with the buyer's numbers. It must pass the **forward test**: if the champion forwards it to a CFO who has never met you, it still makes sense, every number traces to a source, and nothing in it embarrasses the champion.

## 1. Size it to the deal

| Deal | What to build |
|---|---|
| Small, one decider | A payback line in the proposal: "At [their hours] a week saved, this pays for itself in about [n] months." |
| Mid-market, two to five approvers | The one-page ROI (§4) plus the risks table |
| Enterprise, committee and finance review | The full business case (§3), the one-pager on top, and a finance appendix with the model and TCO (§6) |

## 2. Input rules (the part most cases get wrong)

**Label every input by source and confidence.**

| Label | Meaning | Example |
|---|---|---|
| Buyer-stated | The buyer gave the number | "Ops lead: 6 people spend about 10 hours a week on rescheduling" (call, 4 Mar) |
| Buyer-confirmed | We proposed it, they agreed it | "Loaded cost of 55/hour, confirmed by finance contact" |
| Sourced benchmark | Published figure with a link and date | Only if you can cite it; never a vendor's own unsourced statistic |
| Seller-assumed | Our estimate, not yet checked | "[ASSUMED: 2% no-show reduction]: validate on next call" |
| Missing | Nobody has it | `[MISSING: number of sites]`: a visible placeholder, never a guess |

- If the headline result depends on seller-assumed inputs, say so on the page: "The return rests on two assumptions we have not yet confirmed: [A], [B]."
- **Every claim without customer evidence becomes a question for the next call**, not a statement in the case.
- **Conservative inputs, and let the buyer push them up.** A buyer who raises your estimate owns the number; a buyer who has to cut it stops trusting the rest.
- **Show every formula.** Finance will rebuild it anyway.
- **One resource, one benefit.** An hour saved can be counted once: as cost saved or as capacity redeployed, not both.
- **Hard and soft value stay apart.** Hard: money that leaves a budget line or arrives as revenue. Soft: time freed, morale, brand. The case must stand on hard value alone; soft value is listed, not added.
- **Headcount avoided counts only if the budget line really goes** (a planned hire not made, a contractor not renewed).
- **Revenue gains count at margin**, not top line: extra revenue × the buyer's gross margin.
- **"Why us" cites only differentiators the buyer reacted to** in discovery or the demo. Features they never asked about stay out.

## 3. Business case structure (enterprise)

1. **Summary** (half a page): the problem in their words, what it costs per year, what we propose, the investment, the return, the payback, the recommendation and the decision needed by when.
2. **Current state and its cost**: direct cost (hours, tools, errors, penalties), indirect cost (delays, rework downstream), opportunity cost (revenue or capacity lost). Their numbers.
3. **Desired outcome and why now**: the goal, the date that matters and what drives it (a go-live, a contract end, a budget cycle, a regulation).
4. **Proposed solution, mapped to each outcome**: one row per outcome, what delivers it, how it will be measured.
5. **Investment**: full cost over the term, including the buyer's internal effort (§6).
6. **Return**: value drivers (§5), conservative and expected cases, payback.
7. **Cost of waiting**: monthly cost of the problem × months of delay. This is the honest form of urgency.
8. **Risks and mitigations**: adoption, integration, data migration, vendor risk; each with a mitigation and an owner.
9. **Why us**: two or three differentiators the buyer reacted to, each with proof.
10. **Recommendation and next steps**: the decision asked for, by whom, by when, and the mutual action plan steps that follow.

The champion one-page case in `mutual-action-plan.md` §5 is the short form of this.

## 4. ROI one-pager

> **[Their company]: [problem] business case** · prepared with [champion name], [date] · version [n]
>
> **Today:** [metric 1: value, source label], [metric 2], [metric 3]. Annual cost of the problem: **[total]** (formula below).
>
> **With [product]:** [projected metric 1], [2], [3]. Conservative case.
>
> | | Year 1 | Year 2 | Year 3 |
> |---|---|---|---|
> | Hard value | | | |
> | Investment (subscription + their effort) | | | |
> | Net | | | |
>
> **Year-1 ROI:** (year-1 value − year-1 investment) ÷ year-1 investment = [x]%
> **Payback:** investment ÷ monthly value = [n] months ("does not pay back in the term" if net is zero or negative)
> **Three-year net value:** [total]
> **Sensitivity:** if the gain is only half of our conservative estimate, payback is [n] months and three-year net value is [total].
> **Cost of waiting:** each month of delay costs about [monthly cost of the problem].
>
> **Assumptions (each labelled):** [list, with source label]
> **Soft benefits, not counted above:** [list]
> **Open questions to confirm:** [seller-assumed inputs]

Give three cases only when finance asks: conservative (the headline), expected, optimistic. Lead with conservative. Run sensitivity on the two inputs that move the result most, not on all of them.

## 5. Value drivers and formulas

| Driver | Formula | Watch for |
|---|---|---|
| Labour time saved | hours per task × tasks per year × fully loaded hourly cost × share actually saved | "Share actually saved" is rarely 100%; start at half the vendor estimate |
| Errors and rework | (error rate now − error rate after) × volume × cost per error | Cost per error must come from the buyer |
| Tools replaced | annual cost of each tool retired | Only tools with a real end date; include exit fees |
| Headcount avoided | planned hires not made × loaded cost | Only if the hire was budgeted |
| Revenue gained | extra units or conversions × value × buyer's gross margin | At margin, never top line |
| Revenue protected | customers retained × their annual value × margin | Needs the buyer's churn data |
| Risk reduced | probability of the event × its cost, before and after | Use the buyer's own incident history; label it Assumed otherwise |
| Faster time to value | months earlier × monthly value | Only if the buyer has a dated goal |

Worked line (invented, a scheduling SaaS for clinics): front-desk staff spend 12 hours a week on rescheduling (buyer-stated) × 48 weeks × 32/hour loaded (buyer-confirmed) × 50% saved (seller-assumed, conservative) = 9,216 a year per clinic.

## 6. Total cost of ownership

Show the full cost, not just the subscription. Buyers find hidden costs later anyway; naming them first builds trust, and in a competitive deal it exposes the rival's missing lines.

| Category | Lines |
|---|---|
| Direct | Subscription or licence, implementation or setup fees, training, premium support, add-on modules, usage overages |
| Indirect | Internal IT and admin time, integration work, data migration, customisation, project management, security and legal review time |
| Hidden | The productivity dip while staff switch, running two systems in parallel, cost of delay, the risk and cost of having to switch again, exit and data-export costs |

For a displacement deal, build TCO for both options over the same term. Never guess a competitor's price; use what the buyer shares, labelled Reported.

## 7. Which artefact at which stage

| Stage | Artefact |
|---|---|
| Discovery | Cost of the problem in their numbers (the discovery cost model) |
| Demo | A draft ROI with labelled assumptions, built live or sent after |
| Proposal | The final ROI one-pager plus TCO, walked through live (`proposal-template.md`) |
| Negotiation | Cost of waiting, and the value of each trade (`negotiation-prep.md`) |
| After signature | The same metrics as success criteria for onboarding and the first business review |

## 8. Checks before it leaves your hands

- [ ] Every input has a source label; every seller assumption is listed as an open question.
- [ ] The case stands on hard value alone.
- [ ] Formulas are shown; the sums add up.
- [ ] A sensitivity line shows the result at half the gain.
- [ ] Investment includes the buyer's internal effort.
- [ ] "Why us" cites only differentiators the buyer reacted to.
- [ ] No customer result, benchmark or statistic is invented or unattributed.
- [ ] It passes the forward test.

## Sources
No external statistics are used. Any benchmark a user adds must carry its own link and date checked.
