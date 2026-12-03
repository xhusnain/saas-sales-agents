---
name: closing
description: 'Use whenever a B2B or SaaS deal is near a decision: pricing, discounts, proposals, quotes, ROI or business cases, negotiation, procurement or legal redlines, contract terms, or ''how do I get this signed''. Gives negotiation prep (walk-away, trades, counters to buyer tactics), discount-to-margin maths, approval levels, proposal and business-case templates and a dated path to signature. Use even for one quick pricing question. For deal health, see deal-review.'
---

# Closing

Closing is not a line at the end of a call. It is getting a clear commitment to the next step, and the last of those steps is a signature. The decision is mostly made in discovery (Miner); the close is where you ask for it, price it with confidence, and remove what is left in the way. This skill decides which kind of close a deal needs, writes the words for the price, the ask and the negotiation, prepares the numbers behind them (margin, business case, proposal, contract terms), and for larger deals lays out the dated path to signature with every stakeholder on it.

Before starting: read .agents/sales-context.md if it exists, and follow ${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

**Inputs to collect (ask only for what `.agents/sales-context.md` and the pasted material do not already answer):**
1. Deal shape: product, price or quote, contract length, number of users or units, segment (self-serve, SMB, mid-market, enterprise).
2. What discovery established: the buyer's problem in their words, its cost, their goal, why now, the date that matters to them.
3. People: who is on the calls, who signs, who else has a say (finance, IT/security, legal, procurement, end users), who is the champion.
4. Process: how they buy software, approval thresholds, budget timing, legal and security steps, any competitor in the deal.
5. Where it stands now and the exact words of any pushback.
6. For discounts and terms: list price, gross margin or cost to serve, your discount policy and approval levels (from sales-context if recorded).

**Steps:**
1. Classify the close with the table in section 1.
2. Check readiness (section 2). If a gate is open, the output is the work to close it, not a closing line.
3. Write what the user asked for, using the reference that fits:

| Request | Read |
|---|---|
| Present price, packages, a discount or "best price" reply | `references/pricing-and-negotiation.md` |
| Prepare for a negotiation or procurement round; a buyer tactic to counter | `references/negotiation-prep.md` |
| Can I give this discount? What does it cost? Who approves? Redlines | `references/contract-terms.md` + `scripts/deal_margin.py` |
| ROI, business case, "the CFO wants numbers", TCO | `references/business-case.md` |
| Write or send a proposal, quote or SOW; proposal gone quiet | `references/proposal-template.md` |
| Mid-market or enterprise path to signature, champion kit, absent decision maker | `references/mutual-action-plan.md` |

4. Add the next step with a date, and the fallback if the buyer does not decide.

**Output formats:**
- *Call close script:* recap → price → silence → ask → commitment check → next step, as short spoken lines with [placeholders].
- *Negotiation reply:* their ask, what it really means, your trade, exact wording, your walk-away line.
- *Negotiation prep:* the prep sheet, the trades with each give priced, the three tactics most likely in this deal with counters, and the walk-away line (`references/negotiation-prep.md`).
- *Deal-desk check:* recommendation for a named approver, effective discount including terms, margin after, trade received, risky terms with counters (`references/contract-terms.md` §4). Run the script for the numbers:
  `python3 ${CLAUDE_PLUGIN_ROOT}/skills/closing/scripts/deal_margin.py --list-price 48000 --discount 20 --gross-margin 80 --term-years 2 --billing quarterly --payment-days 60`
- *Business case or ROI one-pager:* every input labelled by source, conservative case first, a sensitivity line (`references/business-case.md` §4).
- *Proposal:* the structure and the dated signature follow-up ladder in `references/proposal-template.md`.
- *Mutual action plan:* the table in `references/mutual-action-plan.md`, with dates working back from the buyer's go-live date.

## The method

### 1. Choose the close for the deal's shape

| Deal shape | Who decides | What "close" means | Main tools |
|---|---|---|---|
| Self-serve or small team, card or simple order form | The person on the call | Sign or pay on this call | Recap, price, silence, ask; 1–10; card or order link now |
| SMB (Finch: up to ~100 staff, often under a month) | Economic buyer usually on call one | Decision on this call or a booked decision call within days | Decision makers on the call; decision call; live proposal |
| Mid-market | Buyer plus finance, IT, sometimes procurement and legal | Agreed path and dated steps; signature at the end | Champion, mutual action plan, legal in parallel |
| Enterprise (Finch: $200k+ often 9–12 months) | A committee; economic buyer must be earned | Each meeting ends with the next one booked; verified access to power | Multi-threading, champion kit, approval thresholds, scoped pilot |

Finch's payment pattern: very small companies sometimes pay by card; from roughly $5–10k, by invoice; mid-market adds procurement and legal; enterprise buys on one-to-three-year agreements. Treat these as his field observations, not rules.

### 2. Readiness before the ask
Ask for the decision only when these are true. If not, fix the gap first.
- [ ] The gap is agreed: where they are, where they want to be, what it costs to stay (Hormozi, Miner).
- [ ] You recapped it and they said yes: "Just to check I've got it: you're [current state, with their numbers], you want [goal] by [date], and the real issue is [what you solve]. Is that right?" (Hormozi's recap-and-label)
- [ ] Everyone who decides is on this call, or you know who they are and how they decide (Saad's Gate 2; Hormozi: nine times in ten you want them on the call).
- [ ] Price range was signalled before this moment, so the number is not a shock (Hormozi; Finch's ballpark on call one).
- [ ] You know their decision date and what happens on it.

### 3. Present the price live
- **Never send a price cold.** Give it on a call or on a shared screen, so you are there to answer the questions it raises. Hormozi calls this one of his few rules; an events firm that emailed proposals got "feels like a lot" replies it could not handle. In B2B, send the written version after the walkthrough (procurement needs it).
- **Walk the proposal line by line** (Saad): after each line, "Does this seem fair?" If not: "What would you want here instead?"
- **State it flatly, then stop talking.** "For [scope], it's [price] per [year], which covers [A, B, C]." Not "…is that OK?" (Saad: sounds unsure). Hormozi claims reps who wait at least eight seconds after the price close about 30% more; his number, from his teams.
- **Optional pre-frame** (Hormozi, from a tour seller): "It's not cheap" before the number. Use only if it is honestly at the high end of the market.
- **Frame price as return from the first call** (Murray, Elliott): cost of the problem, money or time saved, a customer with a similar result.
- **At most three packages** (Leese). Present the fuller option first and step down on request (Hormozi's top-tier-first).
- Detail on anchors, tiers, approval thresholds and discount trades: `references/pricing-and-negotiation.md`.

### 4. The ask
Pick one; do not stack them.
- **Commitment question** (Miner): "Do you feel this could be the answer to [the problem in their words]?" → "Why do you feel it is?" The why makes them sell themselves; a "yes, but" surfaces the objection while you can still handle it.
- **Choice of next step** (Martell, Miner): "Would you start with [team A] or roll out to both teams at once?" / "Kick-off on the 3rd or the 10th?" Then "Why that one?"
- **1–10** (Hormozi, as Saad runs it): "Where are you, 1 to 10?" → "Why not a 1?" → "What would make it a 10?" Fix a small gap on the call; a large one means back to discovery.
- **Plain ask** (Hormozi): if they already know the price, "Ready to get started?" in your own words.
- **Assumptive walk-through** (Elliott, Martell): describe what happens next, from order form to kick-off, then confirm. Only after the gap and trust are built; Miner keeps language neutral early and more assumptive only later in the call.
- Avoid "Are you ready to move forward?" as a cold question (Martell, Saad).

**Then the commitment check** (Martell), right after the yes: restate the problems it solves, then: "Short of something major changing, is there anything that would stop this going ahead or [the team using it]?" Then: "Anything you'd want to raise with me at this point?" (Miner). It surfaces doubts before they become a stalled signature.

### 5. When they will not decide today
- **Book a meeting from a meeting** (Hormozi, Martell, Saad). No call ends without the next one in the calendar, with its purpose stated: "The reason we're meeting Tuesday at 2 is to decide yes or no." Wait while they accept the invite (Martell).
- **Before sending any quote, ask two questions** (Saad): "What's the decision process for this?" and "When are you looking to decide?" No answer to the first means do not send yet. Then book the decision call for that date and do not chase before it.
- **Hormozi's BAMFAM ladder** when they say "I'll come back to you": offer two times; explain booking now saves both of you a to-do and can always move; shrink to 15 minutes; "When were you planning to let me know?" and make that the meeting.
- **Attach the meeting to the blocker** (Hormozi): the next call includes the other decision maker, or sits just after the budget date.
- **Proposal speed** (Hormozi): "You'll have it by tomorrow; what time can we go through it?" A week's wait suggests slow delivery.
- After the decision date passes in silence: one message naming the likely reason (price, timing, confidence), then permission to close the file, leaving the door open (Saad). Details: `references/mutual-action-plan.md`.

### 6. Negotiation and discounts (summary)
- Never concede on the first ask; trade, don't give (Finch). A fast 20% invites the next 10%.
- Trade for things worth money to you: longer term, prepayment, faster signature, volume, a case study or reference (Hormozi, Finch).
- Or remove scope to meet a number rather than cut the price for the same scope (Saad, Finch's de-scope). Buyers often then choose the full version.
- "If we solve price, is everything else agreed?" before any concession (Saad). If not, a discount gains nothing.
- Never negotiate with someone who cannot sign (Murray).
- Qualify out of an unbridgeable gap, calmly, with their own numbers (Finch).
- Prepare before the call: both sides' alternatives, your walk-away point (set from your alternative, not your margin), and the give-get list with each give priced. If their alternative is stronger than yours, add value or lower their risk; do not lead with price.
- Show what the discount really costs: with a fixed cost to serve, the share of margin removed is discount ÷ gross margin (20% off at 80% margin removes 25% of margin dollars). Payment terms, monthly billing and free months are discounts too; `scripts/deal_margin.py` adds them up.
- Every concession is conditional ("if you…, then we can…"), smaller than the last, one per email, and written on the order form.
- The deal-desk answer is a recommendation and the name of who approves it, never "approved".
Scripts: `references/pricing-and-negotiation.md`. Prep sheet and tactic counters: `references/negotiation-prep.md`. Margin, approvals and risky terms: `references/contract-terms.md`.

### 7. Multi-stakeholder deals
- Hormozi: about eight times in ten a long B2B cycle is the same pitch given up the chain, each person championing you to the next; in the other two, different people need different conversations. Script both.
- Build a champion who can sell without you (Murray, Saad); give them the words and a one-page case.
- Verify what a champion says with someone senior: "Where did that target come from?" (Finch lost months on a goal the director did not own.)
- Speak to each level in its own terms: users on workflow, managers on output, executives on return, risk and strategy (Finch).
- Know the approval thresholds and shape the first deal to fit under one when it helps (Finch).
- Run security, legal and procurement in parallel with evaluation, not after it (Murray).
- Give the champion a business case built from their numbers that survives being forwarded to a CFO who never met you (`references/business-case.md`).
- Fisher: find out what each person is measured on; a VP's real priority is what their own boss cares about.
Full plan: `references/mutual-action-plan.md`. Stakeholder map: use the one in the `deal-review` skill.

**What usually adds weeks, and the fix** (general practice):

| Adds time | Fix |
|---|---|
| Security review started after the evaluation | Start it during evaluation, from a ready security pack |
| Legal redlines started after price is agreed | Send your standard paper and DPA with the proposal; run legal beside procurement |
| Repeat demos for each new stakeholder | Record the first; give the champion a short version; bring the new person to one tailored session |
| Budget approval nobody mapped | Ask about approval thresholds and budget timing in discovery |
| Pilot with no end date or criteria | One use case, written success criteria, end date, decision meeting booked at the start |
| Price surprise in the written proposal | Discuss price out loud before writing it down |

### 8. After the signature
Start onboarding fast (Hormozi: quick delivery prevents cold feet). Log what you promised for the delivery team. Ask for a referral or introduction at the first clear result (Martell, Elliott), and start expansion conversations early rather than waiting (Finch: month two, not month five).

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Emailing a quote and waiting | Walk it through live, then send; book the decision call |
| "Are you ready to move forward?" with nothing before it | Recap, price, silence, a commitment or choice question |
| Filling the silence after the price | Say the price, then wait for them to speak |
| Discounting on the first ask | Ask what is behind it, then trade or de-scope |
| Negotiating with a contact who cannot sign | "Who else needs to agree to these terms? Can we include them?" |
| Pitching an absent decision maker through your contact alone | Get them on a call, or build the champion's one-page case together |
| Single-threading a mid-market or enterprise deal | Map every role; meet at least two levels |
| Trusting a champion's metric without checking it | Ask where it came from and who owns it |
| Forcing SMB pace on an enterprise buyer | Expect several discovery-type calls; stay useful through the slow months (Finch) |
| Looking too eager (fast talk, constant availability, everything included) | Slow down, run a process, hold terms (Finch's "whiz kid trap") |
| Fake deadlines or a price that returns after the "deadline" | Only real deadlines, and keep your word (Saad) |
| Ending a call without a booked next step | BAMFAM, always |
| Quoting "only 20% off" without the margin math | Show margin dollars removed and the effective discount including terms |
| Giving net 90, monthly billing and a discount separately | Price each term as a discount; trade the total |
| A business case built on the seller's assumptions | Label every input; turn assumptions into questions for the next call |
| Accepting uncapped liability or most-favoured pricing to win a logo | Counter with the standard position; send it to counsel |
| Telling the buyer a concession "needs special approval" when it doesn't | Only real approvals, named honestly |

## Where the experts disagree

**1. One-call close (Hormozi) vs. multi-stakeholder B2B cycles (Murray, Finch, Fisher).**
Hormozi's system is built to close on the first or second call: all decision makers present, price given live, objections looped until yes or time runs out. Murray and Finch describe mid-market and enterprise sales as running a process across many people over months, where pushing a single contact to decide damages the deal.
**B2B/SaaS default:** close on the call when the person on the call can sign and the amount sits under their approval limit (self-serve, SMB, small expansions). Everywhere else, the close on each call is a dated, accepted next step that moves the deal along the mutual action plan, and the "big ask" happens when the economic buyer is present. Hormozi agrees on the exception: he says not to push past the decision maker on very large deals.

**2. Does the closing technique matter?**
Martell and Elliott teach assumptive, choice-based closes as a skill. Miner says closing lines do not create the decision; if they pick an option, they had already decided.
**Default:** both are right at different points. The decision is made in discovery; the mechanics of the ask still matter, because many buyers who have decided never get asked (Saad: most salespeople never actually ask).

**3. Never send a written quote (Hormozi) vs. B2B procurement.**
**Default:** present it live first, always; then send the written proposal as the record. Never let the PDF be the first time they see the number.

**4. When to give the price.**
Saad: never name a number first, anchor high if forced. Finch: when asked on call one, give a conservative ballpark after one sizing fact. Hormozi: prefer they know the range before the sales call.
**Default for SaaS:** publish or give a range early (it qualifies faster and builds trust); give the precise quote only after scope and decision process are known.

**5. Discounts.**
Hormozi trades discounts for prepayment, commitment or promotion. Finch trades for term or volume and never concedes on the first ask. Saad refuses straight discounts and removes scope instead.
**Default:** never a discount for nothing. First try removing scope; if a discount is right, trade it for term, prepayment, timing or a reference.

**6. Urgency.**
Hormozi uses on-call bonuses and event-only offers. Saad uses urgency only when it is real and holds price rises even when it costs him the deal.
**Default:** only real deadlines (a genuine price change, a start-date slot, the buyer's own go-live date). Invented urgency costs trust that B2B renewals depend on.

**7. Guarantees and risk reversal.**
Hormozi raises price behind a strong guarantee. Saad dropped guarantees because clients stopped doing their part.
**Default for SaaS:** a scoped pilot with agreed success criteria and an end date, or exit terms, rather than a money-back promise. Shared success criteria keep both sides responsible.

**8. Responsiveness.**
Hormozi: speed wins everywhere. Finch: speed wins early, but replying within the hour for months on an enterprise deal signals you need it more than they do.
**Default:** fast to first contact and to proposals; steady and professional, not instant, during long negotiations.

## Quality checklist (run on every output)
- [ ] The close type matches the deal shape (who signs, amount, approval path).
- [ ] Readiness gates are checked; any open gate is named with the action to close it.
- [ ] Price is presented live, stated flatly, followed by silence and a single ask.
- [ ] The ask is one question; a commitment check follows a yes.
- [ ] Every call or email ends with a dated next step and its purpose.
- [ ] Any concession is traded for something specific, or replaced by a scope change.
- [ ] No fake deadlines, invented scarcity, or guarantees the seller cannot honour.
- [ ] For multi-stakeholder deals, every role in the plan has a name or is marked unknown.
- [ ] All [placeholders] come from the user's real facts or are flagged as missing.
- [ ] Any number cited is attributed to the person who claimed it.
- [ ] Any discount shows its margin effect and effective discount including terms; the approver is named and nothing is called "approved".
- [ ] Business-case inputs are labelled by source and confidence; a sensitivity line is included.
- [ ] Contract-term advice carries "not legal advice; check your own counsel".

## References
- `references/pricing-and-negotiation.md` — read when presenting price, building tiers, answering a discount or "best price" request, or when the price gap may be too big.
- `references/mutual-action-plan.md` — read for mid-market and enterprise deals, deals with procurement or legal, an absent decision maker, a stalled proposal, or when the user asks for a path to signature.
- `references/negotiation-prep.md` — read before any pricing call or procurement round: alternatives and walk-away, priced give-get list, buyer and procurement tactics with counters, quote/defer/escalate, round tracker.
- `references/business-case.md` — read when the buyer or champion needs an ROI, business case or TCO.
- `references/proposal-template.md` — read when a proposal, quote or SOW is owed, and for the dated signature follow-up ladder.
- `references/contract-terms.md` — read for discount approvals, margin questions, payment terms and redlines (not legal advice).
- `scripts/deal_margin.py` — run for effective price, margin, payback, approval band and the discount equivalent of each concession. `--help` explains the inputs; `--sample` shows a worked deal.

## Related playbooks
- `deal-review` — when the question is whether the deal is real, what is missing to close, or who is on the stakeholder map; come back here once the path is clear.
- `objection-handling` — when the pushback is a reason not to buy (trust, timing, fit) rather than a reason to buy cheaper.
- `competitive-selling` — when a named competitor or a cheaper rival quote is shaping the negotiation.
- `follow-up` — when a proposal or decision date has gone quiet past the ladder in `proposal-template.md`.
- `retention-and-expansion` — after signature: handoff, onboarding, and the renewal the contract terms set up.

## Learned from
Alex Hormozi ($100M Sales Team and business teardown videos); Jeremy Miner (NEPQ); Tech Sales With Higher Levels (Connor Murray, Eric Finch); Saad Khaja (saadsells); Dan Martell; Andy Elliott; Scott Leese; Erik Fisher; Mark Cuban as presented by Vanessa Van Edwards. Negotiation preparation (alternatives, walk-away), business-case structure and deal-desk economics are written as general industry practice.
