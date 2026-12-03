# Default stage model: every exit is something the buyer did

Read this when you need to say what stage a deal is really in, check a CRM stage against
the evidence, or set up stages for a team that has none. It is a default for B2B SaaS
sold in one to six months. If `.agents/sales-context.md` or the user's CRM has its own
stage definitions, use theirs and apply the same test to them: can each exit be proven by
something the buyer did?

## 1. The rule behind the model

A stage is a claim about the buyer, not about the seller. "I sent the proposal" is a
seller activity; "their finance lead walked through the price with us and asked about
annual billing" is buyer evidence. Hormozi's habit in pipeline reviews is to ask what the
buyer *did*, not what they said; BAMFAM (book a meeting from a meeting, from the Higher
Levels hosts) adds that a stage with no dated next step is a hope. Both are built in here.

Three consequences:
- **A deal sits at the last stage whose exit it has met.** If the CRM says Proposal but
  nobody on the buyer side has engaged with the price, the deal is in Evaluation, whatever
  the record says.
- **Exits are cumulative.** A deal in Proposal must also still meet the earlier exits. If
  the champion who stated the problem has left, the Discovery exit is no longer met and the
  deal moves back.
- **Moving a deal back is good hygiene, not a bad week.** Saad Khaja's claim is that real
  discovery disqualifies 30–40% of a pipeline; a stage model that never moves deals
  backwards is not being used.

## 2. The stages

| # | Stage | Exit criterion: the buyer has... | Seller activity that does NOT count | Typical proof |
|---|---|---|---|---|
| 0 | Target / prospect (not pipeline) | accepted a first meeting and attended it | sending a sequence, a "sure, send info" reply | calendar invite accepted, call held |
| 1 | Discovery | stated the problem and what it costs them in their own words, named who else is involved in a decision, and agreed a dated next meeting | asking good questions; the rep's own estimate of the cost | notes or transcript with their words; dated invite on both calendars |
| 2 | Qualified | confirmed a reason to act in a time frame (a dated event or a cost of waiting they stated), described how they decide and who signs, and brought or committed a second stakeholder | "they seem keen"; a single enthusiastic contact | buyer-written criteria, an intro email, a stakeholder joining a call |
| 3 | Evaluation (demo, trial or pilot) | agreed success criteria before the evaluation started and then confirmed, in words or writing, that the criteria were met | running the demo; trial accounts created by us; a trial with no criteria | criteria document; buyer's own recap; usage data the buyer reviewed with you |
| 4 | Proposal | had the price walked through live with the economic buyer present or responding, and shared their paper process (security, legal, procurement steps and owners) | emailing the PDF; "they have it" | economic buyer's reply or attendance; buyer's description of the approval path |
| 5 | Commit (paper process) | approved in principle (economic buyer's verbal or written yes), started the paper process on their side, and put a signature date on a shared plan | sending the order form; legal "looking at it" with no named owner | approval email; redlines returned; procurement ticket; mutual action plan with a dated signing step |
| 6 | Closed won | signed | a verbal yes | countersigned order form |
| – | Closed lost | chose another vendor, or told you no | | written decision, reason recorded |
| – | No decision | stopped the project, chose to do nothing, or went silent past the zombie rule | | record the last buyer action and date |

Keep **no decision** apart from **closed lost**. Losing to doing nothing is a different
problem (qualification, urgency, cost of inaction) from losing to a rival (positioning,
price, proof). See `pipeline-and-metrics/references/win-loss.md`.

## 3. Required fields per stage

| From stage | The record must hold |
|---|---|
| 1 Discovery | primary contact, problem in buyer's words, next meeting date |
| 2 Qualified | reason to act and its date (or "none stated"), decision process as described, at least two named people |
| 3 Evaluation | written success criteria, evaluation end date |
| 4 Proposal | economic buyer by name, amount, paper-process steps with owners |
| 5 Commit | signature date agreed with the buyer, open redlines or approvals listed |

A blank required field is not a minor data gap; it means the exit evidence is missing.

## 4. Placeholder probabilities (replace them)

Use these only until the team has its own stage-to-close rates from about four quarters
of closed deals (won ÷ (won + lost + no decision) for deals that reached each stage).
They are a common planning convention, not a benchmark from our sources.

| Stage | Placeholder chance of closing |
|---|---|
| 1 Discovery | 5–10% |
| 2 Qualified | 15–25% |
| 3 Evaluation | 30–40% |
| 4 Proposal | 50–60% |
| 5 Commit | 75–90% |

Two rules when using them: say "placeholder" next to every weighted figure, and apply the
probability of the stage the evidence supports, not the stage in the CRM.

## 5. Right-size the model to the deal

| Deal shape | Stages to use | What to drop |
|---|---|---|
| SMB, one buyer who also signs, cycle under a month | 1, 3, 5 (Discovery, Demo/trial, Commit) | stakeholder exit at stage 2 if the buyer is the economic buyer; paper process if there is none |
| Mid-market, 2–6 people, one to four months | all six | none; paper process may be light |
| Enterprise, committee, procurement, 6+ months | all six, plus a security/legal track run in parallel from stage 3 | none; add "mutual action plan agreed" to the stage 3 exit |

The Higher Levels hosts make the same split: in SMB the economic buyer is often on the
first call and single-threading can be fine; in enterprise the deal runs through a
champion and many teams, and forcing SMB pace turns buyers off.

## 6. Stage-reality check (how to run it)

For each deal:
1. Read the CRM stage.
2. Walk the exits from stage 1 upwards. For each, name the buyer action and where it is
   recorded (email, transcript line, calendar). Grade it Confirmed / Reported / Assumed /
   Unknown (working-rules section 2).
3. The **evidence stage** is the highest stage whose exit and all earlier exits are
   Confirmed. Reported evidence (a champion's say-so) can hold a stage only up to 2.
4. Report: CRM stage, evidence stage, the first missing exit, and the one buyer action that
   would prove it.

Output line: `CRM: Proposal. Evidence: Evaluation (success criteria met, confirmed by
email 14 Oct). Missing: economic buyer has not seen the price. Proving action: CFO joins
the pricing walk-through.`

## 7. Default flag thresholds

Scale them with the cycle. The figures below assume a 60–90 day cycle; halve them for
SMB, double them for enterprise. They are defaults to replace with the team's own.

| Flag | Default trigger | What it usually means |
|---|---|---|
| Stale | no two-way contact for 14 days | the buyer has moved on, or the champion went quiet |
| Stuck | time in stage over 2x the median for that stage | a missing exit nobody is working on |
| Past close date | close date earlier than today | the record is not being kept, or the deal slipped silently |
| Pushed | close date moved 2+ times | no compelling event; seller-owned timeline |
| No next step | no dated next meeting or action | hope, not a stage |
| Single-threaded | fewer than 2 buyer contacts engaged in 30 days, from stage 2 on | one departure or one bad week ends the deal |
| Early stage, near date | close within 21 days but stage 3 or earlier | the close date is a wish |

The `pipeline_calc.py` script computes these from a CSV export.

## 8. Outbound pre-pipeline stages

Before stage 1, outbound work moves through: targeted → in sequence → replied → positive
reply → meeting booked → meeting held. Record the source, signal and channel on every
booked meeting so a won deal can be traced to what created it. Conversion between these
stages is diagnosed in `pipeline-and-metrics` section 2.
