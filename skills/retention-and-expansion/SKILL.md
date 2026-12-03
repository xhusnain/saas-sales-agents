---
name: retention-and-expansion
description: 'Use whenever the user works on existing customers in B2B or SaaS: onboarding and first value, account health scores, usage drops, success plans, QBRs and business reviews, renewals, churn and cancellation requests, NRR and GRR, upsell and expansion, referrals, case studies or win-back. Keeps cancellation honest (no dark patterns). Use even for a quick NRR calculation. For new deals, see closing; for a live deal''s health, see deal-review.'
---

# Retention and expansion

The cheapest revenue is from customers you already have. This skill covers the work from the
signed contract onward: a clean handoff so the customer never repeats themselves, a first win
fast enough to beat early churn, renewal driven by usage signals rather than the calendar,
expansion started early and on purpose, and referrals and case studies that are asked for at
the right moment with the words supplied. Default context is B2B SaaS. The source notes are
thinner here than on prospecting and closing; where a section rests on one or two sources, or
on service-business and consumer examples translated to SaaS, it says so.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

1. **Find the moment.** Which is it: just closed (handoff, commitment check), first 30–90 days
   (activation), live account (health, expansion, referral), approaching renewal, or lost (win-back)?
2. **Ask only for what is missing:** what was sold and promised, the buyer's stated problem and
   target in their words, who signed and who uses it, contract term and renewal date, usage data
   (active users, key feature use, trend), the champion and other contacts, any complaints.
3. **Apply the matching section below** and pull exact wording from
   `references/scripts-and-templates.md`. For health scores, success plans, business reviews,
   NRR/GRR and the save conversation, use `references/health-and-reviews.md`.
4. **Output:** a short plan (who does what by when) plus ready-to-send messages or call scripts
   with [placeholders]. For a risk case, lead with the hypothesis and the evidence.

## 1. Churn starts in the sales conversation

- **Do not oversell.** Churn and refunds begin with what was promised (Martell). Saad: reps under
  pressure either lie or conveniently hide the truth, and both create mis-sold customers who cost far
  more once delivery starts; bad clients are the salesperson's responsibility.
- **Qualify for fit, not just for budget.** Hormozi: the easiest path to net revenue retention above
  100% includes selling only to people who need it, which is why qualification matters. Saad:
  referrals and eager buyers still get full discovery; the eager unqualified buyer causes the most
  problems.
- **De-scope the first deal when it helps adoption** (Finch): "Adding the fourth and fifth modules now
  would be premature; you wouldn't use them properly until month 8–12. Start with these three; if we
  get traction we grow into the rest." It builds trust and sets up expansion.
- **Frame free pilots as commercial from day one** (Finch). A free beta or pilot without an agreed date
  or condition for paying almost never converts after months of free help. State on the first call when
  and on what result it becomes paid.
- **Commitment check after the yes** (Martell's takeaway close): congratulate, restate the three problems
  they said this solves, then ask whether anything at all would stop them going ahead or using it. It
  surfaces hidden hesitation while you can still deal with it. Keep it a sincere question, not pressure.
- **Pay for retention.** Martell cites a company that made a post-sale satisfaction score affect
  commission; it changed how reps sold.

## 2. The handoff

Goal: onboarding starts from confirmation, not re-discovery. Martell: if the rep does not log what they
learned, the customer repeats everything at onboarding, "where all the gold is", and the experience
suffers. Leese: too many handoffs kill deals; keep them few and complete.

**What the handoff note must contain** (template in references):
- The buyer's problem and target in their own words, with the baseline number.
- What was sold, what was promised, and what was explicitly not promised.
- Every stakeholder: signer, champion, users, sceptics, and what each is measured on.
- The first win they expect and by when.
- Risks heard in the sales cycle (internal politics, a competitor, a past bad experience).
- Agreed success criteria for any pilot or trial.

**Onboarding opener** (Martell's shape): "I spoke with [rep]. They said you're dealing with [problems],
and given [situation] your target is [X]. Let me confirm that's right, then here's the plan."

**Alignment check before delivery** (Saad, from his agency): a senior person runs the first onboarding
call to check that what was sold matches what will be delivered. If it does not, fix it now: send it back
to sales to realign, and offer to unwind the deal if it cannot be fixed. "If you don't correct it, it's a
cancer." For SaaS: run this as a kickoff that confirms scope, success criteria and owners, and escalate
mis-sold promises to the AE and their manager the same day.

## 3. First value, fast

The notes agree that the first weeks decide everything, from three different angles:
- **Churn concentrates early.** Hormozi cites data from hundreds of thousands of memberships on one
  community platform: worst churn in month one (over 20% in every category), another drop around month
  three, a last big drop at month six, then about 2% a month. So: make the first 30 days excellent, build
  a bridge past month three, get people to month six. (Consumer memberships; use the shape, not the numbers.)
- **Daily use early predicts use later.** Higher Levels' own first product: if people did not use it daily
  in the first three days they never did. Their later product had 20–30% of users logging in daily. Signal
  to trust is usage and payment, not compliments; "affection is not retention."
- **Adoption needs a human even in AI products.** Daneshgar: the first 30–60 days decide adoption, and
  customers assume buying is the end of their work. Price so there is margin for real onboarding; a very
  cheap product cannot fund trainers.

**Design the first win:**
1. Pick one result the customer can reach within about a week (Hormozi: every new customer reaches a first
   win within seven days). Make it the first thing onboarding drives toward.
2. Measure the baseline before you start (Saad will not take a client without one; if they have none, the
   first job is building it). Without a before number you cannot show the after.
3. Make the first win produce proof: Hormozi's customers unlock a bonus by posting a video of their first
   result, which is onboarding and a testimonial at once. SaaS version: a short internal results note the
   champion can forward, with permission to quote it.
4. Keep early users close: Higher Levels put them in a shared chat channel with the founders' phone numbers,
   got on calls, and watched what they actually paid for.
5. Give the customer someone to complain to. Saad hires a calm account manager as the place frustration
   lands; without one, customers complain to people outside your company. He credits it with lower churn.

## 4. Retention and renewal

**Think in two numbers** (Hormozi): logo retention (share of customers still here, never above 100%) and
net revenue retention (revenue from the same cohort, which can exceed 100% when those who stay spend more
than leavers took away). Separate structural churn (customer closed, merged, the user left) from voluntary
churn; fix the voluntary kind. Company A selling 300 a year and losing them all needs far more acquisition
than company B selling 100 and keeping them, for the same revenue.

The formulas, for one fixed cohort over one window, excluding new customers:
GRR = (start − contraction − churn) ÷ start; NRR = (start + expansion − contraction − churn) ÷ start.
Worked (invented): $1,000,000 start, $150,000 expansion, $30,000 contraction, $70,000 churn gives
GRR 90% and NRR 105%. GRR can never pass 100%. Detail and logo retention:
`references/health-and-reviews.md` section 4.

**Score health, then watch the trend** (general customer-success practice). Score five dimensions on
0–100: usage depth, adoption breadth, relationship (sponsor engaged, contacts at two or more levels,
champion still in role), value delivered against the baseline, and support and commercial. Default weights
30 / 20 / 25 / 15 / 10, labelled as defaults until calibrated against one renewal cycle. Missing data is
neither healthy nor zero: compute over the dimensions you can measure, report coverage, and call it
"insufficient data" below 60% coverage. Green 75+, yellow 50–74, red under 50. A fall of 10+ points in 30
days marks the account "falling", which outranks a steady yellow. Champion departure, pricing-page visits
near renewal, or a written cancel request flag red whatever the score. Model, worked example, success plan
and business-review templates: `references/health-and-reviews.md` sections 1–3.

**Renew by signal, not by calendar** (Heath, Sell Better). Do not start renewal because it is six months
away. Form a hypothesis from product data (low feature adoption, low user adoption) and make the outreach
about that, with their own usage as the evidence.

Risk signals named in the notes:

| Signal | What it may mean | First move |
|---|---|---|
| Customer visits your pricing page within six months of renewal | Shopping around (Heath found this in a lost-account review) | Call now; open on value delivered and their goals |
| Customer comparing you on review sites | Evaluating alternatives (Gardner) | Account review with the champion |
| Power user's usage drops | Champion moved, left, or lost interest | Check their job status first; find who now owns it |
| Seats added while key usage falls | New department (upsell), reorg, or a new champion needed | Find out who the new users are |
| Single-threaded relationship | One departure ends the account | Build contacts at two or more levels |
| Complaints going outside your company | No internal place to vent | Put a named person on the account |

Heath's worked example: a power user's usage drops four months before renewal while six seats are added.
One pattern, three or four different conversations; check the champion's status first.

**Stay in touch on purpose.** Martell: most reps run to the next deal and never go back; ask how it is going
and how you can create more value. Hormozi's service clients call every past customer every 6–12 months with
notes on their situation. Fisher: in enterprise you sell to the same accounts for years, and business arrives
years after the relationship work. Saad's limit: be good to clients, but do not make them your friends; he
calls that his worst early mistake.

**Renewal terms.** Hormozi sells shorter terms that renew automatically, and uses mid-term reminders so
nobody is surprised ("the psychological right" to renew, on top of the legal one). For B2B SaaS, auto-renewal
is normal, but state it plainly at signing and remind before the notice window; a surprise renewal invoice
damages trust and the next renewal. In a new territory, renewals due this year come first: contractual uplift
often counts toward quota (Murray).

**Business reviews are about their results, not your roadmap.** Restate their goal in their words, show
before-and-after against the baseline, be honest about what is not working, plan their next period with
owners and dates, and keep product news to what serves that plan. Raise expansion only when health is
green and not falling. Agenda and prep: `references/health-and-reviews.md` section 3.

**The save conversation** (general practice). When a customer wants to cancel or downgrade, ask what changed
before offering anything, confirm the reason, then match the offer to it: too expensive → right-size to
actual use; not using it → a working session or pause; missing feature → a real workaround or an honest
roadmap answer; switching → ask what the competitor showed them; champion left → a fresh kickoff with the new
owner; bad experience → own it and fix the cause; closed or out of budget → let them go well. No hidden
cancel paths, no obstruction, no deep discount on the first ask (it teaches customers to threaten). Self-serve
products put the same logic in the cancel flow and recover failed payments with reminders, retries and
dunning emails. Table and wording: `references/health-and-reviews.md` section 5.

## 5. Expansion: upsell and cross-sell

**Land and expand does not expand by itself** (Finch). Founders land one team, pour everything into it and
wait for other teams to knock. They never do. Start in month two, not month five:
1. Ask each person on the landed team for one introduction to another department.
2. Tell the champion before going around them: "I see [name]'s team on [other side] is working on [X]. Would
   you introduce me, or are you fine with me reaching out directly?"
3. Run lunch-and-learns, go on site, and share the first team's results with the teams watching; it lowers
   their risk.

**Ask while they are mid-flight** (Hormozi). Selling the continuation or next tier only at the end gets about
a third to take it; asking at the halfway point, at two-thirds and at the end can get half to two-thirds.
Buying is easier mid-decision than as a new decision later. Do not wait until they have "finished getting
value". SaaS translation: raise the next tier or module at the first success milestone and at mid-term
review, not 30 days before renewal.

**Build the upgrade path into pricing** (Hormozi): a clear route for small customers to spend more. If 20% of
a cheap tier leaves but 10% take an upgrade worth many times more, revenue grows.

**Prescribe, do not push** (Hormozi's menu upsell, for transactional sales): unsell what they do not need
(earns trust), prescribe what they do, offer a small either-or choice, then use the payment method already on
file. In SaaS this maps to an account review that recommends removing unused add-ons and adding the one module
their goals need.

**Use their own facts** (Finch). A CTO resisted a support package: "we'll just hire an engineer." Finch knew
from the cycle that two engineers over two years had not solved it, and said so calmly as a summary of facts:
the most qualified team to hire costs less than what they had already spent without result.

**Treat new scope as a contract change** (Saad): "Can I make a few changes to our agreement? It didn't cover
what you're asking for now. Shall I amend the existing contract or set up a new engagement?" Not "would you be
open to paying?". Free extras are a judgement call per relationship.

**Bottom-up signals.** Four or five individual sign-ups from one company is the cue to call them; individual
users are guides into the account, not the deal (Finch). "Three of your reps already use it" is a wedge.

**Trade discounts for things you want** (Hormozi, Finch): prepayment, a longer term ("20% is only something we
consider for a multi-year commitment"), or a case study.

## 6. Referrals

Hormozi says referrals are 20–30% of his sales and that over 30% is possible; Martell says asking alone adds
about 30% to volume. Both unsourced; the shared lesson is that referrals come from asking, at a moment of high
trust, for a small specific number, with the words supplied.

**When to ask** (pick the earliest that is true):
- Right after the signature, while trust is highest (Hormozi, Saad).
- At the first "wow" moment: first milestone, first result seen (Martell).
- Right after a big win: "Are you happy? Who else around you needs this?" (Saad).
- On a cold call that did not book: "Who would this be relevant to, if not you?" (Saad).
- Right after a referral is given: "Anyone else come to mind?" (Hormozi).

**How:** compliment, ask for one or two names, ask for the introduction now, and supply the wording (scripts
in references). A cash bounty rarely moves a busy professional; Hormozi says partners want standing with their
own contacts, so offer something that makes the referrer look good (priority onboarding or an upgrade for the
person they introduce). Ask for permission to use the referrer's name.

Referred buyers still get full discovery (Saad).

## 7. Testimonials and case studies

- **Ask every successful customer** (Finch). Video first when possible: it is stronger proof and can be cut into
  short clips, a write-up and emails. Audio quality matters more than picture.
- **Collect proof for exactly what you claim** (Saad). Self-praise is discounted, third-party praise believed;
  meetings that do not convert usually lack proof.
- **Trade for it.** In a B2B negotiation, give the last discount points only for a case study: "I can only do
  the extra 5% if you commit to a video testimonial and a write-up in two months" (Finch). Finch also offers a
  future-purchase discount for a testimonial. Daneshgar's team brought in early customers in each new industry
  at a discount in exchange for a testimonial and case study.
- **Quantify it.** Finch's lesson from a hard call: the customer story that finally landed was specific (a named
  problem, retention up 25%, assets up 30%), and should have come at minute one, not minute six.
- **Use it everywhere.** Elliott sends case studies as value-adding follow-ups; Higher Levels say most of their
  converting emails are now testimonials; Hormozi films before-and-after proof on every job. For SaaS, structure
  each story as problem, what changed, measured result, a quote, and keep a library by industry and use case so
  reps can answer "do you have customers like us?"

## 8. Win-back

- **Churned and unhappy customers first** (Cuban, via Van Edwards). They once had budget and interest. Call
  personally, acknowledge what went wrong, re-pitch on what they valued. They are also the best research source.
- **Lost to a cheaper competitor** (Saad): a gracious call, not a fight: "I'm happy for you. One thing I've
  seen: providers who cut fees often can't support you later. If that matters a year from now, call me." He says
  those who come back stay.
- **Reactivation campaigns** (Hormozi): short monthly mini-campaigns of two or three emails to past customers,
  angles such as a savings summary from real customer data, an exceptional case study, or making good on
  something they did not receive. He expects 20–30% added revenue; that figure is his.
- **Closed-lost and stale trials are pipeline.** Finch called six-month-old trials and found restarted projects;
  an over-quota SDR revived two or three closed-lost deals per AE (Higher Levels). Past champions who change jobs
  are among the easiest new deals (Sell Better).

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Rep promises what delivery cannot do | Handoff lists "not promised"; kickoff checks scope; mis-sells escalate the same day |
| Customer repeats discovery at onboarding | Rep logs problems, targets and stakeholders before handoff |
| No baseline captured | Measure the before number during sales or in week one |
| Waiting for adoption to happen | Drive one first win inside about a week |
| Starting renewal at a fixed date | Start from usage signals; keep a live hypothesis per account |
| Single-threaded through one champion | Two or more contacts at different levels before the first renewal |
| Waiting for other teams to ask | Start expansion in month two with introductions from the landed team |
| Upsell pitched only at renewal | Raise it at the first success milestone and mid-term |
| "Do you know anyone?" with no wording or timing | Ask at a high-trust moment for one or two names and supply the message |
| Case studies with no numbers | Problem, change, measured result, quote |
| Ignoring lost and churned accounts | Scheduled win-back calls and campaigns |

## Where the experts disagree

| Question | Positions | Default for B2B SaaS |
|---|---|---|
| Contract length | Saad ran month-to-month, no lock-in. Hormozi: shorter terms that auto-renew. Finch: discounts only for multi-year | Annual with clear auto-renewal; multi-year only in exchange for price; monthly for small self-serve |
| When to ask for referrals | Hormozi and Saad: at the moment of payment. Martell: at the first "wow". Saad also: after a big win | Ask lightly at signature, properly at the first measurable win |
| Referral incentive | Hormozi: cash means little to affluent buyers; give status. Finch: a free month or future discount; affiliates get a percentage | B2B: status and reciprocity (priority onboarding for the referred, a thank-you, shared credit). Cash only for formal partners |
| Closeness to clients | Saad: be good to them, do not befriend them. Fisher: years of dinners and staying in touch | Professional warmth, frequent contact, no dependence on friendship |
| Guarantees | Hormozi uses guarantees to justify higher prices. Saad dropped his: clients stopped doing their part | Guarantee your effort and the process (named success criteria), not the customer's outcome |
| Upsell timing | Hormozi: mid-flight, before they finish. Finch: de-scope first, expand on traction | Land smaller, raise the next step at the first measured success |

## Quality checklist (run before handing over)

- [ ] The plan names who does what by when, with one owner per action.
- [ ] Handoff notes use the buyer's own words and include what was not promised.
- [ ] There is a baseline and a first win with a date.
- [ ] Risk calls start from a hypothesis and evidence, and never quote tracked data back creepily.
- [ ] Expansion asks go through or with the champion's knowledge.
- [ ] Referral and testimonial asks are for a small, specific number, with wording supplied.
- [ ] Numbers are attributed; consumer and service examples are flagged as such.
- [ ] No pressure tactics, false scarcity or deceptive framing.
- [ ] Placeholders instead of real company names.
- [ ] Any health score shows its weights (default or calibrated), coverage, and trend; missing data is not scored as zero.
- [ ] NRR, GRR and logo retention use one fixed cohort and one window, with the arithmetic shown.
- [ ] A save plan names the customer's stated reason and the offer matched to it; cancellation stays easy.

## Related playbooks

- `deal-review`: for open opportunities, including expansion deals that are now in the pipeline.
- `closing`: when an expansion or renewal turns into a negotiation over price and terms.
- `follow-up`: for re-engaging silent contacts and closed-lost deals outside the customer base.
- `pipeline-and-metrics`: to put NRR, GRR and renewal forecasts into the team's reporting.
- `objection-handling`: when a renewal or expansion conversation stalls on a specific objection.

## Learned from

Alex Hormozi ($100M Sales Team and Scale or Fail); Eric Finch and Connor Murray (Tech Sales With Higher
Levels) with guest David Daneshgar; Saad Khaja (saadsells); Dan Martell, Andy Elliott, Erik Fisher, Scott
Leese, and Mark Cuban as described by Vanessa Van Edwards (expert interviews); Sell Better (Daily Sales Show)
reps, especially Heath and Gardner. General customer-success practice for the health score, success plan,
business review and save conversation (no single named source).
