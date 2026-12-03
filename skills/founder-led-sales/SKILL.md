---
name: founder-led-sales
description: 'Use whenever a founder sells their own B2B or SaaS product: first customers, validating demand, finding buyers from public complaints and requests, early pricing and pilots, PLG vs sales-led, outreach triggered by product usage or signups, selling an AI product, or when to hire the first salesperson. Produces a 30-day selling plan. Use it for any ''I''m a founder and...'' sales question. For the ICP itself, see offer-and-icp.'
---

# Founder-led sales

Founders are usually the best salesperson the company will have for its first year, and the most common early mistakes are trying to skip that stage: hiring a rep to "figure out sales", automating outreach before a message works, giving away free betas that never convert, and chasing famous logos that take two years to close. This skill turns the founder's conviction into a repeatable, documented process: a narrow first segment, one or two channels the founder will actually work, conversations that diagnose before pitching, early deals framed as commercial from day one, pricing that signals seriousness, and clear numbers that show when a hire would pay off. The output is a dated 30-day plan the founder can start on Monday.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

**Inputs to collect** (ask only for what is missing):

1. Stage: idea / building / launched with 0 paying customers / 1–10 / 10–50 / 50+ / considering first sales hire.
2. Product and price point: self-serve under about $100 a month, mid-market contract, or enterprise; whether usage drives cost (AI products).
3. Who the founder thinks the buyer is, and who has actually paid or used it so far.
4. The founder's background (technical, sales, domain) and which channels they are comfortable with.
5. Current numbers if any: conversations, demos, trials, paid conversions, deal size, cycle length, churn.
6. Network: investors, former colleagues, communities, existing audience or email list.
7. Time per week the founder can give to selling, and runway.

**Steps:**

1. **Place the founder on the stage map** (section 1) and name the single goal for the next 30 days.
2. **Narrow the first segment and the claim** (section 2). If the ICP is unclear, use the `offer-and-icp` skill first.
3. **Pick one or two channels** the founder will work daily (section 3).
4. **Set the founder's call discipline** (section 4).
5. **Set early pricing, trial and motion** (sections 5–6; AI-specific points in section 7).
6. **Check hiring readiness** if relevant (section 8).
7. **Write the 30-day plan** using the output format, with daily activity numbers and the metrics to review weekly.

Deeper material:
- `references/first-customers-playbook.md`: validation calls, finding first customers from public demand signals, network asks, founder outreach templates, beta framing, free-work rules, content-led first customers. Read when the founder has fewer than 10 paying customers.
- `references/pricing-trials-and-ai.md`: early pricing, trial and PLG decisions, product-led outbound triggered by usage, B2C versus B2B, selling AI. Read when pricing, trials, free users or an AI product are in play.
- `references/first-sales-hire.md`: readiness test, pay, kit, interview process, first 90 days. Read when the founder asks about hiring.

## The method

### 1. Stage map

| Stage | Single goal for the next 30 days | What does not matter yet |
|---|---|---|
| Idea / building | 20–30 validation conversations with the assumed ICP; evidence of a real, felt problem | Logo, website polish, automation |
| Launched, 0 paying | First paid customer or signed letter with a paid start date | Scaling, hiring, ads |
| 1–10 customers | A repeatable segment and message: the same problem, same buyer, same objection pattern | Enterprise logos, many channels |
| 10–50 | A written process (stages, questions, proof, pricing) and stable ratios | A sales leader |
| Considering a hire | Numbers on a screen that show what a rep would earn by matching the founder | "I'm tired of selling" as a reason |

Rules that apply at every stage:
- **The founder sells first.** Finch: close 3–5 customers yourself, ideally up to 10, over 6–12 months, or you will not know whom to hire or how to judge them. Saad: do the sales activity yourself before hiring; you will find where the funnel leaks. Hormozi: founder-led sales convert best because the founder does every basic step every time.
- **Founder conviction does not transfer by itself** (Saad). Write down what you do as you do it: the questions, the order, the proof, the objections and answers. That document is what a future rep inherits.
- **Validation is a card or a signed contract** (Daneshgar). "That would be nice to have" from friends or prospects is worth nothing. Usage and payment, not compliments (Finch).

### 2. Narrow the first segment and the claim

- **Pick a narrow segment where the problem already hurts** (Finch). "E-commerce owners" is too broad; "marketplace businesses with high message volume and thin margins" is a segment that feels fraud and moderation pain.
- **State a purpose-built, already-solved problem**, with founder credibility: "I'm the founder of [company]; we built [product] specifically for [segment] to [named job]." Finch's worked example: a founder's 1,000 automated, broad emails produced 2 replies and no meetings; 14 hand-written messages to a narrowed segment the next morning produced 3 meetings (15 in the first week, per Finch).
- **Talk about their problem, not what the product does** (Finch, Leese). "We do what [incumbent] does plus AI" meets "we spend millions with them; it would be years before we saw your gains."
- **Sell to small and mid-size companies before famous logos** (Finch). A large bank deal can take 18–24 months, may not close, and makes you dependent on one customer you may not be able to support. Finch's comparison: fifty customers at $50K each give revenue, product feedback, some churn, case studies and quotes, and bigger companies start coming to you in year two or three.
- **Sell close to home first** (Saad): your own market, your own network, before a crowded foreign one.

### 3. Channels: one or two, worked daily

- **Pick the channel closest to the founder's existing skill and do far more of it** (Hormozi), rather than three at once. Finch: one or two channels you will actually get up and do. Saad: every channel works for someone; pick one and act.
- **Find people already describing the problem** (general practice, best before product-market fit). Write a one-paragraph product brief, then search forums, review sites, Q&A sites, issue trackers and job posts for five kinds of public demand: complaints, workarounds, requests, switching talk and timing events. Score each person on demand fit (stated pain, recency, role, company fit, reachability), keep an evidence ledger of exact quotes with links and dates, and reach out by hand, referencing the public post plainly. Only public posts under the person's own name; follow community rules; never pose as a user. The output is an evidence report (top pains, who has them, their words) plus the first 20 people to talk to. Method: `references/first-customers-playbook.md` section 1b.
- **Start with the network** (Martell): go through contacts one by one; ask "who do you know" rather than "do you want it", which gets either "me" or a name. Referrals and introductions are the best first-customer channel in his experience.
- **Hand-write before you automate.** Finch: two focused weeks of about 200 hand-written emails beat three months of mass dials for a founder who has never cold called; he has not met a founder who went to automation first and fixed the problem ("a turbo on a Honda Civic").
- **Short list of 20–50 dream customers** (Rudeegraap): enrich contacts with a standard data tool, test messaging across email, calls, events and direct mail.
- **Cold calling is the cheapest way through any door** (Saad), and AI-saturated inboxes make the phone more valuable (Murray). Founders and managers who call themselves set the standard for later reps (Saad).
- **Content builds trust that shortens cycles** (Saad, Finch): organic content plus a lead magnet that captures email, nurture by testimonials, then ads on top of what already converts. Expect months before it pays (Finch says about six months on video before pickup).
- **Grow the network on purpose** (Leese's "go to network"): he sets a target of 100 quality new connections a week.
- **Go where buyers already gather** (Martell, Hormozi): a teaching slot at an event, a session hosted by a partner whose own audience is your ICP, a dinner for a handful of target buyers.

Channel details and templates: `references/first-customers-playbook.md`.

### 4. The founder's call discipline

Founders lose deals in recognisable ways. Fixes:

| Founder habit | What it signals to the buyer | Fix |
|---|---|---|
| Talks for 22 minutes, asks two or three questions (Finch) | They do not understand me | 30 minutes of questions, a two-minute pitch at the end (Finch); diagnose before prescribing (Martell, Saad's doctor frame) |
| Shows every feature ("feature preacher", Leese) | Confusion; a confused mind does not act | Show the two things mapped to what they said |
| Says yes to every request ("trial? sure") (Finch) | You can get anything; they are not serious | Define the stages of your sales cycle and lead the buyer through them |
| Fast talk, lists everything, signals they will outwork everyone ("whiz kid trap", Finch) | A cheap consultant who needs the deal more than I do | Slow down, run a process, hold terms, look like a safe choice |
| Hides price behind "it depends" | Evasive | Get one sizing fact, give a conservative range, ask if it is in line (Finch) |
| Gives the discount on the first ask | I should have asked for more | Trade, do not give: a concession only for something (term, case study, faster signature) (Finch) |
| Keeps chasing a buyer far below price | Desperation | Qualify out: "You told me this is a [large] problem and this is [price]; should we cut our losses?" (Finch reports many came back later at full price) |
| Treats structure as sleazy | — | Hormozi: people only feel sold to when the selling is bad; structure raises value per minute. Write the pitch for cold buyers; it then works for warm ones too. |

Always book the next step before the call ends, with date, time and purpose (Hormozi's BAMFAM; Saad: "there is no random follow-up"). For the full call structure, use the `discovery` and `closing` skills.

### 5. Early pricing

- **Show pricing and treat early users as customers.** Finch: free betas framed as "feedback" or "early users" attract advice-givers who leave when asked to pay; after 3–6 months of free help, converting is close to impossible unless the paid date was set on the first call.
- **No-brainer ratio** (Daneshgar): buyers want to save 5–10x what they pay. Pick problems where that margin is big enough to fund onboarding; a $99-a-month product cannot pay for trainers, and AI products still need them in the first 30–60 days.
- **Know your unit margin before signing big teams** (Finch). With usage-priced AI, unlimited plans can lose money on the heaviest users; his team's unlimited $49 plan lost money on the top 10%, and he warns a contract that looks like $15K MRR can lose $7K a month. Tier by usage in shapes buyers already know.
- **Three packages at most** (Leese), two or three understandable usage units at most (Finch).
- **Raise price until close rate drops into a healthy band** (Saad: 30–40% within a month; more than half buying means too cheap; Hormozi's table in the `offer-and-icp` skill). Too cheap tells larger buyers you are not ready for them (Saad).
- **Price under the buyer's approval threshold** for the first deal and grow from there (Finch).
- **De-scope to land** (Finch): recommend fewer modules now with a written path to the rest.

Detail: `references/pricing-trials-and-ai.md`.

### 6. Trials, PLG and sales-led: decide which sale you are making

| Situation | Motion | Rule |
|---|---|---|
| Individual buyer, roughly under $1,500–2,000 a year or $49–149 a month (Finch's thresholds) | Self-serve trial, no sales call | Remove friction; landing page states one problem and how to start; feature and individual-benefit messaging |
| Self-serve under about $100 a month | Finch: no card at sign-up, easy start, block after 7/14/21 days of use, build sharing into the product | His own later product did take a card at trial start and used card-down as the real intent signal. Test both. |
| Business buyer, team or company budget | Sales-assisted | Re-anchor on the buyer's problem in money; lead magnets go to book-a-call, with a trial kept as fallback because buyers will not wait for a salesperson (Finch) |
| B2B trial request from one contact | Scoped trial only | Agree what is being tested, success criteria, an end date, and the manager joins one meeting to see the plan (Finch). Unscoped single-thread trials almost never convert in his experience. |
| Several individual sign-ups at one company | Treat as a lead, not a deal | Four or five sign-ups is the cue to call the company and reach someone with budget; individual users rarely carry a product through their organisation (Finch) |
| Junior user signs up from an ICP company | Contact their manager | Michael (Sell Better) |

**Product-led outbound: let usage choose who to contact** (general practice). Free and trial users signal need: a plan limit hit, an unusually large job, teammates invited, a sign-up from an ICP company, repeat upgrade-page visits. Send a plain note from a named person within hours, about the job they are doing, never about the events you logged; help first, upgrade second; stop on upgrade, a no, or two weeks of silence. When several people at one account use it, approach the budget holder with team-level usage as proof. Judge each trigger by upgrades within 14 days. Triggers, rules and a template: `references/pricing-trials-and-ai.md` section 2.

**Users and buyers are different people** (Finch). Make the user succeed first, then build what the manager buys: reporting, visibility, the company's own playbook, faster ramp. The team and analytics features carry most of the enterprise value.

### 7. Selling AI products

Know why buyers hesitate before pitching (Finch):
- The real competitor is "we'll build it" or "we'll wait 12 months". For a VP, picking the wrong tool is worse than adopting late.
- Doubt that a small vendor will keep pace for two years.
- Incumbents say they have AI too and are the safe choice.
- Many AI products solve problems nobody consciously had.

What works, per the notes:
- **Narrow and purpose-built**, with a visible bottom-line result inside one to two months (Finch).
- **"Functional AI"** (Daneshgar): automate the routine bottom half of a job people should not be doing, preferably where the other party is motivated to respond. Pitch that the same team does twice the work, not headcount replacement.
- **Scope pilots to one use case with a measurable result and an end date** to avoid "AI purgatory", where interest drifts for 3–6 months (Finch).
- **Avoid Fortune 500 as an early AI vendor unless they come to you** (Finch): his account of a large bank's AI head describes hundreds of internal ideas, one or two tried a year, internal engineers first. Expect audit boards, legal and procurement; 6–12 months before review and 18–24 to land, often acting as an unpaid consultant meanwhile.
- **Budget for enterprise security** before chasing mid-market and enterprise: Finch estimates about $70–100K all-in for SOC 2 and controls; one employer rejected a beta product after a 14-page questionnaire.
- **Prepare for the moat question**: "why will you beat [model vendor] in five years when we already spend with them and will try to build it first?" Finch's answer: encoded domain expertise plus workflow, organisation and visibility the model vendor will not build.

### 8. When to hire the first salesperson

Hire only when the founder can put numbers on a screen (Finch): leads per month by source, show rate, cost per lead, founder close rate, deal size, cycle length, the commission plan, and what a rep would earn by merely matching the founder, discounted because they are not the founder. Planning figures from Finch: a non-founder closes about 25% fewer deals at first, and expect one to two months lost to onboarding and tools.

Prerequisites from the notes:
- **A frame and a script that already work** (Hormozi): pre-call material the prospect consumes, and the words that convert. "Never two news": do not put a new person on an unproven process.
- **At least one sequence and call script that demonstrably books meetings** before hiring an SDR (Finch, Murray).
- **Someone to manage them.** Hiring one rep and stepping away means expecting a rep, a manager and a head of sales in one person (Finch).
- **Market-rate pay and a realistic ramp** (Finch, Murray): Finch puts the floor for a remote SDR at about $75K (US) and Murray and Finch suggest $85–110K for a good startup SDR; Finch advises a ramp of 3 months, up to 6 for the first rep.
- **The founder stays in every major deal**, and does not grab the marquee inbound lead from a rep who was hired to own it (Finch).

Which seat first (Hormozi): with little inbound, hire people to create demand (setters/SDRs) while the founder closes; with plenty of inbound and the founder as closer, hire a closer. Hiring a senior sales leader first to bring a team is fastest and riskiest.

Full readiness sheet, job pitch, interview loop and first 90 days: `references/first-sales-hire.md`.

### 9. Founder habits that compound

- **Talk to customers constantly, the unhappy and churned ones first** (Cuban via Van Edwards). After enough conversations you can predict each objection.
- **Sit with the team** once there is one (Cuban): hear every call and objection first-hand.
- **Keep a deal-blocker ledger** (Leese): every objection and missing feature with pipeline value attached.
- **Ask for referrals at the first "aha"** (Martell): "Is there one or two other people just like you we could help?" then ask for the introduction.
- **Trade discounts for proof** (Finch): the last discount points in exchange for a video testimonial and a written case study.
- **Start expansion in month two** (Finch): ask each person on the landed team for one introduction to another department; broadcast the first team's results.
- **Know your ratios** (Saad, Murray): track dials or messages, conversations, meetings, shows, closes for 30 days; work back from the revenue target.
- **Judge after volume, not after two calls** (Saad: about the 500th conversation is where understanding starts).

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Raising money and hiring a rep to "figure out sales" (Finch's first founder mistake) | Close the first 3–10 yourself and document how. |
| Every channel at once | One or two, worked daily. |
| Automating before a message works | 200 hand-written emails or 5–10 self-booked meetings first (Finch). |
| Free beta with no paid date | Frame as commercial; set the paid date or condition on the first call. |
| Free work with no written path to paid | Saad's four questions: is this a service you want, what result makes it paid, will you then sign for [X], will you put that in writing. |
| Chasing marquee logos for investors | Small and mid-size customers first; enterprise later or inbound. |
| Unscoped trial for one enthusiastic contact | Scoped trial with criteria, end date and manager present. |
| Underpricing because "I wouldn't pay that" (Saad) | Price to the buyer's value and test with close rate. |
| Unlimited usage plan on an AI product | Usage tiers; know margin per heavy user. |
| Hiring an SDR into no tools, no proven sequence, below-market pay | Proven sequence, minimum kit, market pay, a manager. |
| Overselling a sales job ("lots of inbound") | Describe a real recent deal end to end and how much is inbound. |
| Treating individual sign-ups at a big company as a deal | Use them as guides to reach someone with budget. |

## Where the experts disagree

| Question | Positions | Default for B2B/SaaS founders and why |
|---|---|---|
| Card at trial start? | Finch, for self-serve AI under $100 a month: no card, block after days of use. His own later product took the card and used it as the intent signal. | Test both; for B2B with a sales motion, card-down or a scoped paid pilot, because commitment predicts conversion. |
| Outbound or network? | Leese: outbound is dying, go to network. Murray, Fisher: targeted cold email and calls work. Saad: cold call first, it is the cheapest door. | Network first (fastest for first 10), then narrow outbound on one channel. Both are cheap; neither needs budget. |
| Organic content or outbound first? | Finch's team got all early customers from organic content, no cold outreach. Saad: cold call first, build content in parallel, ads last. | Outbound for the first 10 because it is fast and teaches the message; start content in parallel because it compounds slowly. |
| Guarantee for first customers? | Saad: yes when you have no proof, remove later. Hormozi: guarantees strengthen the close. | Yes, conditional and time-limited, or a paid pilot with success criteria. |
| Win one niche then go broad? | Finch, Hormozi: narrow first. Daneshgar: product direction followed paying customers asking for the next step, not a narrow plan. | Narrow targeting, customer-led roadmap. |
| B2C first, then B2B? | Finch's team: consumers harden the product and individual sign-ups become the wedge into companies; first B2B customer took six months and came from the network. Most B2B advice: go straight to the business buyer. | Only if the product genuinely serves individuals; otherwise go straight to small businesses. |
| Hire in batches or one at a time? | Hormozi: hire several at once so you can tell whether the process or the person failed. Finch's hiring advice is written for a single first rep, with a long ramp and some protection if early months go badly. | Most startups cannot fund a batch. Hire one only after the process is proven by the founder, and judge them against the founder's documented numbers. |

## Quality checklist (run before handing over)

- [ ] The founder's stage is named and the 30-day goal is one measurable outcome.
- [ ] The segment is narrow enough to name 50 target accounts.
- [ ] No more than two channels, each with a daily number.
- [ ] Every early deal or beta in the plan has a paid date or condition.
- [ ] Pricing is visible, has three or fewer packages, and margin per heavy user is checked if usage-driven.
- [ ] Trials are scoped with criteria, end date and a decision-maker.
- [ ] A hiring recommendation, if given, is backed by the founder's numbers or explicitly deferred until they exist.
- [ ] Every expert number names who claimed it; nothing anecdotal is presented as a benchmark.
- [ ] No tactic relies on deception, pretexts or false urgency.
- [ ] Demand-signal prospects come with an evidence ledger (exact quote, link, date); nothing is sent automatically.
- [ ] Product-led outreach talks about the user's job, never the logged events, and names the trigger it measures.
- [ ] The plan includes a weekly review of ratios and one written process document that grows each week.

## Output format: founder 30-day sales plan

```
FOUNDER 30-DAY SALES PLAN — [Company] — [start date] to [end date]

Stage: [ ]           30-day goal: [one measurable outcome, e.g. 3 paid pilots signed]
Segment: [industry > sub-sector, size, exact buyer title]
Claim: "We built [product] specifically for [segment] to [named job]."
Proof available: [ ] / to collect: [ ]
Price and terms: [packages / pilot terms / paid date for betas]
Channels (max 2): 1. [ ] daily: [n]   2. [ ] daily: [n]
Time block: [days/hours per week, calendar slots]

Week 1 — Build and start
- Dream list of [20–50] accounts, contacts enriched
- Network pass: [n] "who do you know" messages
- Write: one-sentence claim, 3 email/call variants, discovery question list, pricing page
- Validation or sales conversations booked: target [n]
- Daily: [n] outreach, [n] follow-ups

Week 2 — Conversations
- Daily outreach continues; [n] conversations held
- After each call: notes in CRM, next step booked, objection logged
- Friday: review ratios; change one variable only

Week 3 — Convert
- Proposals or pilot plans live on screen, never only by email
- Scoped trials: criteria, end date, decision-maker attending
- Ask every engaged contact for one introduction
- Daily outreach continues

Week 4 — Close and document
- Decision calls held for all open opportunities
- Paid conversions: target [n]
- Write v1 of the sales process: stages, questions, proof, objections and answers, pricing
- Decide: double down on channel / change segment / change claim

Weekly scorecard
| Week | Outreach | Conversations | Meetings | Trials/pilots | Paid | Top objection | One change made |

Stop or pivot rule: if after [n] conversations fewer than [n] confirm the problem, revisit the segment or claim before adding volume.

Hiring check (fill in when ready): leads/month [ ], founder close rate [ ], deal size [ ], cycle [ ], rep earnings if matching founder minus 25% [ ]
```

## Related playbooks

- `offer-and-icp`: when the segment, claim or offer is unclear, before building the 30-day plan.
- `prospect-research`: to research the dream-list accounts and find a fresh reason to reach out.
- `cold-email`: to write and test the founder's outreach once the claim is set.
- `discovery`: for the full structure of the founder's sales calls.
- `pipeline-and-metrics`: to track the weekly ratios once there is a steady flow of conversations.

## Learned from

- General industry practice for the public-demand-signal method and product-led outbound (no single named source)
- Eric Finch, Chris (co-founder) and Connor Murray (Tech Sales With Higher Levels); guests Kris Rudeegraap and David Daneshgar on that channel
- Alex Hormozi (Acquisition.com; "$100M Sales Team" and Scale or Fail consults)
- Saad Khaja (saadsells; Think School podcasts, Masterclass, Build100 Workshop)
- Dan Martell, Scott Leese, Erik Fisher, Vanessa Van Edwards on Mark Cuban, Derek Thompson (expert videos set)
- Sell Better panel: Michael (Clay solutions partner), Will Aitken
