---
name: pipeline-and-metrics
description: 'Use whenever the user wants a sales calculation or metric across deals: how many calls, emails or meetings a day to hit a quota or revenue target, stage-to-stage conversion, reply rate vs positive reply rate, how many sends an A/B test needs or whether a result is significant, win/loss for a quarter, benchmarks, routines, or hiring and coaching reps. Shows the arithmetic, attributes every benchmark and never invents averages. For one deal or a pipeline export, see deal-review.'
---

# Pipeline and metrics

Sales becomes arithmetic once you know your ratios: work back from a target to daily
activity, find the leaking stage, test outbound properly, learn from closed deals, and build
the routine and team. Single deals and forecasts live in `deal-review`. Default context: B2B
SaaS sold by SDRs, AEs or a founder.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

1. **Find the job:** (a) activity plan from a target, (b) funnel diagnosis, (c) outbound
   measurement and testing, (d) win/loss across closed deals, (e) routines, (f) team building
   or coaching, (g) AI workflow for reps. If unclear, do (a) or (b). "Review my pipeline",
   "is my forecast realistic", "is this deal real", "what if this deal slips" go to `deal-review`.
2. **Inputs.** (a): target and period, average deal size, win rate, meeting-to-opportunity,
   show, set and connect rates (phone) or reply and reply-to-meeting rates (email), channel
   split, selling days. (b): last 30+ days of counts per stage. (c): prospects contacted,
   replies by class, sends per variant. (d): closed-deals export with outcome, amount, dates,
   last stage, reason. No rates yet: use the planning defaults below, label them placeholders,
   and tell the user to replace them after 30 days of tracking.
3. **Run the method** (sections below). For (a) always show the table.
4. **Sanity-check** against capacity and the coverage rule. If the plan needs 215 dials a day
   from one rep, say so and give the three ways out: more people, better rates, bigger deals.
5. **Output:** the table, the one or two numbers that matter most, the single stage to fix
   first with its drill, and a daily/weekly schedule if asked. One screen.

## 1. The activity calculator

Work backwards one stage at a time. **Round every count up** (a fraction of a meeting is a
meeting you still have to book).

| Step | Formula | Example (placeholders) |
|---|---|---|
| Deals needed | target ÷ average deal size | 300,000 ÷ 15,000 = 20 |
| Qualified opportunities | deals ÷ win rate | 20 ÷ 25% = 80 |
| First meetings held | opportunities ÷ meeting-to-opportunity rate | 80 ÷ 50% = 160 |
| Meetings booked | held ÷ show rate | 160 ÷ 75% = 214 |
| Split by channel | phone = booked × phone share (round up); email = the rest | 60%: 129 phone, 85 email |
| Live conversations (phone) | phone meetings ÷ set rate | 129 ÷ 20% = 645 |
| Dials | conversations ÷ connect rate | 645 ÷ 5% = 12,900 |
| Replies (email) | email meetings ÷ reply-to-meeting rate | 85 ÷ 30% = 284 |
| Emails sent incl. follow-ups | replies ÷ reply rate | 284 ÷ 3% = 9,467 |
| Per day | each total ÷ selling days (about 20 a month) | 60 days: 215 dials, 158 emails |

Then three checks:
- **Capacity.** Reps needed = daily dials ÷ dials one rep sustains (same for emails). Claims in
  the notes: Murray's mid-market SDR standard is 50 dials plus 25 emails or LinkedIn notes a
  day; Murray says 100+ emails a day including follow-ups is possible with segment-level
  templates; Hormozi's closers do a 50-dial outbound block. If one person cannot do it: more
  people, better rates or bigger deals.
- **Coverage.** Pipeline created = opportunities × deal size; it should be at least
  (1 ÷ win rate) × target (25% win rate needs about 4x). Erik Fisher's personal rule is 4x
  self-sourced pipeline; below it steady attainment is unlikely. If the maths creates less than
  the rule asks, recheck the win rate first: it is probably optimistic. Live coverage from a CRM
  export: `deal-review`.
- **Lag.** Activity closes after one sales cycle; with a 90-day cycle, today's dials pay next
  quarter.

Present the table, the daily number to protect, the rate that would change the plan most
(usually connect or set) and when activity becomes revenue. More claims and a worked founder
plan: `references/benchmarks-and-diagnostics.md`.

### Planning defaults when the user has no data

Pick the closest row and say whose numbers they are; they differ by an order of magnitude.

| Source | Dial to conversation | Conversation to meeting | Show | Other |
|---|---|---|---|---|
| Eric Finch (US tech) | about 5% | 20% (2 in 5) | – | 100 dials gives about 1 meeting; 50 dials can give 1 |
| Connor Murray (US SaaS SDR) | answer rate is the first lever | set rate is the second | – | 1-point gains in each can double meetings |
| Saad Khaja (UAE/India services) | 10–60%, plans with 40% | 10% planning, 30–40% good callers | about 50% | about 10 meetings per sale |
| Hormozi (inbound, phone sale) | 30 connects gives about 10 real conversations | 2–3 sets from those | 60% gate, 70–75% target | 5 sets per close as goal |

Win rate and meeting-to-opportunity: use the company's own closed-won history. The notes give
no general SaaS benchmark; Murray uses 20–30% opportunity-to-close as an example for a $100k
deal; Saad says 30–40% of sales calls should close within a month for a service priced right.

## 2. Diagnose the leak before blaming the rep

Track every stage for 30 days (Saad: the four ratios stay stable unless something drastic
changes). Fix the weakest stage, one variable at a time against a baseline (Finch: reps who
change everything every week learn nothing).

Common leaks and first fixes: too few dials or sends → block the calendar, audit 15-minute
blocks; few replies of any kind → deliverability (`email-deliverability`), then list, then
subject and opener (never open rates), follow up within 48 h; replies but few positive → test
list and offer, direct ask, cut "if you're interested"; replies but no meetings → the "why you"
paragraph names the wrong priorities; small opportunities → targeting, move up-market; right
people show and do not buy → fix the offer first, then trace the call on tape. Phone stages
(connect, first 30 seconds, set, show) have their own tables in the reference.

### Per-stage conversion: find the pair that leaks

Compute each adjacent pair over one cohort (deals entering stage A in a period, how many reached
B), never from where open deals sit today; compare with your own baseline.

| Stage pair below baseline | Usually points to | Look at |
|---|---|---|
| Contacted → positive reply | list, offer, deliverability | section 4; `cold-email`; `email-deliverability` |
| Dial → conversation | data quality, calling window | when people answer; number quality |
| Conversation → meeting | opener, value statement, the ask | first 30 s on tape |
| Positive reply → booked | response speed, CTA, qualification | reply in minutes; one clear time offer |
| Booked → held | booking lag, no confirmation, weak reason | book within days; confirm; agenda in invite |
| Held → qualified | list and account fit, discovery depth | ICP criteria; `discovery` exit criteria |
| Qualified → evaluation | no dated next step, long gaps | BAMFAM; meeting gaps |
| Evaluation → proposal | demo not tied to stated needs; decision maker absent | `demo`; who attended |
| Proposal → won | price surprise, procurement unforeseen, champion not mobilised | `closing`; `deal-review` champion test |
| Late stage → no decision | no compelling event, cost of inaction never set | win/loss (section 5) |

Leak alerts worth automating (Saad's published CRM spec): booking lag over 4 days, follow-ups
untouched 7+ days, signed orders unpaid 14+ days.

**Fix the system before the person** (Saad: ask "what changed in the system?"; Hormozi: low
connects are usually lists, numbers, timing). **Activity before quality** (Murray: territory
history, activity vs top performers, rates vs peers, then call review).

SDR and closer metric-to-drill tables and diagnosis questions: `references/benchmarks-and-diagnostics.md`.

## 3. Daily and weekly routines

Inputs are the floor, not the goal (Finch). Measure conversations, not only dials: Saad's
standard is about 240 minutes of real talk time a day; his 15-minute audit (credited to
Hormozi) shows how much of the day was selling.

| Role | Day | Week |
|---|---|---|
| SDR (Murray) | Hour 1 email block (new list + follow-ups due); then call yesterday's emails, ABAB across two lists of ~100 | New list every 7–10 days; recycle after 6–8 weeks; plan with your AE |
| AE (Fisher, Finch) | Daily prospecting block; calls; MEDDPICC gap check | Optional 1–2 weekend hours: follow-ups, Monday list (Fisher) |
| Closer (Hormozi) | Each hour "hunt" or "kill"; 50-dial block; CRM outcomes and worst call at day end | Five worst calls reviewed; one-to-one |
| Founder (Saad) | Mornings cold call for 4–5 meetings; afternoons sales calls; evenings content | Review the four ratios; change one thing |
| Manager (Hormozi) | Numbers; kickoff; 30-min pipeline inspection; live listening; role-play | One-to-ones; monthly all-hands |

Daily non-negotiables: one role-play, one call review, the outbound block (Hormozi; Saad similar).

**Two jobs, always both.** Every seller creates, advances or closes pipeline (Murray, Finch).
An AE who stops prospecting because they "close" fails (Fisher); prospecting only when empty
keeps you desperate (Saad). **Spend time unevenly:** a $20k deal gets $20k hours; small deals
run on a framework (Finch, Murray). In a new territory start closest to the money: renewals
due, open opportunities, installed base, then net-new (Murray).

## 4. Measuring and testing outbound

**Headline: positive reply rate** = positive replies ÷ prospects contacted, per prospect not
per email, scoring only each prospect's first reply, out-of-office and bounces excluded. Opens
are not a metric (Apple's Mail Privacy Protection hides opens), and total replies mix "yes,
Tuesday" with "remove me": 1% replies at 70% positive (0.7%) beats 5% at 10% (0.5%). Risk
metrics: unsubscribe and hostile-reply rates. Final judge: meetings held and qualified
opportunities per 1,000 prospects. One agency calls 1% positive good and 2% great; your own
three-week baseline wins.

**Experiments.** Baseline first (one campaign about three weeks), then one variable at a time
in priority order: list, offer, subject, opener, CTA, timing, length. Write hypothesis,
what is held constant and win / lose / inconclusive thresholds before launch; run both arms on
the same days; read on the set date (stopping early inflates false winners).

**Sample size per arm** (two-sided 95%, 80% power, two-proportion test; our calculation):

| Baseline | Detect | Per arm |
|---|---|---|
| 1% | 1.5% | ~7,750 |
| 1% | 2% | ~2,300 |
| 2% | 4% | ~1,150 |
| 3% | 6% | ~750 |
| 5% | 10% | ~440 |

So "500 per variant" cannot detect 1% vs 2%. At founder volume test bold changes (offer,
angle, persona), not word swaps, and read reply content. Zero replies in 150 sends happens
about 22% of the time at a true 1% rate (0.99^150). Formula, more rows, reply classes, test
template and day-21 review: `references/winloss-and-experiments.md`.

## 5. Learning from closed deals (win/loss)

- **Four outcomes:** won, lost to a rival, lost for no fit, and **no decision** (kept apart:
  doing nothing is often the biggest competitor and has a different fix).
- **Evidence rule:** one primary reason per deal with a quote or event, its source and a
  confidence tag. CRM reasons are rep-entered and skew to "price" and "timing"; re-read them
  through `objection-handling`'s diagnosis.
- **Counts with n:** "6 of 9 losses to Rival A", never "most". Under ~5 deals = signal to
  watch; under ~10 in a cut = anecdote. Win rate = won ÷ (won + lost + no fit + no decision),
  closed deals only, shown with and without no decision.
- **Link each loss to the stage exit** that should have caught it (`deal-review`); interview
  buyers 2–4 weeks on, by someone other than the rep; turn patterns into changes in
  `objection-handling`, `offer-and-icp`, `discovery`, `competitive-selling`.

**Computing the cuts by hand from a closed-deals export:** classify each row's outcome text
("won" → won; "no decision" / "status quo" → no decision; "no fit" / "disqualif" → no fit;
other "lost" → lost; anything else is open: count it, exclude it from every rate). Then report:
outcome split as x of n; win rate with and without no decision; win rate by each cut column
(segment, source, owner, competitor) with n, labelling cuts under 10 "anecdote"; where lost
and no-decision deals ended (last stage, x of n); median cycle days (closed − created) and
median amount for won vs lost vs no decision; reason counts per outcome as x of n. Method,
codes, interview guide and report format: `references/winloss-and-experiments.md`.

### Pipeline reviews and forecasts live in `deal-review`

Two planning facts stay here. **Variance:** 2–4 bad months at
a good company in a fair territory can be variance; compare with peers first (Finch).
**Seasonality:** late November to New Year and the US 4 July week are slowest; one- or
two-month-old deals pause in December (Finch); Q1 brings job changes and budgets (Sell Better).

## 6. Building and coaching a team

Detail (hiring, ramp gates, pay, scorecards, one-to-ones): `references/team-and-ai.md`. Rules
that decide most outcomes: **do not hire into nothing** (founder closed the first 3–5, ideally up
to 10, customers, shows the numbers on one screen and has a converting sequence and script;
Finch, Hormozi; "never two news"); **hire in batches** (training five costs about the same as one,
Hormozi) and **pay above the floor** (below-market buys a six-month stepping stone, Murray,
Finch); **start new reps on proven words** with a win inside 4–6 weeks (Murray); **coach one
behaviour and one KPI per week** by modelling and role-play (Hormozi, Leese, Elliott); **match
the meeting bar to the quota** (persona plus need, not full BANT, Murray) and pay setters on
outcomes that make them qualify (Hormozi: closes; long enterprise cycles: qualified shows).

## 7. AI in the rep's workflow

Give AI the repeated, hated admin (transcript to CRM, follow-up, research, call prep, deck text,
self-coaching): one assistant per task with your own best examples and format, one project per
account. Do it by hand first ("you can't scale a turd", Finch); check policy before uploading
customer material. Recipe and prompt: `references/team-and-ai.md`.

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Judging after 20 calls | Saad: no verdict before hundreds of conversations; Hormozi: "volume negates luck" |
| Booked meeting with no date counted as pipeline | No dated next step = not a stage |
| Optimising for meetings, not revenue | Sell Better (Buckley): a record 56-meeting month converted little; track meeting-to-opportunity and deal size per rep |

## Where the experts disagree (default for B2B SaaS in bold)

- Numbers or skill? Murray, Finch, Hormozi: volume; Miner: skill; Saad said both (2024, 2026).
  **Skill sets the ratios, volume multiplies them; fix the worst ratio, then add volume.**
- Channels: Murray, call plus email (a third looks try-hard); Sendoso's CEO, 2–5. **Call plus
  email; add one only when both are measured and stable.**
- Meeting bar: Saad BANT on the cold call (when his calendar is full); Murray persona plus need.
  **Persona plus need; tighten if AEs are full.**
- Pay setters on: Hormozi closes (except long enterprise cycles); Murray meetings, qualified
  opps, pipeline value. **Qualified opps plus pipeline value, closed-won kicker.**
- Scripts: Hormozi memorise; Saad learn the flow. **New reps script until automatic; experienced
  reps flow with fixed asks.**
- First hire: Hormozi setters if little inbound, closers if plenty; Finch founder sells first.
  **Founder closes first customers; first hire matches the constraint.**

## Quality checklist

- [ ] Every number is the user's own or labelled with whose claim it is.
- [ ] The calculator table shows each stage, rate used and per-day figure.
- [ ] Capacity and coverage (1 ÷ win rate, or Fisher's 4x) checked; an impossible plan called impossible.
- [ ] Sales-cycle lag mentioned when the period is shorter than the cycle.
- [ ] Diagnosis names one stage and one drill, not ten.
- [ ] Outbound judged on positive reply rate; tests state n per arm and whether it could detect the difference.
- [ ] Win/loss counts are "x of n", no decision is its own outcome, small cuts labelled anecdotes.
- [ ] Deal-level and forecast questions handed to `deal-review`.
- [ ] No tactic depends on deception or pressure.

## Related playbooks

- `deal-review`: one deal or a pipeline export, stage reality, forecast categories, slip scenarios.
- `cold-email`: when diagnosis or a test points at list, offer or copy.
- `email-deliverability`: when replies of every kind drop, before blaming copy.
- `offer-and-icp`: when losses cluster in a segment or against one alternative.
- `objection-handling`: when one objection appears in about half of losses or more.

## Learned from

Alex Hormozi ($100M Sales Team and Scale or Fail); Connor Murray and Eric Finch (Tech Sales
With Higher Levels), with guests Kris Rudeegraap and several over-quota SDRs and AEs; Saad
Khaja (saadsells); Erik Fisher, Scott Leese, Dan Martell, Andy Elliott (expert interviews);
Jeremy Miner (NEPQ); Sell Better (Daily Sales Show) reps. The experiment template, reply
classes, per-stage diagnosis and win/loss method are general B2B practice in our own words;
the sample-size table is our own calculation (sources in
`references/winloss-and-experiments.md`).
