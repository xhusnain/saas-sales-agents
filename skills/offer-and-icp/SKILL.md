---
name: offer-and-icp
description: 'Use whenever the user decides who to sell to or what to offer: ideal customer profile, segments and tiers, hard vs soft filters, buying triggers, building or cleaning a target list (verification, de-duplication, suppression), the offer, guarantees, lead magnets, positioning against competitors and ''do nothing'', or why the offer isn''t landing. Uses real proof or placeholders, never invented results. For one account''s research, see prospect-research.'
---

# Offer and ICP

Most "sales problems" are offer or targeting problems wearing a disguise. If the wrong people are on the list, or the right people hear a vague, risky, commodity offer, no script or sequence will rescue the numbers. This skill fixes the two things that sit upstream of every email, call and demo: exactly who the company sells to (and when they are most likely to buy), and what it offers them, framed so that buying looks safer and more valuable than staying put or picking a competitor. The output is a set of one-page documents a founder or sales team can hand to reps and to anyone writing outreach.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

**Inputs to collect** (ask only for what is missing; work with partial data and label assumptions):

1. What the product does, in one sentence, and the outcome a customer gets.
2. The 5–10 best current customers: industry, size, buyer title, deal size, cycle length, why they bought, what they used before. Also the 3–5 worst customers and why.
3. Lost deals and the stated reasons (price, timing, competitor, no decision).
4. Price, packaging, and how customers pay today.
5. What prospects do instead: a named competitor, spreadsheets, an internal build, an agency, nothing.
6. Proof available: case studies with numbers, logos, testimonials, usage data.
7. Sales motion: self-serve, inside sales, field/enterprise. Average contract value.
8. Can the company handle double the customers next quarter? (Hormozi's first diagnostic question: if not, it is supply-constrained and more demand is not the fix.)

If there are no customers yet, say so, build the ICP as a hypothesis, and attach a validation plan (see the `founder-led-sales` skill for validation calls).

**Steps:**

1. **Diagnose the order of failure** before writing anything (section 1).
2. **Build the ICP from evidence**, not aspiration (section 2).
3. **Segment, score and tier**, then specify and clean the lists (section 3; detail in `references/icp-segmentation-and-lists.md`).
4. **Name the triggers** that open a buying window for each segment (section 4).
5. **Construct the offer** per segment and per stakeholder (section 5).
6. **Decide risk reversal and pricing anchors** (sections 6–7; detail in `references/offer-guarantees-and-pricing.md`).
7. **Position against doing nothing and against competitors** (sections 8–9).
8. **Write the output** using the templates at the end, then run the quality checklist.

## The method

### 1. Fix the business back to front

Hormozi's order of work: the offer, then how it is sold, then who it is sold to, then how they hear about it. Saad Khaja reaches the same order from the field: offer, distribution, then sales skill, with sales the last and least able to compensate for the other two. Decision rules:

- Reps book meetings but few close, and the lost reasons are "not a priority" or "too expensive": the offer is weak or aimed at the wrong segment. Fix here first.
- Reps cannot get replies from anyone: check targeting (wrong titles, wrong size, no trigger) before rewriting copy. Margaret (Sell Better) puts it plainly: a bad offer fails on every channel.
- The founder closes and hired reps do not: founder conviction was carrying a weak offer and weak distribution (Saad). Document and strengthen the offer before hiring more people.
- Close rate is very high and the team is busy: likely underpriced (section 7), or supply-constrained.

### 2. Build the ICP from what is true about the best buyers

Start from evidence, in this order (Martell, Fisher):

1. **Who gets the most benefit?** List the customers with the best outcomes, fastest cycles, least discounting and lowest churn.
2. **Vertical and sub-sector where the company wins most.** Not "healthcare" but the sub-sector where case studies cluster.
3. **Size sweet spot.** Look for where won deals cluster and ignore both ends, even if the large end is tempting.
4. **Who was in the won deals.** The titles that initiated, championed and signed.
5. **Why they bought now.** The event or pressure that made it urgent (feeds section 4).
6. **Why others did not buy now.** Finch's point for AI and new categories: define the ICP by the reasons to buy and not buy now, not just by title and spend.

**Narrow until the message writes itself** (Finch). Go industry, then sub-sector, then size or revenue band, then exact title, then a technographic or skill tag. "HR managers at large industrial companies" is too broad; "VP Finance at e-commerce companies with $1–50M revenue" is a segment one email can speak to. Persona granularity matters: "IT" is not a persona; an IT director, a sysadmin and a database administrator care about different things.

**Prefer segments where buyers have money and few vendors serve them** (Hormozi), and the least price-sensitive group already in the customer base. In his examples, professional buyers who shop suppliers against each other commoditise you, while owners buying for themselves tolerate higher prices.

**If everyone could be a buyer, the ICP is wrong** (Martell). Fisher: "If you try to sell to everybody, you'll sell to nobody."

**Split hard filters from soft preferences** (general practice). For each attribute ask: "If an account matched everything except this, would we still contact them?" No means a hard filter that decides who is on the list (sub-sector, size floor, serviceable region, a required integration). Yes means a soft preference that ranks and personalises but never excludes (triggers, preferred tech, title variants). Triggers are almost always soft. Few hard filters, checked most selective first; disqualifiers split the same way (detail in the reference, section 2).

**Score candidate segments** before choosing (Margaret's niche scoring, 1–5 each):

| Criterion | Question |
|---|---|
| Pain | Is this bleeding or nice-to-have for them? |
| Money | Does budget for this kind of fix exist? |
| Growth | Is the niche growing or at least stable? |
| Size | How many accounts? (Small markets justify deeper research per account.) |
| Reachability | Can we find and contact the right people? |
| Unique fit | Do we have proof, features or experience others lack here? |

Evidence quality, strongest first: customer conversations, then interviews with people in the niche, then desk or AI research (weakest).

### 3. Segments, tiers and lists

- **Tier accounts by where the company actually wins** (Fisher): Tier 1 perfect fit, highly personalised; Tier 2 tightly relevant nurture; Tier 3 imperfect fit, used as the test bed for new messages, which are promoted upward when they work.
- **Run two buckets** (Murray): a high-volume bucket worked with persona-by-industry templates, and a small strategic bucket each week worked with account-specific research.
- **Match effort to deal size** (Buckley): around $2K ACV, drop non-responders fast and return on a trigger; $50–100K, tier and invest in the top; enterprise, every touch hand-made.
- **Build homogeneous lists before sending anything** ("coil the spring", Murray): one list per title per industry, ideally per trigger, about 100 people each, with one message and one call opener per list.
- **Use at least five filters** (Venetz): four firmographic (one may be technographic) plus one exact job title.
- **Aim for a monthly priority list of 200–400 people** (Harini's figure) and exclude current customers, noise titles and recently contacted people.
- **Clean before you send.** Verify every address and act on the result class (valid: send; invalid, role and disposable: remove; catch-all and unknown: small separate batch or re-verify, never full volume). Re-verify anything older than 30 days, since the Sell Better panel cites about 30% of contact data going stale a year. De-duplicate on email, then LinkedIn URL, then name plus company domain. Check one master suppression list (unsubscribes, bounces, "not interested", customers, open deals, recently contacted) before every launch. Enrich in the order that saves credits: filter and suppress first, verify only rows with an email, run AI research only on verified in-ICP rows.

Full list-building procedure, scoring model, data sources, the hygiene calendar and the suppression list: `references/icp-segmentation-and-lists.md` (section 7 for cleaning).

### 4. Triggers and the buying window

A buyer may have a hundred problems and budget for five this year (Harini). Outreach lands only if it hits one of the five. A trigger is the event that suggests which ones. For each segment, list 3–6 triggers that historically preceded purchases: a new executive in the buying seat, a funding round with a stated purpose, specific job postings, a compliance deadline, a competitor's contract coming up for renewal, headcount changes, a stated initiative in an earnings call, a seasonal peak.

Rules:
- A signal from a non-ICP person does not make them ICP (Venetz, Aitken). A coordinator who attends every webinar is a reason to approach the actual buyer.
- January to March brings job changes, planning and new budgets (Sell Better panel); time segment campaigns to it.
- For turning a trigger into a message for one account, use the `prospect-research` skill.

### 5. Construct the offer

**The offer is not the product.** It is the product positioned for a specific person with a specific problem (Margaret). The same product needs a different offer for each stakeholder: the budget holder, the daily user, IT and finance each hear what they are measured, bonused or blamed on (Harini, Aitken).

**Value equation** (cited on Sell Better by Margaret; the same frame underlies Hormozi's "perceived likelihood of achievement"):

> Value = (dream outcome × perceived likelihood of achieving it) ÷ (time delay × effort and sacrifice)

Work each term:

| Term | Raise or cut it by |
|---|---|
| Dream outcome | Make it specific and measurable: "close the books in 3 days instead of 9", not "streamline finance". Frame it the way the buyer frames the problem (Leese: the client wants more suits sold in Spain, not better translation). |
| Likelihood | Proof per claim, a named method, look-alike customers, a believable claim size. "Triple your revenue" lowers likelihood (Aitken); "hit your KPIs in 3 months instead of 9" holds it (Harini). |
| Time delay | Shortest credible time to a first measurable result. AI buyers expect a visible result within one to two months (Finch). |
| Effort | Done-for-you setup, migration, integrations, templates; reduce the buyer's job to approve or not approve (Saad). |

**Offer stack, adapted for SaaS** (Saad's version, which he credits largely to Hormozi):

1. A specific outcome for a specific segment.
2. The 5–6 obstacles that segment hits on the way to it.
3. One component of the offer per obstacle (feature, service, onboarding, template, integration), so the price looks small against what is included.
4. Proof behind every claim.
5. Lower time and effort: short time to first value, setup included, no hidden add-ons.
6. Risk reversal, chosen deliberately (section 6).
7. Urgency only if it is real (a cohort start, onboarding capacity, a price change already scheduled). Fake deadlines read as fake.
8. A named method, so the offer cannot be lined up against a commodity list of features.

**Lead with one purpose-built use case.** Finch reports that "AI for X" and "flexible platform that can automate anything" pitches stopped earning attention by mid-2024; a flexible engine sounds like a nice-to-have. State a narrow segment and a problem already solved, as if built for them: "We built [product] specifically for [narrow segment] to [named job at stated scale]."

**Consider an easier entry offer.** Lead with the small, fast, low-risk piece and expand later: Michael (Sell Better) sells a quick, measurable result before the bigger project; Saad's enterprise route is to find the smallest place to deliver value first; Hormozi's "foot-in-the-door" is the small job competitors ignore. In SaaS: one team, one use case, one integration, priced under an approval threshold (section 7).

**Build a front-end offer (lead magnet) for cold outreach** (general practice). A cold prospect will not book a demo from a stranger, but may accept something small and useful that shows competence. Builder:

1. **Answer four intake questions:** what you sell; the best customer's main problem just before they bought; what you could deliver in under 30 minutes that a buyer would happily pay a small fee for; what you must not offer (legal, regulatory or contractual limits).
2. **Generate candidates from these shapes:** a short audit of one thing (one page, one workflow, one report); a benchmark against peers from data you are allowed to share; a template or checklist they can use today; a teardown of one public asset with three fixes; a small slice of the work done free (check 100 rows, fix one flow); a 15-minute working session on their real case; a relevant introduction to a peer; access to a tool or calculator.
3. **Score each 1–5** on: cost to deliver at volume (5 = cheap), value to the buyer, how well it shows your competence, how hard it is for others to copy. Keep only those scoring 15/20 or more.
4. **Rules:** ask before sending ("want me to send the three fixes?"), so a reply is permission; never gate it behind a form in cold outreach; a meeting is not a lead magnet; deliver exactly what was promised; the magnet must lead naturally to the problem the paid product solves. Test magnets like any other variable (the `cold-email` skill).

**If you cannot show ROI, sell a baseline** (Saad). Ban vague words such as "better" and "grow". Measure the customer's current number before starting and sell the move to a target. If they have no baseline, the first engagement builds it.

**Know what you are really selling** (Cuban via Van Edwards): repositioning came before the pitch worked. Ask what the buyer is actually paying for (relief, status with their boss, a promotion, a quieter month-end) and make the offer about that.

### 6. Risk reversal and guarantees

Guarantees raise perceived likelihood and make "do nothing" look worse, but they can also remove the customer's commitment. Decision rules:

- **No proof yet:** offer a guarantee to win the first customers, and remove or tighten it as proof accumulates (Saad).
- **At scale, make it conditional on the customer's inputs** (Saad): the guarantee voids if they miss onboarding sessions, do not connect the data source, or do not assign an owner. Unconditional promises in a service-heavy sale led his clients to stop showing up.
- **Guarantee what you control**, such as time to go-live, uptime, support response, or migration completeness, rather than the business outcome you do not control. Saad: "our process is definitive, the outcome is not."
- **Use the guarantee to justify a premium** (Hormozi): decide whether you can be faster, more reliable or easier than alternatives, guarantee it with real consequences, and price 20–40% higher. If you miss, you are back at the old price.
- **Usage pricing gets a cap** (Hormozi's not-to-exceed): quote the estimate plus a ceiling so the buyer cannot get a surprise bill. Finch makes the same point about AI consumption pricing.
- **Scoped pilots are a form of risk reversal** in B2B: one use case, written success criteria, an end date, and the manager or budget holder attending the plan review (Finch).

Scripts and variants: `references/offer-guarantees-and-pricing.md`.

### 7. Pricing anchors as positioning

This section covers price as a positioning signal. Negotiation tactics belong elsewhere.

- **Break the commodity frame** (Hormozi). If a buyer can line two offers up on one number (per seat, per hour), the cheaper one wins. Price on the unit that maps to outcome or scale, and add components competitors omit so the comparison becomes apples to oranges.
- **At most three packages, showing the two features each segment cares about** (Leese). A confused buyer does not act.
- **Present the top tier first** and step down only on a budget signal (Hormozi).
- **Too cheap reads as not ready.** A large buyer who knows what the outcome costs sees a low quote and concludes the vendor is not serious (Saad).
- **The close rate tells you about headroom.** Hormozi's rule of thumb from one-to-one consults: 80%+ means room for 2–3x; around 40% is close to ideally priced; below that, fix the sales motion before touching price. Saad: more than half of sales calls buying means too cheap; aim for 30–40% closed within a month. These come from high-touch service and consult sales; treat them as directional for SaaS.
- **Know the approval thresholds** (Finch): one client found about $100K was a common sign-off cliff and about $250K could go to the CEO. Design entry packages to sit just under the buyer's threshold.
- **No-brainer ratio** (Daneshgar): buyers want to save 5–10x what they pay. If the job costs them $5,000 a month in people, $500–1,000 a month is an easy yes.
- **"Basically free" anchor** (Hormozi): when the purchase returns more than it costs inside a period the buyer cares about, say so in their numbers.
- **Self-serve versus assisted price** (Hormozi): charge more to buy through a human. If everyone still chooses the call, the base price is too low.

### 8. Position against "do nothing"

The most common competitor is the status quo. Finch: for a VP, the only thing worse than adopting late is picking the wrong tool, so "build it ourselves" and "wait 12 months" win by default. Hormozi notes most buyers of an incumbent are neither happy nor unhappy, just stuck.

- **Make staying put visibly risky.** Hormozi's three doors: best case (it works), worst case (it does not and the guarantee applies), and do nothing, which is the only door with a guaranteed bad outcome, because the problem that brought them here stays.
- **Quantify the cost of inaction** in their numbers: what it costs now, what happens in 6–12 months if nothing changes, and who personally feels it (Leese's "enough pain, urgent priority"; Miner: current pain and fear of future pain drive change, gain is a distant third).
- **Answer the build-it-ourselves objection in the offer**: time to value, maintenance burden, who owns it when the builder leaves.
- **Answer the "small vendor might not last" doubt** with proof of stability, a data-export guarantee, or a phased start.
- **Phrase the incumbent comparison without attacking**: "most teams we talk to aren't unhappy with [current approach], they just haven't had a reason to compare it to [specific outcome]."

### 9. Position against competitors

- **Never run them down** (Buckley). The prospect assumes you will talk about them the same way.
- **Widen the decision** ("local to global", Hormozi). Buyers go to price when they have no other variable. In discovery, ask preference questions about components the cheaper option omits, each tied to risk, speed or ease ("does it matter to you whether [migration / support response / audit trail] is included?"). Each yes becomes a line in the offer.
- **Ask the comparison back** (Hormozi): "If we were the same price, which would you pick? Why?" Their answer is why the prices differ.
- **Sell the missing piece, not a replacement** (Saad's diagnosis against in-house teams): acknowledge what they already have, then name the concept or capability it lacks.
- **Make the new familiar and the familiar new** (Thompson's MAYA). A new category should be attached to a tool or workflow the buyer already trusts; a crowded category needs one clear new angle.
- **Name a quality variable competitors cannot claim** (Hormozi's internal certification idea), such as a named onboarding method or a published response-time standard.
- **Arrive first.** Gardner (Sell Better) claims the first vendor to shape the buyer's requirements wins about 7 in 10.

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| ICP written from who you wish bought ("enterprise banks") | Rebuild from won deals: sub-sector, size band, titles, triggers. |
| One persona for a whole department | Split by title; one message per title. |
| Adding leads or reps to a weak offer | Fix offer and targeting first (section 1). |
| Feature list presented as the offer ("12 integrations, AI insights") | Outcome + obstacles + one component per obstacle + proof. Leese calls this being a "feature preacher". |
| Same offer for every stakeholder | One offer per role, tied to what that role is measured on. |
| Unbelievable claims ("10x your pipeline") | One specific, provable result in a stated time. |
| Unconditional outcome guarantee in a sale that depends on customer effort | Conditional guarantee on inputs, or guarantee what you control. |
| Seventeen plans and add-ons | Three packages at most, top tier first. |
| Pricing per seat in a market where everyone prices per seat | Change the unit or add the components others omit. |
| Treating a non-ICP signal as a lead | Use it to reach the real buyer; nurture the signaller. |
| Positioning only against competitors | Position against doing nothing first; it is the most common loss. |
| Fake urgency or scarcity | Use only real constraints; otherwise none. |

## Where the experts disagree

| Question | Positions | Default for B2B/SaaS and why |
|---|---|---|
| Offer a guarantee? | Hormozi: guarantees make the best-case/worst-case close much stronger and justify a premium. Saad: in a service business they remove the client's commitment; he dropped them and doubled price. | Guarantee what you control (go-live, support, migration) and make any outcome guarantee conditional on customer inputs. SaaS outcomes depend on adoption, so Saad's failure mode applies. |
| What close rate means "priced right"? | Hormozi: around 40% is near ideal; 80%+ means 2–3x headroom. Saad: 30–40% within a month; over 50% means too cheap. | Both point the same way. Use 30–40% on qualified opportunities as the target band, and check the loss reasons are budget, not skill. |
| Go narrow first, or follow customers broad? | Finch and Hormozi: one narrow avatar ("ten miles deep and an inch wide"). Daneshgar: product direction followed several paying customers asking for the next step, against "win one niche then go broad" advice. | Narrow for targeting and messaging; let paying customers pull the product roadmap. They are different decisions. |
| Land small or land big? | Finch: landing at $50–200K is easier but the buyer uses "we'll expand later" to push price down; $500K+ with no proof is very hard. Hormozi: foot-in-the-door offers. | Land small under the approval threshold with an agreed expansion path written into the plan. |
| One offer or many? | Saad: one service, one price. Hormozi: tiers, top tier first. | One core offer per segment, up to three packages. |
| Is outbound still worth it as a channel? | Leese: outbound is dying; "go to network, not go to market". Murray, Fisher: it works when targeted and consistent. | Targeted outbound to narrow lists plus network growth. Weak targeting is what is dying. |

## Quality checklist (run before handing over)

- [ ] Every ICP attribute traces to won-deal evidence or is labelled as a hypothesis with a test.
- [ ] Segments are narrow enough that one email could speak to all of them; titles are exact.
- [ ] Each segment has 3–6 named triggers and a time-of-year note if relevant.
- [ ] The offer states a specific, measurable outcome and a time to first result.
- [ ] Every claim has proof attached or is marked "proof needed".
- [ ] There is a stakeholder table: each role, what it is measured on, its version of the offer.
- [ ] The guarantee is either absent by choice or conditional and tied to what the company controls.
- [ ] Packages are three or fewer, with the unit of price chosen on purpose.
- [ ] "Do nothing" is addressed with cost-of-inaction numbers in the buyer's terms.
- [ ] No competitor is disparaged; differences are framed as preference questions.
- [ ] Every number quoted from an expert names who claimed it; nothing anecdotal is presented as a benchmark.
- [ ] No urgency or scarcity that is not real.
- [ ] Hard filters and soft preferences are listed separately; triggers sit in soft.
- [ ] Any list handed over has been verified, de-duplicated and checked against the suppression list, or says it has not.
- [ ] Any lead magnet scored 15/20 or more and is offered on permission, not behind a form.

## Output format

Produce these three documents. Use [placeholders] where data is missing and list the missing data at the end.

### A. ICP one-pager

```
ICP ONE-PAGER: [Company] — [date] — status: evidence-based / hypothesis

Primary segment: [industry > sub-sector], [size band: employees or revenue], [geography]
Hard filters (exclude if not met): [e.g. sub-sector, size floor, region, required system]
Soft preferences (rank and personalise only): [e.g. triggers, preferred tech, title variants]
Exclusions: [current customers, segments that churn, sizes we cannot serve]
List hygiene: verified [date] / de-duplicated / suppression checked [Y/N]

Buying committee
| Role (exact title) | Part in deal (initiator/champion/signer/blocker) | Measured on | Their pain in their words |

Evidence: [n] won deals match; median deal [$]; median cycle [days]; churn in segment [x%]
Why they buy now (triggers): 1. [ ] 2. [ ] 3. [ ]
Why they do not buy now: 1. [e.g. build in-house] 2. [wait for incumbent] 3. [ ]

Segment score (1–5): Pain [ ] Money [ ] Growth [ ] Size [ ] Reach [ ] Fit [ ] = [ ]/30

Tiers
- Tier 1 ([n] accounts): [criteria] — personalised, multi-channel
- Tier 2 ([n]): [criteria] — segment templates, nurture
- Tier 3 ([n]): [criteria] — test bed for new messages

Lists to build (one row per list, ~100 people each)
| List name | Industry | Size | Title | Trigger | Message angle |

Secondary segment to test next: [ ] — test plan: [list size, message, success metric]
```

### B. Offer one-pager (one per segment)

```
OFFER: [Named method / offer name] for [segment]

Outcome: [specific, measurable] within [time to first result]
Obstacles we remove → component that removes it → proof
1. [obstacle] → [component] → [case study / metric]
2. ...
Effort we take off them: [setup, migration, training included]
Risk reversal: [guarantee or pilot terms, conditions]
Front-end offer for cold outreach: [lead magnet] — score [ /20] — offered as: "[permission question]"
Real urgency (if any): [capacity, cohort, scheduled change] / none
Packages: [Top tier first — name, unit, price] [Middle] [Entry, under approval threshold of ~$X]
Cost of doing nothing: [their number now] → [in 6–12 months] → [who feels it]
Stakeholder versions
| Role | What they hear (one sentence) | Proof they need |
One-sentence value proposition: We help [segment] [outcome] by [method], without [main effort/risk].
```

### C. Positioning sheet

```
Versus doing nothing: [risk of staying] / [cost of inaction] / [answer to "we'll build it" and "we'll wait"]
Versus [competitor]: where they are strong (be honest) / where we differ / preference questions that surface it / "if same price, which would you pick?" follow-up
Versus in-house team: what they have / what they lack / how we add it
Familiar anchor (for new categories): "Think of it as [known tool/workflow], but [one difference]"
Never say: [disparaging lines, unprovable claims]
```

## Related playbooks

- `sales-context`: to save the finished ICP, offer and proof points so every other skill reads them.
- `prospect-research`: to research individual accounts on the list and find a fresh reason to reach out.
- `email-deliverability`: for bounce and complaint stop-lines, sending limits and domain health once the list is clean.
- `cold-email`: to turn the offer and front-end offer into copy.
- `competitive-selling`: when a named competitor is in a live deal, beyond the positioning sheet here.

## Learned from

- Alex Hormozi (Acquisition.com; "$100M Sales Team" training and Scale or Fail consults)
- Saad Khaja (saadsells; Think School and Peter Cardoz podcasts, Masterclass, Build100 Workshop)
- Eric Finch and Connor Murray (Tech Sales With Higher Levels); David Daneshgar (guest on that channel)
- Sell Better panel: Margaret (Woodpecker), Harini, Leslie Venetz, Heath (Mixmax), Will Aitken, James Buckley, Michael (Clay solutions partner), Jonathan Gardner
- Dan Martell, Scott Leese, Erik Fisher, Derek Thompson, Vanessa Van Edwards on Mark Cuban (expert videos set)
- Jeremy Miner (NEPQ), for the pain and fear-of-future-pain drivers
- General industry practice for hard and soft filters, list hygiene and the lead-magnet builder (no single named source)
