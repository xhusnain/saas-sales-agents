# Forecast, coverage, pipeline checks, slip scenarios

General practice, each resting on buyer evidence from `stage-model.md`.

## 1. Categories
Definitions: SKILL.md §8. Not enough: a verbal yes (won), "champion says it's done" or an order form sent (Commit), a good demo (Best case). A deal sits in the lowest category its weakest item allows; write the open item beside every Best case deal; never move a deal up because the number is short. Labels match Anthropic's sales plugin and most CRMs.

## 2. Pipeline export checks (from the CSV)
**Flags per open deal** (defaults; scale with cycle): stale (last activity over 14 days); past close date; pushed 2+ times; no next step (blank or dated before today); single-threaded (under 2 contacts, from the second open stage); stuck (days in stage over 2x the stage median from closed history, else from open deals in the file, labelled "snapshot"; skip stages with under 3 deals); early near date (closing within 21 days in the first half of the stage order).

**Weighted pipeline** = sum of amount × stage probability, open deals closing in period; without own rates use placeholders Discovery 0.10, Qualified 0.20, Evaluation 0.35, Proposal 0.55, Commit 0.80, labelled "placeholder".

**Win rate** = won ÷ (won + lost + no decision), closed deals only, never open ones; print n.

**Coverage** = open pipeline closing in period ÷ (target − closed won). Show raw, weighted, adjusted (minus stale, pushed, single-threaded, past-date) and commit. Required multiple ≈ 1 ÷ win rate (25% needs about 4x); 3x as a heuristic without history; Fisher's personal rule: 4x quota in self-sourced pipeline. Raw falling while weighted rises: too little new pipeline. **Point of no return** = period end − median cycle.

## 3. Slip scenario
Default: largest Commit. Recompute commit, best case, gap and coverage with it **slipped**, **shrunk** (to the buyer's stated budget) and **lost**. Substitutes: open, active in 14 days, closing in period, at most one stage below Commit; needing more than one stage advance in under two weeks does not count. None? Say so and give the point of no return.

## 4. Sanity checks
One deal over about 30% of forecast; over about 40% in the last week; the number needs deals that don't exist; close date sooner than the median remaining cycle; Commit without dated signature step or known EB; forecast up with no new buyer action. A deal missing from a new snapshot is "outcome unknown", never assumed won.

## 5. Forecast-call narrative
```
Forecast for [period], as of [date]: Target | Closed won | Commit | Best case | Pipeline
Call: [number] ([commit + named best-case deals]); confidence and why.
Changes: moved up [deal, buyer action] / slipped [deal, reason] / added, gone
Commit: [deal, amount, date]: [buyer evidence], [remaining step, date]
Best case: [deal]: open item [x], decided [date] by [person]
Risk to commit: [deal]: [risk], mitigation [action, owner, date]
Asks: [specific help] by [date]
```
Managers: challenge one Commit per call ("What did the buyer do this week that supports Commit?"). Good questions are not progress (Finch). Downgrade early (Murray's engineers worked weekends on an unqualified RFP). **Bias** = average (forecast − actual) ÷ actual: positive is happy ears, negative sandbagging.
