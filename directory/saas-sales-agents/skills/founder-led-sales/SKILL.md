---
name: founder-led-sales
description: 'Use whenever a founder sells their own B2B or SaaS product: first customers, validating demand, finding buyers from public complaints and requests, early pricing and pilots, PLG vs sales-led, outreach triggered by product usage or signups, selling an AI product, or when to hire the first salesperson. Produces a 30-day selling plan. Use it for any ''I''m a founder and...'' sales question. For the ICP itself, see offer-and-icp.'
---

# Founder-led sales

Founders are usually the best salesperson for year one; common mistakes skip that stage (hiring a rep to "figure out sales", automating before a message works, free betas that never convert, chasing famous logos). This skill builds a documented process: narrow segment, one or two channels, diagnose-first calls, commercial early deals, serious pricing, and numbers that show when a hire pays off. Output: a dated 30-day plan to start on Monday.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

**Inputs** (ask only for what is missing): stage (idea / building / 0 paying / 1-10 / 10-50 / 50+ / considering a hire); product and price (self-serve under ~$100/month, mid-market, enterprise; usage-driven cost for AI); assumed buyer vs who actually paid or used it; founder background and comfortable channels; current numbers (conversations, demos, trials, conversions, deal size, cycle, churn); network (investors, colleagues, communities, list); hours per week for selling, and runway.

**Steps:** (1) place on the stage map, name one 30-day goal; (2) narrow segment and claim (unclear ICP: `offer-and-icp` first); (3) pick one or two channels; (4) set call discipline; (5) pricing, trial and motion (AI: section 7); (6) hiring readiness if relevant; (7) write the 30-day plan with daily numbers and weekly metrics.

References: `references/first-customers-playbook.md` (under 10 customers: validation, demand signals, outreach, betas, content) · `references/first-sales-hire.md` (pay, kit, interviews, 90 days).

## 1. Stage map

| Stage | 30-day goal | Doesn't matter yet |
|---|---|---|
| Idea / building | 20-30 validation conversations; evidence of a felt problem | Logo, polish, automation |
| Launched, 0 paying | First paid customer or signed letter with a paid start date | Scaling, hiring, ads |
| 1-10 | Repeatable segment and message: same problem, buyer, objections | Enterprise logos, many channels |
| 10-50 | Written process (stages, questions, proof, pricing), stable ratios | A sales leader |
| Considering a hire | Numbers showing what a rep earns by matching the founder | "I'm tired of selling" |

- **The founder sells first.** Finch: close 3-5, ideally up to 10, over 6-12 months, or you won't know whom to hire or how to judge them. Saad: do the activity yourself to find the leaks. Hormozi: founder-led sales convert best.
- **Conviction does not transfer** (Saad): write down questions, order, proof, objections and answers as you go; a future rep inherits that document.
- **Validation is a card or signed contract** (Daneshgar); usage and payment, not compliments (Finch).

## 2. Segment and claim

- **Narrow segment where the problem already hurts** (Finch): not "e-commerce owners" but "marketplaces with high message volume and thin margins".
- **Purpose-built, already-solved problem with founder credibility:** "I'm the founder of [company]; we built [product] specifically for [segment] to [named job]." Finch's example: 1,000 automated broad emails gave 2 replies, no meetings; 14 hand-written messages to a narrowed segment gave 3 meetings the next morning (15 in week one).
- **Their problem, not the product** (Finch, Leese): "what [incumbent] does plus AI" meets "years before we'd see your gains".
- **Small and mid-size before famous logos** (Finch): a big bank can take 18-24 months, may not close, and makes you dependent; fifty customers at $50K give revenue, feedback, case studies, and big companies start coming in year two or three.

## 3. Channels: one or two, worked daily

- **Closest to the founder's skill, done far more** (Hormozi); one or two you will actually do (Finch); every channel works for someone (Saad).
- **People already describing the problem** (general practice, pre-fit): search forums, reviews, Q&A, issue trackers, job posts for complaints, workarounds, requests, switching talk and timing events; score, keep an evidence ledger, reach out by hand. Method: playbook section 2.
- **Network first** (Martell): contact by contact, "who do you know" beats "do you want it". Referrals are his best first-customer channel. Leese targets 100 quality new connections a week.
- **Hand-write before automating** (Finch): ~200 hand-written emails over two focused weeks beat three months of mass dials; automation first is "a turbo on a Honda Civic".
- **Dream list of 20-50** (Rudeegraap): enrich contacts, test email, calls, events, direct mail.
- **Cold calling is the cheapest door** (Saad); AI-saturated inboxes make the phone worth more (Murray). Founders who call set the standard for reps.
- **Content** shortens cycles (Saad, Finch); ~six months before pickup (Finch). Playbook section 5.
- **Where buyers gather** (Martell, Hormozi): a teaching slot, a partner's session to your ICP, a dinner for target buyers.

## 4. Call discipline

| Habit | Buyer reads | Fix |
|---|---|---|
| Talks 22 minutes, asks 2-3 questions (Finch) | They don't get me | 30 minutes of questions, two-minute pitch at the end; diagnose first (Martell, Saad) |
| Shows every feature ("feature preacher", Leese) | Confusion | Two things mapped to what they said |
| Yes to every request (Finch) | Not serious | Define the stages and lead the buyer through them |
| Fast talk, will outwork everyone ("whiz kid trap", Finch) | Cheap, needy | Slow down, run a process, hold terms |
| Price behind "it depends" | Evasive | One sizing fact, conservative range, "in line?" (Finch) |
| Discount on first ask | Should ask for more | Trade for term, case study, faster signature (Finch) |
| Chasing a buyer far below price | Desperation | "You said this is a [large] problem and it's [price]; cut our losses?" (Finch: many came back at full price) |

Book the next step before the call ends, with date, time, purpose (Hormozi's BAMFAM; Saad: "there is no random follow-up"). Full structure: `discovery`, `closing`.

## 5. Early pricing

- **Show pricing; treat early users as customers** (Finch): free "feedback" betas attract advice-givers who leave when asked to pay; after 3-6 months free, converting is near impossible unless the paid date was set on the first call.
- **No-brainer ratio** (Daneshgar): buyers want to save 5-10x (work costing $5,000/month done for $500-1,000). The margin must fund onboarding: $99/month cannot pay trainers, and AI products need hands-on onboarding in the first 30-60 days.
- **Know unit margin** (Finch): his team's AI usage cost ~11 cents a minute; an unlimited $49 plan put the top 10% ~$67 each in the red; they moved to tiers ($50 ≈ 6 hours, $99 ≈ 10-12). A "$15K MRR" contract can lose $7K a month.
- **At most three packages** (Leese), two or three understandable usage units (Finch).
- **Too cheap?** Saad: over half of calls buying means low; raise 25%, measure ten calls, aim for 30-40% within a month; a yes with no flinch is too cheap. Hormozi: 80%+ close suggests 2-3x room, ~40% near ideal. Both from high-touch services: for SaaS, apply to qualified opportunities that reached price. Founders underprice because they wouldn't pay (Saad).
- **Human costs more** (Hormozi): price assisted onboarding above self-serve; if all choose the human, base is too low.
- **First deal under the approval threshold** (Finch: ~$100K a common cliff, ~$250K may reach the CEO); **de-scope, don't discount:** "Year one, these three modules."
- **Discounts** only as trades; a week of resistance makes the buyer feel they won (Finch). Walk proposals live, never email-only (Hormozi, Saad).

## 6. Trials, PLG or sales-led

Finch: selling to an individual and to a business are two different sales.

| Situation | Motion |
|---|---|
| Individual, under ~$1,500-2,000/year or $49-149/month (Finch) | Self-serve trial, no call; one problem, how to start, individual benefit |
| Self-serve AI under ~$100/month | Finch: no card, easy start, block after 7/14/21 days of use, sharing built in; his later product took the card as the intent signal. Test both |
| Business budget | Sales-assisted; problem in money; lead magnets go to book-a-call with trial as fallback (buyers won't wait for a rep) |
| One B2B contact asks for a trial | Scoped only: what's tested, success criteria, end date, manager joins one meeting (Finch: unscoped odds near zero). Large first deal ($500K+): no free trial early; map the buying process |
| 4-5 sign-ups at one company | A lead, not a deal: call to reach the budget holder (Finch) |
| Junior sign-up at an ICP company | Contact their manager (Michael, Sell Better) |

Scoped-trial line (Finch): "Someone tries it for a week and it fades, or we build something their director would never sign off. Happy to set up a trial once we've agreed what we're testing and your manager has joined one call." Small deals: a signed pilot order or card-down (Saad's deposit, SaaS form).

**Product-led outbound** (general practice). Triggers, strongest first: plan limit hit; unusually large job; teammates invited (e.g. 3+ active at one company: write to the budget holder with the user's knowledge); ICP sign-up with work email; repeat pricing-page visits; a system of record connected. Rules: plain note from a named person within hours; about their job, never logged events ("Teams importing that much usually hit [problem] next; want a 15-minute setup check?", not "I saw you imported 4,812 rows at 2:14pm"); help first, upgrade second; one ask; stop on upgrade, no, or two weeks' silence; groundswell proof at team level only; privacy notice and terms must cover this use (not legal advice); measure trigger-to-upgrade within 14 days and drop dead triggers.

**Users and buyers differ** (Finch): make the user succeed, then build what the manager buys (reporting, visibility, playbook, faster ramp).

## 7. Selling AI products

Why buyers hesitate (Finch): "we'll build it" or "wait 12 months" (for a VP, the wrong tool is worse than adopting late); doubt a small vendor keeps pace two years; incumbents claim AI too; many products solve problems nobody had.
- **Narrow, purpose-built, with an opinion;** a bottom-line result visible in one to two months (Finch).
- **Functional AI** (Daneshgar): automate the routine half of a job, ideally where the other side is motivated to respond; pitch the same team doing twice the work, not fewer people.
- **Scope pilots** to one use case, a measure and an end date, or face "AI purgatory" for 3-6 months (Finch).
- **Avoid Fortune 500 early unless inbound** (Finch): internal builds first, audit boards, legal, procurement; 6-12 months to review, 18-24 to land, you as unpaid consultant.
- **Security budget:** Finch estimates ~$70-100K all-in for SOC 2 and controls; start with small businesses until then.
- **Moat question:** "Why beat [model vendor] when we spend with them and will try building it?" Finch: encoded domain expertise plus workflow, organisation and visibility the vendor won't build (he estimates 80% of power users won't build their own).

## 8. First salesperson

Hire only when the founder can show leads/month by source, show rate, cost per lead, founder close rate, deal size, cycle, commission plan, and rep earnings when matching the founder minus ~25% (Finch's planning figure), with 1-2 months lost to onboarding. Prerequisites: a working frame and script (Hormozi; "never two news": no new person on a new process); a sequence that demonstrably books meetings (Finch, Murray); someone to manage them; market pay (Finch: remote SDR floor ~$75K US; Murray and Finch: $85-110K) and a 3-month ramp, up to 6 for the first; founder stays in major deals and doesn't grab the rep's marquee inbound. Which seat (Hormozi): little inbound → setters/SDRs while the founder closes; lots of inbound → a closer; a senior leader first is fastest and riskiest. Detail: `references/first-sales-hire.md`.

## 9. Habits that compound
Talk to customers constantly, churned and unhappy first; sit with the team (Cuban via Van Edwards). Deal-blocker ledger with pipeline value (Leese). Referral at the first "aha": "Is there one or two other people just like you we could help?" (Martell). Trade the last discount for a video testimonial and case study (Finch). Expansion from month two: one introduction to another department per person (Finch). Track ratios for 30 days and work back from revenue (Saad, Murray). Judge after volume (Saad: understanding starts around the 500th conversation). From 10 to 100: look-alikes of each customer (Aitken, Michael).

## Where the experts disagree

| Question | Positions | Default |
|---|---|---|
| Card at trial start? | Finch: no card under $100/month; his later product took it | Test; B2B with sales: card-down or scoped paid pilot |
| Outbound or network? | Leese: outbound dying; Murray, Fisher: targeted outbound works; Saad: cold call first | Network for the first 10, then narrow outbound on one channel |
| Content or outbound first? | Finch's team: all early customers from content; Saad: call first, content parallel, ads last | Outbound for the first 10; start content in parallel |
| Guarantee for first customers? | Saad: yes without proof; Hormozi: strengthens the close | Yes, conditional and time-limited, or paid pilot with criteria |
| Niche then broad? | Finch, Hormozi: narrow; Daneshgar: roadmap followed paying customers | Narrow targeting, customer-led roadmap |
| B2C first? | Finch's team: yes, as a wedge; most advice: no | Only if it truly serves individuals |
| Hire in batches? | Hormozi: several, to tell process from person; Finch: one, long ramp | One, after the founder proves the process; judge against founder numbers |

## Quality checklist
- [ ] Stage named; 30-day goal is one measurable outcome; segment narrow enough to name 50 accounts.
- [ ] Two channels max, each with a daily number. Every early deal or beta has a paid date or condition; trials scoped with criteria, end date, decision-maker.
- [ ] Pricing visible, three packages or fewer, heavy-user margin checked if usage-driven.
- [ ] Hiring advice backed by founder numbers or deferred.
- [ ] Every expert number names who claimed it; no anecdote as benchmark; no deception, pretexts or false urgency.
- [ ] Demand-signal prospects have an evidence ledger; nothing sent automatically. Product-led notes talk about the job, never logged events.
- [ ] Weekly ratio review and a process document that grows each week.

## Output format: founder 30-day sales plan
```
FOUNDER 30-DAY SALES PLAN — [Company] — [start] to [end]
Stage: [ ]   30-day goal: [one measurable outcome, e.g. 3 paid pilots]
Segment: [industry > sub-sector, size, buyer title]
Claim: "We built [product] specifically for [segment] to [named job]."
Proof available / to collect: [ ]
Price and terms: [packages / pilot terms / paid date for betas]
Channels (max 2): 1. [ ] daily [n]  2. [ ] daily [n]
Time block: [hours per week, calendar slots]

Week 1 Build: dream list [20-50], enriched; [n] "who do you know" messages;
  claim, 3 outreach variants, discovery questions, pricing page; [n] conversations booked
Week 2 Conversations: [n] held; notes, next step booked, objection logged after each;
  Friday ratio review, change one variable
Week 3 Convert: proposals walked live; scoped trials (criteria, end date, decision-maker);
  one introduction asked from every engaged contact
Week 4 Close and document: decision calls for all open deals; paid target [n];
  sales process v1; decide: double down / change segment / change claim

Scorecard | Week | Outreach | Conversations | Meetings | Trials | Paid | Top objection | Change |
Stop or pivot: if after [n] conversations fewer than [n] confirm the problem, revisit segment or claim.
Hiring check: leads/month, founder close rate, deal size, cycle, rep earnings matching founder minus 25%
```

## Related playbooks
`offer-and-icp` (segment, claim, offer) · `prospect-research` (dream-list accounts) · `cold-email` (founder outreach) · `cold-calling` · `discovery` (call structure) · `pipeline-and-metrics` (weekly ratios).

## Learned from
- General industry practice: public-demand-signal method and product-led outbound
- Eric Finch, Chris (co-founder) and Connor Murray (Tech Sales With Higher Levels); guests Kris Rudeegraap and David Daneshgar
- Alex Hormozi (Acquisition.com; "$100M Sales Team", Scale or Fail)
- Saad Khaja (saadsells; Think School podcasts, Masterclass, Build100 Workshop)
- Dan Martell, Scott Leese, Erik Fisher, Vanessa Van Edwards on Mark Cuban, Derek Thompson
- Sell Better panel: Michael (Clay solutions partner), Will Aitken
