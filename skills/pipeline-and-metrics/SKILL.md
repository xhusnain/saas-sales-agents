---
name: pipeline-and-metrics
description: 'Use whenever the user wants a sales calculation or metric across deals: how many calls, emails or meetings a day to hit a quota or revenue target, stage-to-stage conversion, reply rate vs positive reply rate, how many sends an A/B test needs or whether a result is significant, win/loss for a quarter, benchmarks, routines, or hiring and coaching reps. Shows the arithmetic, attributes every benchmark and never invents averages. For one deal or a pipeline export, see deal-review.'
---

# Pipeline and metrics

Sales becomes arithmetic once you know your ratios. This skill works back from a revenue
number to deals, opportunities, meetings, conversations and dials or emails per day; finds
the stage where the funnel leaks and the one behaviour that fixes it; measures outbound on
positive replies and tests changes with sample sizes that can actually prove something;
learns from closed deals through win/loss review; sets the routine that keeps the activity
happening; and, for anyone managing or hiring, covers how to build, pay, ramp and coach a
team. Reviewing specific deals, pipeline flags and forecast categories live in
`deal-review`. Default context is B2B SaaS sold by SDRs, AEs or a founder.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

0. **Read `.agents/sales-context.md`** if it exists (it may hold deal size, win rate,
   channels and past learnings) and anything the user pasted. Ask only for what is missing.
1. **Find the job.** Pick one: (a) activity plan from a target, (b) funnel diagnosis, (c)
   outbound measurement and testing, (d) win/loss review across closed deals, (e) routine
   design, (f) team building or coaching, (g) AI workflow for reps. Most requests are (a)
   or (b); do those first if unclear. "Review my pipeline", "is my forecast realistic",
   "is this deal real" and "what if this deal slips" go to `deal-review`.
2. **Ask only for what is missing.** For (a): target revenue and period, average deal size,
   win rate, meeting-to-opportunity rate, show rate, set rate and connect rate (phone) or reply
   and reply-to-meeting rates (email), channel split, selling days. For (b): the last 30+ days
   of counts at each stage. For (c): prospects contacted, replies by class, sends per variant.
   For (d): a closed-deals export with outcome, amount, dates, last stage and reason. If the user has no rates yet, use the planning defaults in the method below,
   label them as placeholders, and tell them to replace them after 30 days of tracking.
3. **Run the method** for that job (sections below). For (a), run the calculator in
   `scripts/activity_calc.py` or do the same steps by hand, and always show the table.
4. **Sanity-check the result** against capacity (dials one person can make, meetings one AE can
   run) and against the coverage rule. If the plan needs 215 dials a day from one rep, say so
   and give the three ways out: more people, better rates, bigger deals.
5. **Output:** the table, the one or two numbers that matter most, the single stage to fix
   first with the drill, and a daily/weekly schedule if asked. Keep it to one screen.

## 1. The activity calculator

Work backwards, one stage at a time. Round every count up.

| Step | Formula | Example (placeholders) |
|---|---|---|
| Deals needed | target / average deal size | 300,000 / 15,000 = 20 |
| Qualified opportunities | deals / win rate | 20 / 25% = 80 |
| First meetings held | opportunities / meeting-to-opportunity rate | 80 / 50% = 160 |
| Meetings booked | held / show rate | 160 / 75% = 214 |
| Live conversations (phone) | booked from phone / set rate | 129 / 20% = 645 |
| Dials | conversations / connect rate | 645 / 5% = 12,900 |
| Replies (email) | booked from email / reply-to-meeting rate | 85 / 30% = 284 |
| Emails sent incl. follow-ups | replies / reply rate | 284 / 3% = 9,467 |
| Per day | each total / selling days | 60 days: 215 dials, 158 emails |

Then three checks:
- **Capacity.** Divide daily dials and emails by what one rep can sustain. Benchmarks claimed
  in the notes: Murray's standard for a mid-market SDR is 50 dials plus 25 emails or LinkedIn
  notes a day; Murray says 100+ emails a day including follow-ups is possible with segment-level
  templates; Hormozi's closers do a 50-dial outbound block. If one person cannot do it, the plan
  needs more people, better rates or a larger deal size.
- **Coverage.** Opportunities x deal size should be at least 1 ÷ win rate times the target
  (25% win rate needs about 4x). Erik Fisher's personal rule is 4x self-sourced pipeline: below
  it, steady attainment is unlikely. If the conversion maths creates less, the win rate is
  probably optimistic. Live coverage from a CRM export: `deal-review`'s `pipeline_calc.py`.
- **Lag.** Activity this month closes after one sales cycle. If the cycle is 90 days, today's
  dials pay next quarter; plan the ramp accordingly.

Script: `python3 scripts/activity_calc.py --target 300000 --deal 15000 --win 0.25
--meeting-to-opp 0.5 --show 0.75 --set 0.2 --connect 0.05 --days 60 --phone-share 0.6
--email-reply 0.03 --reply-to-meeting 0.3 --rep-dials 100 --rep-emails 100` prints the table,
reps needed and the coverage check.

Worked examples, planning defaults and where every benchmark comes from:
`references/benchmarks-and-diagnostics.md`.

### Planning defaults when the user has no data

Use the user's own numbers the moment they exist. Until then, pick the row closest to their
market and say whose numbers they are. They differ by an order of magnitude, which is the point:
copy nobody's ratios blindly.

| Source | Dial to conversation | Conversation to meeting | Show | Other |
|---|---|---|---|---|
| Eric Finch (US tech) | about 5% | 20% (or 2 in 5) | – | 100 dials gives about 1 meeting; 50 dials can give 1 |
| Connor Murray (US SaaS SDR) | answer rate is the first lever | set rate is the second | – | 1-point gains in each can double meetings |
| Saad Khaja (UAE/India services) | 10–60%, plans with 40% | 10% planning, 30–40% for good callers | about 50% | about 10 meetings per sale |
| Hormozi (inbound, phone sale) | 30 connects gives about 10 real conversations | 2–3 sets from those | 60% gate, 70–75% target | 5 sets per close as goal |

Win rate and meeting-to-opportunity rate: use the company's own closed-won history. The notes
give no general SaaS benchmark; Murray uses 20–30% opportunity-to-close as an example for a
$100k deal, and Saad says 30–40% of sales calls should close within a month for a service offer
priced right.

## 2. Diagnose the leak before blaming the rep

Track every stage for 30 days (Saad: the four ratios stay stable unless something drastic
changes, so 30 days tells you what the target costs). Then fix the weakest stage, one variable
at a time against a baseline (Finch: reps who change everything every week learn nothing).

| Symptom | Likely cause | First fix |
|---|---|---|
| Too few dials or sends | no time blocks, admin creep | Block the calendar; audit 15-minute blocks for real selling time |
| Low connect rate | system, not rep: bad numbers, wrong hours, stale lists, slow speed to lead | Find the hours people answer; dial in sprints there; audit data |
| Connects that die in 30 seconds | weak opener, no clear ask, first objection unhandled | Game-tape the first 30 seconds of 10–30 calls; drill the ask and "I'm busy" |
| Conversations but no meetings | no clear desired state or no obstacle surfaced | Find the moment on tape; drill drawing out the goal and "what's in the way?" |
| Few replies of any kind | deliverability first, then list, then subject and opener (open rates are unreliable, so do not diagnose from them) | Check inbox placement and bounces (`email-deliverability`); then test the list; follow up within 48 hours |
| Replies, but few positive | wrong persona or offer, passive language, weak interest-based CTA | Test the list and offer first; direct ask; cut "if you're interested" |
| Replies but no meetings | the "why you" paragraph names the wrong priorities | Rewrite the priorities for that persona |
| Meetings booked, few show | weak qualification, long gap to the meeting, bad slot | Book same or next day; confirm; qualify on the set call |
| Meetings held, few opportunities | list and account qualification | Tighten persona and account criteria |
| Opportunities small | targeting | Move up-market or to segments with bigger deals |
| Right people show and do not buy | offer, readiness, or skill | Fix the offer first; then trace intro, discovery, pitch or close on tape |

Full metric to root cause to drill tables, for SDRs and closers: `references/benchmarks-and-diagnostics.md`.

### Per-stage conversion: find the pair that leaks

Compute conversion for each pair of adjacent stages over the same cohort (deals that
entered stage A in a period, and how many reached stage B), never from where today's open
deals happen to sit. Compare each with your own 30-day or quarterly baseline, not with
someone else's absolute numbers.

| Stage pair below baseline | Usually points to | Look at |
|---|---|---|
| Prospects contacted → positive reply | list, offer, deliverability | section 4; `cold-email`; `email-deliverability` |
| Dial → conversation | data quality, calling window | when people answer; number quality |
| Conversation → meeting | opener, value statement, the ask | first 30 seconds on tape; the ask |
| Positive reply → meeting booked | response speed, CTA, qualification | reply time (minutes, not hours); one clear time offer |
| Meeting booked → held | booking lag, no confirmation, weak reason to attend | book within days; confirm; agenda in the invite |
| Meeting held → qualified opportunity | list and account fit, discovery depth | ICP criteria; `discovery` exit criteria |
| Qualified → evaluation | no dated next step, long gaps between meetings | BAMFAM; meeting gaps |
| Evaluation → proposal | demo not tied to their stated needs; decision maker absent | `demo`; who attended |
| Proposal → won | price surprise, procurement not foreseen, champion not mobilised | `closing`; `deal-review` champion test |
| Any late stage → no decision | no compelling event, cost of inaction never established | win/loss (section 5) |

Leak alerts worth automating (from Saad's published CRM spec): booking lag over 4 days,
follow-ups untouched for 7+ days, signed orders unpaid for 14+ days.

Two rules from the notes:
- **Fix the system before the person.** Saad: lifting first-touch alone (enquiries actually
  called) can raise revenue with no change to the sales call; when a ratio drops, ask "what
  changed in the system?" Hormozi: low connect rates are usually lists, numbers and timing.
- **Activity before quality, then quality.** Murray's order for a rep behind pace: territory
  history (a data point, not an excuse) then activity against top performers then open, reply
  and set rates against peers, then call review.

## 3. Daily and weekly routines

Inputs are the floor, not the goal (Finch: top reps treat the daily number as the minimum they
never miss). Measure conversations, not only dials: Saad's standard is about 240 minutes of real
talk time a day, and his 15-minute audit (credited to Hormozi) shows how much of the day was
selling versus activity that only felt like it.

| Role | Day | Week |
|---|---|---|
| SDR (Murray) | First hour: email block (new list plus follow-ups due). Rest: call the people emailed yesterday, ABAB rotation across two lists of ~100 | New list every 7–10 days; recycle old lists after 6–8 weeks; weekly plan with your AE |
| AE, self-sourcing (Fisher, Finch) | Prospecting block every day; calls; MEDDPICC gap check on live deals | 1–2 hours each weekend: follow-ups, Monday list, deal reviews (Fisher's habit; optional) |
| Closer (Hormozi) | Every hour assigned: "hunt" (prepare, prospect, notes) vs "kill" (on calls); 50-dial outbound block; end-of-day CRM outcomes and worst call submitted | Five worst calls reviewed; one-to-one with one focus |
| Solo founder (Saad) | Cold call in the morning to book 4–5 meetings; sales calls in the afternoon; content in the evening | Review the four ratios; adjust one thing |
| Manager (Hormozi) | Review yesterday's numbers; kickoff; pipeline inspection 30 min; live listening; role-play | Weekly one-to-ones; monthly all-hands |

Daily non-negotiables (Hormozi's version for his team): consume 20 minutes of customer or prospect
material, one role-play, one call review, the outbound block. Saad's team version: 30 minutes
before the day, one call review and one hard role-play.

**Two jobs, always both.** Every seller is creating pipeline, advancing pipeline or closing
(Murray, Finch). An AE who stops prospecting because they "close" fails (Fisher). Prospecting
only when the pipeline is empty keeps you desperate (Saad).

**Spend time unevenly.** Give a $20k deal the hours of a $20k deal; let small deals run on a
framework and keep the hours for big ones (Finch, Murray). In a new territory start closest to
the money: renewals due this year, open opportunities, installed base, then net-new (Murray).

## 4. Measuring and testing outbound

**Headline metric: positive reply rate** = positive replies ÷ prospects contacted, scoring
only each prospect's first reply, with out-of-office and bounces excluded. Opens are not a
metric any more (Apple's Mail Privacy Protection hides whether an email was opened), and
total reply rate mixes "yes, Tuesday" with "remove me": 1% replies at 70% positive (0.7%)
beats 5% at 10% positive (0.5%). Track unsubscribe and hostile-reply rates beside it as risk
metrics, and judge campaigns finally on meetings held and qualified opportunities per 1,000
prospects. Any benchmark is someone's: one agency's playbook calls 1% positive good and 2%
great; your own three-week baseline wins.

**Experiments.** Baseline first (one campaign, about three weeks), then one variable at a
time in priority order: list, offer, subject, opener, call to action, timing, length. Write
the hypothesis, what is held constant, and the win / lose / inconclusive thresholds before
launch; run both arms on the same days; read the result on the date set.

**Sample size per arm** (two-sided 95%, 80% power, two-proportion test; our calculation,
checked against a published formula):

| Baseline | Detect | Prospects per arm |
|---|---|---|
| 1% | 1.5% | ~7,750 |
| 1% | 2% | ~2,300 |
| 2% | 4% | ~1,150 |
| 3% | 6% | ~750 |
| 5% | 10% | ~440 |

So "500 per variant" cannot detect 1% vs 2%. At founder volume, test bold changes (offer,
angle, persona), not word swaps, and read the content of replies. Zero replies in 150 sends
happens about 22% of the time even when the true rate is 1%. Full template, reply classes,
day-21 campaign review, call-opener tests and the formula:
`references/experiment-design.md`.

## 5. Learning from closed deals (win/loss)

Run monthly or quarterly across closed deals, and after any big or surprising result.
- **Four outcomes:** won, lost to a rival, lost for no fit, and **no decision**, which is kept
  apart because doing nothing is often the biggest competitor and has a different fix.
- **Evidence rule:** one primary reason per deal, with a quote or event, its source and a
  confidence tag. CRM reasons are rep-entered and skew to "price" and "timing"; re-read those
  through `objection-handling`'s diagnosis before believing them.
- **Counts always with n:** "6 of 9 losses to Rival A", never "most". Under about 5 deals is a
  signal to watch; under about 10 in a cut is an anecdote. Win rate comes from closed deals
  only, shown with and without no decision.
- **Link each loss to the stage exit that should have caught it** (stage model in
  `deal-review`), and turn patterns into changes in `objection-handling`, `offer-and-icp`,
  `discovery` and `competitive-selling`.
- **Interview buyers** 2–4 weeks after the decision, by someone other than the rep, as
  learning not selling. Fisher's rep-level loss review: were the right relationships in place,
  was there one we did not know about, was there enough other pipeline?

Script: `python3 scripts/winloss_calc.py closed.csv --by "Segment,Lead Source,Competitor"`
prints the outcome split, win rate by each cut with n (and an anecdote label), where losses
ended, median cycle and amount for wins vs losses, and reason counts. Method, interview guide,
pattern-to-action map and report formats: `references/win-loss.md`.

### Pipeline reviews and forecasts moved to `deal-review`

Per-deal inspection (Hormozi's "looking for dead bodies": open each deal, read the emails,
check the stage against what the buyer did), stage exit criteria, flags, forecast categories,
slip scenarios and the forecast-call narrative are in `deal-review`, with
`deal-review/scripts/pipeline_calc.py` for CSV exports. What stays here is the activity side: Hormozi's
hunt list (booked first meetings not yet held; deals with a next meeting; showed-and-did-not-buy,
no-shows and "not now" from the last 60 days, newest first; referrals) and two planning facts.
- **Variance is real.** Finch: 2–4 bad months at a good company in a fair territory can be
  variance; compare with peers before blaming yourself or the company.
- **Seasonality.** Finch: late November to New Year and the US 4 July week are the slowest;
  deals one or two months old pause in December. Q1 brings job changes and budgets (Sell Better).

## 6. Building and coaching a team

Read `references/team-building.md` for hiring processes, interview questions, ramp gates, bootcamp,
compensation maths, scorecards, one-to-ones, call reviews and when to cut. The rules that decide
most outcomes:

- **Do not hire into nothing.** Before the first rep: you (the founder) have closed the first
  customers yourself (Finch: 3–5, ideally up to 10), you can show the numbers on one screen (leads
  and sources, show rate, your close rate, deal size, cycle length) and you have at least one
  sequence and call script that demonstrably converts. Hormozi's version: a frame (what the buyer
  sees before the call) and a script, proven by you first. "Never two news": a new person on an
  unproven process tells you nothing.
- **Hire in batches, pay above the floor.** Training five costs about the same as training one, and
  with five you learn whether the process works (Hormozi). Below-market pay buys a six-month stepping
  stone (Murray, Finch).
- **Start new reps on proven words, not a library.** Templates and scripts with a known hit rate, a
  simple daily cadence, sit with them while they send and call. A rep without a win in 4–6 weeks
  decides sales is not for them (Murray).
- **Coach one thing at a time,** in observable behaviour, trained by modelling and role-play
  (Hormozi, Leese, Elliott). One KPI and one behaviour per rep per week.
- **Match the meeting bar to the quota.** Full BANT on a cold call plus 15–20 meetings a month is
  impossible; qualified persona plus clear need is the middle ground (Murray). Pay setters on outcomes
  that make them qualify (Hormozi pays on closes; for long enterprise cycles, on qualified shows).

## 7. AI in the rep's workflow

Read `references/ai-workflows.md` for the assistant setups and prompts. Short version: give AI the
repeated, hated admin (transcript to CRM fields, follow-up email, account research, call prep, deck
text, self-coaching), with one assistant per task loaded with your own best examples and output
format, and one persistent project per account holding every transcript. Do the task by hand first
so you can judge the output ("you can't scale a turd", Finch). Check company policy before uploading
customer material.

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Planning to raw activity ("100 calls a day") with no target behind it | Start from target / deal size and work down the funnel |
| Using someone else's ratios as your plan | Use them for week one only; track your own four ratios for 30 days |
| Judging after 20 calls | Saad: no verdict before hundreds of conversations; Hormozi: "volume negates luck" |
| Changing the script, list and offer at once | One variable at a time against a baseline |
| Counting dials as the outcome | Track conversations and talk time; dials are an input |
| Treating a booked meeting with no date as pipeline | No dated next step = not a stage |
| Optimising for meetings, not revenue | Sell Better (Buckley): a record 56-meeting month converted little; track meeting-to-opportunity and deal size per rep |
| Coaching ten things after a bad call | Pick the one stage that failed; drill it until fixed |
| Hiring a rep to "figure out sales" | Prove the motion yourself first |
| Forecasting a deal because the champion is enthusiastic | Use `deal-review`: categories are set by buyer evidence, not enthusiasm |
| Calling an A/B winner on a few hundred sends | Check the sample-size table; at low volume test only bold changes |
| Judging email on open rate | Positive reply rate per prospect, with unsubscribe and hostile rates as guardrails |
| Win rate that includes open deals | Closed deals only, with n, shown with and without no decision |
| Accepting "price" as the loss reason | One primary reason per deal with a quote and source; re-read price and timing |

## Where the experts disagree

| Question | Positions | Default for B2B SaaS |
|---|---|---|
| Numbers game or skill game? | Murray, Finch, Hormozi: ratios and volume. Miner: skill beats volume. Saad said both at different times (2024 "not a numbers game", 2026 "it is"). | Both: skill sets the ratios, volume multiplies them. Fix the worst ratio first, then add volume |
| Dials or talk time? | Most sources count dials; Saad counts 240 minutes of talk time | Track dials as input, conversations and talk time as the real output |
| How many channels? | Murray: two (call plus email) is enough; a third looks try-hard. Sendoso's CEO: single-channel is dead, use 2–5 | Start with call plus email; add a channel only when the first two are measured and stable |
| Meeting qualification bar | Saad runs BANT on the cold call (when his calendar is full); Murray says persona plus need, find the rest in the meeting | Persona plus clear need for SDR-set meetings; tighten only if AEs are full |
| Pay setters on what? | Hormozi: on closes (not sets or shows), except long enterprise cycles. Murray: meetings, qualified opportunities, pipeline value | SaaS with long cycles: qualified opportunities plus pipeline value, with a closed-won kicker |
| Scripts | Hormozi: memorise a script word for word. Saad: learn the flow, never a script | New reps: script until automatic. Experienced reps: flow with fixed asks |
| Who to hire first | Hormozi: setters if little inbound, closers if plenty. Finch: founder sells first, then one rep with honest numbers | Founder closes first customers; first hire matches the constraint (meetings or closing) |

## Quality checklist (run before handing over)

- [ ] Every number is either the user's own or labelled with whose claim it is.
- [ ] The calculator table shows each stage, the rate used and the per-day figure.
- [ ] Capacity and coverage (1 ÷ win rate, or Fisher's 4x) were checked, and an impossible plan is called impossible.
- [ ] Sales-cycle lag is mentioned when the period is shorter than the cycle.
- [ ] The diagnosis names one stage to fix first and one drill, not a list of ten.
- [ ] Routines fit the role (SDR, AE, founder, manager) and the user's calendar.
- [ ] Outbound is judged on positive reply rate; any test result states n per arm and whether the sample could detect the difference.
- [ ] Win/loss counts are "x of n", no decision is its own outcome, small cuts are labelled anecdotes.
- [ ] Deal-level review and forecast questions were handed to `deal-review`.
- [ ] No tactic depends on deception or pressure; consumer-only tactics are flagged.
- [ ] No company names of the user's own; examples use placeholders.

## Related playbooks

- `deal-review`: one deal or a pipeline export: stage-reality check, qualification,
  forecast categories, slip scenarios, `pipeline_calc.py`. Hand off for "review my
  pipeline", "is my forecast realistic" or any named deal.
- `cold-email`: when the funnel diagnosis or a test points at the list, offer or copy.
- `email-deliverability`: when replies of every kind drop, before blaming the copy.
- `offer-and-icp`: when win/loss shows the losses cluster in a segment or against the
  same alternative.
- `objection-handling`: when one objection appears in about half of losses or more.

## Learned from

Alex Hormozi ($100M Sales Team and Scale or Fail); Connor Murray and Eric Finch (Tech Sales With
Higher Levels), with guests Kris Rudeegraap and several over-quota SDRs and AEs; Saad Khaja
(saadsells); Erik Fisher, Scott Leese, Dan Martell, Andy Elliott (expert interviews); Jeremy Miner
(NEPQ); Sell Better (Daily Sales Show) reps. The experiment template, reply classes, per-stage diagnosis and win/loss
method are general B2B practice in our own words; the sample-size table is our own
calculation (sources in `references/experiment-design.md`).
