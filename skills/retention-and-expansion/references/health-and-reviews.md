# Health scores, success plans, business reviews, retention maths and the save conversation

Read this when scoring account health, writing a success plan, preparing a quarterly or
executive business review, calculating retention, or handling a customer who wants to cancel
or downgrade. The expert notes are thin here (Heath's signal stories and Hormozi's two
retention numbers are the main expert sources); the scoring model, templates and save
conversation are general customer-success practice, written as editable defaults.

## 1. Customer health score

A health score turns scattered signals into one number per account so the team knows where to
spend the week. It is a prioritisation tool, not a forecast: calibrate it before trusting it.

### Dimensions and default weights

Map every dimension to the same 0–100 scale before weighting. The weights below are defaults;
change them to fit the product, then calibrate (below).

| Dimension | Default weight | What it measures | 100 looks like | 0 looks like |
|---|---|---|---|---|
| Usage depth | 30 | Active users against licensed seats; use of the one or two features tied to the customer's goal | 80%+ of seats active weekly; key feature used every week | Under 20% active; key feature unused |
| Adoption breadth | 20 | Number of teams, use cases or sites live against what was planned | All planned teams live | Only the pilot team, or nobody |
| Relationship | 25 | Sponsor engagement, number of active contacts and levels, champion still in role | Sponsor attended the last review; 3+ active contacts across 2+ levels | Champion gone; single-threaded; no reply to the last two touches |
| Value delivered | 15 | Progress against the success-plan metric and baseline | Target reached or ahead of plan | No baseline, or moving backwards |
| Support and commercial | 10 | Severe open tickets, complaint tone, late payments, requests to reduce seats | No severe tickets; pays on time | Escalated complaint, unpaid invoice or downgrade request |

Write down the scoring rule for each dimension (for example "usage depth = share of seats
active weekly × 100, capped at 100") so two people score the same account the same way.

### The missing-data rule

Missing data is neither healthy nor zero. If a dimension cannot be measured (no product
analytics, no support system, a new account with no baseline yet), leave it out:

```
health = Σ (weight × score) for measured dimensions ÷ Σ (weight) for measured dimensions
coverage = Σ (weight) for measured dimensions ÷ 100
```

Report both. If coverage is under 60%, label the account **insufficient data** rather than a
colour, and the first action is to get the missing data (a usage export, a call with the
sponsor).

### Bands, trend and overrides

| Band | Score | Default action |
|---|---|---|
| Green | 75–100 | Expansion and referral conversations are open |
| Yellow | 50–74 | Find the weakest dimension and fix it this month |
| Red | Under 50 | Owner calls this week with a hypothesis; manager informed |

**Trend beats snapshot.** Compare each score with 30 and 90 days ago. A fall of 10 points or
more in 30 days marks the account **falling**, and a falling green account is more urgent than a
steady yellow one, because something just changed.

**Overrides** that flag an account red whatever the score:
- The champion or sponsor left or changed role.
- The customer visits your pricing page or compares you on review sites within six months of renewal (Heath, Gardner).
- A formal complaint, a legal or security escalation, or a written request to cancel.

Heath's worked example shows why overrides matter: a power user's usage drops four months
before renewal while six seats are added. The seat count looks healthy; the champion check
comes first.

### Calibrate before you trust it

After each renewal cycle, look at the scores 90 days before renewal for accounts that renewed,
expanded, contracted and churned. If churned accounts were green, a weight is wrong or a
dimension is missing. Adjust, and keep a dated note of the weights used. Until one cycle has
been checked, label every output "weights: default, not yet calibrated".

### Worked example (invented)

A clinic-scheduling SaaS, account "Riverside Clinics", renewal in 5 months:

| Dimension | Weight | Score | Measured? |
|---|---|---|---|
| Usage depth | 30 | 70 (56 of 80 seats active weekly) | Yes |
| Adoption breadth | 20 | 50 (2 of 4 planned sites live) | Yes |
| Relationship | 25 | 40 (single-threaded through the clinic manager) | Yes |
| Value delivered | 15 | n/a (no baseline captured at kickoff) | No |
| Support and commercial | 10 | 90 | Yes |

Health = (30×70 + 20×50 + 25×40 + 10×90) ÷ (30+20+25+10) = 5,000 ÷ 85 = 58.8 → Yellow.
Coverage = 85%. Ninety days ago it was 71, so it is falling (−12). Action this week: book a
call with the operations director (second thread), agree the baseline number, and plan the
remaining two sites.

## 2. Success plan template

Write it with the customer at kickoff, in their words, and revisit it at every review.

```
SUCCESS PLAN — [Customer] — owner: [our name] / [their name] — updated [date]

Why they bought (their words): "[ ]"
Business goal: [e.g. cut no-shows]   Metric: [e.g. no-show rate]
Baseline: [number, date measured]    Target: [number] by [date]

Milestones
| # | Milestone | Their owner | Our owner | Due | Status (on track / at risk / done) |
| 1 | [first win, within ~7 days] | | | | |
| 2 | [all planned users live] | | | | |
| 3 | [first measured result against baseline] | | | | |
| 4 | [second team or site live] | | | | |

Stakeholders: sponsor [ ], champion [ ], users [ ], sceptics [ ]
Risks and what we will do: [ ]
Next review: [date]
```

## 3. Quarterly or executive business review

A business review is about the customer's results and next period, not your release notes.
If it could be sent as a newsletter, it is not a review.

**Before the meeting**
- Send the agenda a week ahead and ask the sponsor what they most want answered.
- Pull the numbers: progress against baseline, usage trend, adoption against plan, open issues.
- Check health and decide whether an expansion conversation is appropriate (green, not falling).
- Make sure someone with budget authority is invited; if they cannot come, offer a shorter slot.

**Agenda (45–60 minutes)**

| Section | Time | Content |
|---|---|---|
| Their goals, restated | 5 min | The success-plan goal and target in their words; ask if anything changed |
| Results against baseline | 10 min | Before and after on their metric; credit their team by name |
| What is working and what is not | 10 min | Adoption by team, gaps, open issues, with your honest view |
| Their next period | 15 min | Their priorities for the next quarter; where you can help |
| Plan and owners | 10 min | Updated milestones with owners and dates; any decision needed |
| Product (optional) | 5 min | Only items that serve their next-period priorities |

**After the meeting:** send the updated success plan within one business day, with owners and
dates. If expansion came up, follow the expansion asks in `scripts-and-templates.md`.

## 4. Retention maths: NRR, GRR and logo retention

Use one fixed cohort (customers who existed at the start of the period), one time window, and
exclude revenue from customers who joined during the period.

```
GRR = (starting recurring revenue − contraction − churned revenue) ÷ starting recurring revenue
NRR = (starting recurring revenue + expansion − contraction − churned revenue) ÷ starting recurring revenue
Logo retention = customers at end who were there at start ÷ customers at start
```

**Worked example (invented).** A cohort starts the year at $1,000,000 ARR across 200
customers. Over the year: expansion $150,000, contraction $30,000, churned revenue $70,000,
18 customers lost.

- GRR = (1,000,000 − 30,000 − 70,000) ÷ 1,000,000 = **90%**
- NRR = (1,000,000 + 150,000 − 30,000 − 70,000) ÷ 1,000,000 = **105%**
- Logo retention = (200 − 18) ÷ 200 = **91%**

Reading them: GRR can never exceed 100% because it ignores expansion, so it shows how leaky the
base is. NRR can exceed 100% when customers who stay spend more than leavers took away
(Hormozi's point about the two numbers). Logo retention and revenue retention can tell
different stories: losing many small customers hurts logos more than revenue; losing one large
one does the opposite. Report all three, and separate structural churn (customer closed,
acquired) from voluntary churn, which is the kind you can fix.

## 5. The save conversation

When a customer says they want to cancel or downgrade, the goal is to understand the real
reason and offer the fix that matches it, or to let them go well. A save that relies on
friction or a deep discount buys a few months and teaches customers that threatening to leave
gets a better price.

**Open with a question, not an offer:** "Thanks for telling me directly. Before anything else,
can you help me understand what's changed?" Then listen for the reason, and confirm it back.

| Stated reason | What to ask | Honest offer | Avoid |
|---|---|---|---|
| Too expensive | "Is it the total, or paying for parts you don't use?" | Right-size the plan or seats to actual use; a modest, time-limited adjustment only if tied to something (term, case study) | A deep discount on first ask |
| Not using it | "What got in the way: time, setup, or fit?" | A pause option if your terms allow; a working session to finish setup; re-scope to the use case they do use | Pretending usage is fine |
| Missing feature | "What would you use it for, and by when?" | A workaround that works today, or an honest roadmap answer with no promised date you cannot keep | Promising the feature to save the deal |
| Switching to a competitor | "What did they show you that we didn't?" | A side-by-side on the thing they care about; if the competitor fits better, say so and make leaving easy | Running down the competitor |
| Champion left or reorganisation | "Who owns [goal] now?" | A fresh kickoff with the new owner, rebuilt around their goals | Waiting for the new person to find you |
| Bad experience (support, outage, onboarding) | "What would put this right?" | Own it specifically, fix the cause, name a person; make good on anything they did not receive | Defending the record |
| Business closed, acquired or out of budget | "Is there a timing that would make sense later?" | Let them go gracefully; offer data export and a check-in date | Pressure of any kind |

Rules:
- Cancellation stays easy and visible. Never hide the cancel path, add obstruction steps, or
  keep billing after a clear request. Some jurisdictions regulate how subscriptions must be
  cancellable; not legal advice, check your own counsel.
- Put any agreed change in writing the same day, with the date it will be reviewed.
- Log every cancellation reason; the pattern across accounts is the product team's best input.
- If they leave, ask what would have kept them and when you may check back, then do it.

**Self-serve accounts.** Build the same logic into the cancel flow: one question asking the
reason, then one matched offer (downgrade, pause, help), with "cancel anyway" always one click
away. Recover involuntary churn from failed payments with card-expiry reminders before the
date, automatic payment retries, and short, plain dunning emails with a direct update link.
This is billing and product work more than sales work.

## Sources

Retention formulas checked 3 December 2026 against published definitions (fixed cohort,
same time window, new customers excluded, GRR capped at 100%):
- Gainsight, "Net Revenue Retention: How to Calculate NRR with Benchmarks": https://www.gainsight.com/blog/net-revenue-retention
- Corporate Finance Institute, "NRR meaning and calculation guide": https://corporatefinanceinstitute.com/resources/valuation/nrr-meaning-calculation-guide/
