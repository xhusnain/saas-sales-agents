# Forecast categories, coverage, slip scenarios and the forecast call

Read this when putting deals into forecast categories, checking whether a number is
believable, modelling what happens if a deal slips, or writing the narrative for a
forecast call or a manager one-to-one. The expert notes say little about formal
forecasting; the category definitions and checks below are general practice, written so
every category rests on buyer evidence from `stage-model.md`.

## 1. Categories defined by buyer evidence

| Category | Entry rule: the buyer has... | Typical evidence stage | Not enough on its own |
|---|---|---|---|
| Closed won | signed | 6 | a verbal yes |
| Commit | had the economic buyer approve in principle, started their paper process, and agreed a signature date inside the period on a shared plan; no open blocker you know of | 5 | "champion says it's done"; an order form sent |
| Best case | met every exit to stage 3 or 4, with a dated reason to buy this period, but one named thing is still open (economic buyer sign-off, security review, budget release) | 3–4 | a demo that went well |
| Pipeline | real, qualified (stage 2+), but the timing or a gate is not proven for this period | 2–4 | |
| Omitted | stage 1, or failing the zombie rule, or no buyer action in the stale window | 0–1 | |

Rules:
- A deal is in the lowest category its weakest required item allows. One open item
  stops Commit.
- Write the open item next to every Best case deal: "Best case: needs CFO approval at the
  20 Nov budget meeting."
- Never move a deal up because the period is short of the number. Move it up because the
  buyer did something.
- The labels match the Commit / Best case / Pipeline buckets used by Anthropic's sales
  plugin and most CRMs, so the output drops into either.

## 2. Weighted pipeline and coverage

**Weighted pipeline** = sum of (amount x probability) for open deals closing in the
period. Use the team's own stage-to-close rates from about four quarters of closed deals.
Without them, use the placeholder bands in `stage-model.md` section 4 and print
"placeholder weights" next to the figure.

**Win rate** is computed from closed deals only: won ÷ (won + lost + no decision), over a
stated period. Open deals never enter the denominator (a common error in pipeline
scripts that mix open and closed deals gives a falsely low win rate). Say n.

**Coverage** = open pipeline closing in the period ÷ remaining gap (target − closed won).

| Coverage rule | Whose | Use |
|---|---|---|
| 1 ÷ win rate | general practice | the honest required multiple: a 25% win rate needs about 4x, 33% about 3x |
| 3x the remaining gap | common heuristic | quick check when no win-rate history exists |
| 4x quota in self-sourced pipeline | Erik Fisher (enterprise AE) | his personal rule; below it, steady attainment is unlikely |

Show three figures when you can: raw (all open), weighted, and adjusted (raw minus stale,
pushed-twice and single-threaded late-stage deals). Read the direction across periods:
raw falling while weighted rises means too little new pipeline; both flat means deals are
not converting.

**Point of no return** = period end − median sales cycle. A deal not yet created by then
will not close in the period, so new pipeline after that date is next period's.

## 3. Sanity checks on any forecast

Raise each one that applies:
- One deal is more than about 30% of the forecast (concentration risk).
- More than about 40% of the number is expected in the last week of the period.
- The number needs deals that do not exist yet.
- A close date is earlier than the median remaining cycle from the deal's evidence stage.
- Commit deals have no dated signature step, or the economic buyer is unknown.
- The forecast moved up with no new buyer action recorded.

## 4. Slip scenario

For any deal the user is worried about, or the largest Commit deal by default:

1. Recompute with the deal **slipped** (out of the period), **shrunk** (to the size the
   buyer's stated budget supports), and **lost**.
2. For each case show: commit, best case, gap to target, coverage of the new gap.
3. List realistic substitutes: deals active in the last 14 days, closing in the period,
   one stage below Commit. **Realism bar:** a deal that needs more than one stage advance
   in under two weeks is not a substitute.
4. If no substitute clears the bar, say so, and give the date by which new pipeline would
   have to exist (point of no return).

| Case | Commit | Best case | Gap to target | Coverage of gap |
|---|---|---|---|---|
| As forecast | | | | |
| Deal slips | | | | |
| Deal shrinks to [amount] | | | | |
| Deal lost | | | | |

## 5. Comparing two snapshots

When the user gives this week's and last week's export, list changes in four groups:
moved up, slipped (date or category moved back), added, gone. A deal missing from the new
file is "closed or removed, outcome unknown" until the user confirms; never assume it was
won.

## 6. Forecast-call narrative (template)

Keep it to one screen. Fill only from the data; anything missing stays a placeholder.

```
Forecast for [period], as of [date]
Target [x]  |  Closed won [x]  |  Commit [x]  |  Best case [x]  |  Pipeline [x]
Call: [number] ([commit + named best-case deals]); confidence and why in one line.

Changes since [last date]
- Moved up: [deal, amount, the buyer action that moved it]
- Slipped: [deal, from > to, reason in the buyer's terms]
- Added / gone: [deals]

Commit (one line each)
- [Deal, amount, close date]: [the buyer evidence], [the remaining step and its date]

Best case (one line each)
- [Deal, amount]: open item [x], decided on [date] by [person]

Risk to commit
- [Deal]: [risk], mitigation [action, owner, date]

Asks
- [Specific help: an executive call, a pricing approval, security support], by [date]
```

## 7. Running the forecast call (manager)

- Challenge at least one Commit deal per call: "What did the buyer do this week that
  supports Commit?"
- Every deal discussed leaves with an owner and a dated next action.
- Mid-period early warning, in three lines: the number, the cause, the plan.
- Questions that make the call go well are not progress (Finch). A deal is forecastable
  when the decision process, the economic buyer and a dated next step are known.
- Protect internal credibility: Murray's lost RFP had engineers working weekends on a deal
  that was never qualified. A late downgrade costs more than an early one.

## 8. Forecast accuracy

Track per rep and per team, every period:
- **Accuracy:** actual ÷ forecast at a fixed point (for example, week 3 of the quarter).
- **Commit conversion:** won from Commit ÷ Commit.
- **Bias:** average of (forecast − actual) ÷ actual over several periods. Persistently
  positive means optimistic calls ("happy ears"); persistently negative means
  sandbagging. Mean absolute percentage error shows size; the signed average shows
  direction.
- Variance is real: Finch notes that 2–4 bad months in a fair territory can be noise;
  compare with peers before drawing conclusions.
