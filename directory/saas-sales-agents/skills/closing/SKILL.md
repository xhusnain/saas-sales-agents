---
name: closing
description: 'Use whenever a B2B or SaaS deal is near a decision: pricing, discounts, proposals, quotes, ROI or business cases, negotiation, procurement or legal redlines, contract terms, or ''how do I get this signed''. Gives negotiation prep (walk-away, trades, counters to buyer tactics), discount-to-margin maths, approval levels, proposal and business-case templates and a dated path to signature. Use even for one quick pricing question. For deal health, see deal-review.'
---

# Closing

Closing is getting a clear commitment to the next step; the last step is a signature. The decision is mostly made in discovery (Miner); the close is where you ask for it, price it with confidence and remove what is in the way. This skill picks the close a deal needs, writes the words for price, ask and negotiation, prepares the numbers (margin, business case, proposal, terms) and lays out the dated path to signature for larger deals.

Before starting: read .agents/sales-context.md if it exists, and follow ${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

**Inputs** (ask only for what is missing): deal shape (product, price, term, units, segment); what discovery established (problem in their words, cost, goal, why now, their date); people (on calls, signer, finance, IT/security, legal, procurement, champion); process (how they buy, approval thresholds, budget timing, competitors); where it stands and the exact pushback; for discounts: list price, gross margin or cost to serve, discount policy and approval levels.

**Steps:** 1. Classify the close (section 1). 2. Check readiness (section 2); an open gate means the output is the work to close it, not a closing line. 3. Write what was asked with the matching reference. 4. Add a dated next step and the fallback if they do not decide.

| Request | Read |
|---|---|
| Present price, packages, a discount or "best price" reply | `references/pricing-and-negotiation.md` |
| Prepare a negotiation or procurement round; counter a tactic | `references/negotiation-prep.md` |
| Can I give this discount, what does it cost, who approves, redlines | `references/contract-terms.md` (formulas in §1, output in §4) |
| ROI, business case, TCO | `references/business-case.md` |
| Proposal, quote, SOW; proposal gone quiet | `references/proposal-template.md` |
| Mid-market or enterprise path to signature, champion kit, absent decider | `references/mutual-action-plan.md` |

**Outputs:** *close script* (recap → price → silence → ask → commitment check → next step, with [placeholders]); *negotiation reply* (their ask, what it means, your trade, wording, walk-away); *negotiation prep* (prep sheet, priced trades, three likeliest tactics with counters); *deal-desk check* (`contract-terms.md` §4); others per their reference.

## The method

### 1. Choose the close for the deal's shape

| Deal shape | Who decides | "Close" means | Main tools |
|---|---|---|---|
| Self-serve / small team | Person on the call | Sign or pay on this call | Recap, price, silence, ask; 1–10; order link |
| SMB (Finch: up to ~100 staff, often under a month) | Economic buyer usually on call one | Decision now or a decision call within days | Deciders on the call; live proposal |
| Mid-market | Buyer plus finance, IT, maybe procurement and legal | Agreed, dated path; signature at the end | Champion, mutual action plan, legal in parallel |
| Enterprise (Finch: $200k+ often 9–12 months) | Committee; economic buyer must be earned | Each meeting books the next; verified access to power | Multi-threading, champion kit, thresholds, scoped pilot |

Finch (observation, not rule): card for tiny companies, invoice from roughly $5–10k, one-to-three-year agreements in enterprise.

### 2. Readiness before the ask
- [ ] Gap agreed: where they are, where they want to be, what staying costs (Hormozi, Miner).
- [ ] Recapped and confirmed: "You're [current state, their numbers], you want [goal] by [date], and the real issue is [X]. Is that right?" (Hormozi)
- [ ] Every decider is on the call, or you know who they are and how they decide (Saad; Hormozi: nine times in ten you want them there).
- [ ] A price range was signalled earlier (Hormozi; Finch's call-one ballpark).
- [ ] You know their decision date and what happens on it.

### 3. Present the price live
Never send a price cold (Hormozi); send the written version after. Walk it line by line: "Does this seem fair?" (Saad). State it flatly, then stop: "For [scope], it's [price] per [year], covering [A, B, C]." Hormozi claims waiting at least eight seconds closes about 30% more (his teams). Frame price as return (Murray, Elliott). At most three packages (Leese), fuller first (Hormozi). Optional "It's not cheap" pre-frame only if honestly true (Hormozi).

### 4. The ask (one, never stacked)
- **Commitment** (Miner): "Do you feel this could be the answer to [problem]?" → "Why do you feel it is?"
- **Choice** (Martell, Miner): "Start with [team A] or both teams?" → "Why that one?"
- **1–10** (Hormozi, as Saad runs it): "Why not a 1? What would make it a 10?" Small gap: fix now; large: back to discovery.
- **Plain** (Hormozi): "Ready to get started?" **Assumptive walk-through** (Elliott, Martell) only once gap and trust are built.
- No cold "Are you ready to move forward?" (Martell, Saad).

Then the **commitment check** (Martell, Miner): "Short of something major changing, is anything stopping this going ahead? Anything you'd want to raise now?"

### 5. When they will not decide today
- **BAMFAM** (Hormozi, Martell, Saad): book the next meeting with its purpose ("Tuesday at 2 is to decide yes or no") and wait while they accept.
- **Before any quote** (Saad): "What's the decision process?" and "When are you deciding?" No process answer: don't send. Don't chase before their date.
- **"I'll come back to you"** (Hormozi): two times; booking saves both a to-do; shrink to 15 minutes; "When were you planning to let me know?" Attach the meeting to the blocker (the other decider, the budget date).
- Date passed in silence: name the likely reason, then permission to close the file (Saad).

### 6. Negotiation and discounts
Never concede on the first ask; trade (term, prepayment, date, volume, reference) or remove scope (Finch, Hormozi, Saad). Ask "If we solve price, is everything else agreed?" first (Saad); never negotiate with a non-signer (Murray). Walk-away comes from your alternative, not your margin. Margin removed = discount ÷ gross margin (20% off at 80% removes 25%); terms and free months are discounts too. Concessions conditional, shrinking, on the order form; name the approver, never "approved".

### 7. Multi-stakeholder deals
Hormozi: about eight in ten long cycles are the same pitch passed up the chain. Build a champion who sells without you (Murray, Saad) and verify their goal above them (Finch: "Where did that target come from?"). Users on workflow, managers on output, executives on return and risk (Finch); a VP's priority is what their boss measures (Fisher). Fit the first deal under an approval threshold when it helps (Finch). Security, legal and procurement in parallel with evaluation (Murray); DPA with the proposal; pilots with criteria and an end date. Stakeholder map: `deal-review`.

### 8. After the signature
Onboard fast (Hormozi). Ask for a referral at the first result (Martell, Elliott); start expansion in month two, not five (Finch).

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Emailing a quote and waiting | Walk it live, then send; book the decision call |
| "Only 20%" without the maths | Show margin removed and effective discount |
| Single-threading, or SMB pace on enterprise | Map every role, two levels (Finch) |
| Looking too eager (Finch's "whiz kid trap") | Run a process, hold terms |
| Fake deadlines or invented approvals | Only real ones (Saad) |
| Uncapped liability or MFN to win a logo | Standard counter; counsel |

## Where the experts disagree (defaults)
- **One-call close (Hormozi) vs. long cycles (Murray, Finch, Fisher):** close on the call only when the person can sign under their limit; otherwise close on a dated next step; the big ask waits for the economic buyer.
- **Technique (Martell, Elliott) vs. decided in discovery (Miner):** both; still ask (Saad: most never do).
- **Price timing:** range early (Finch, Hormozi), exact quote once scope and process are known (Saad never names a number first); live first, then written.
- **Urgency and guarantees:** only real deadlines (Saad); for SaaS, a scoped pilot or exit terms rather than a money-back promise (Hormozi uses guarantees; Saad dropped them).
- **Speed:** fast early (Hormozi); steady, not instant, in long negotiations (Finch).

## Quality checklist
- [ ] Close type fits signer and amount; open gates named with actions.
- [ ] Price live, flat, silence, one ask; commitment check after a yes; dated next step with purpose.
- [ ] Concessions traded or replaced by scope; no fake deadlines, scarcity or guarantees.
- [ ] Roles named or marked unknown; placeholders real or flagged; numbers attributed.
- [ ] Discounts show margin effect and effective discount with terms; approver named.
- [ ] Business-case inputs labelled, with a sensitivity line.
- [ ] Contract advice says "not legal advice; check your own counsel".

## Related playbooks
`deal-review` (is it real, stakeholder map) · `objection-handling` (reasons not to buy) · `competitive-selling` (a named rival or cheaper quote) · `follow-up` (gone quiet past the ladder) · `retention-and-expansion` (after signature).

## Learned from
Alex Hormozi ($100M Sales Team, teardown videos); Jeremy Miner (NEPQ); Tech Sales With Higher Levels (Connor Murray, Eric Finch); Saad Khaja (saadsells); Dan Martell; Andy Elliott; Scott Leese; Erik Fisher; Mark Cuban as presented by Vanessa Van Edwards. Negotiation preparation, business-case structure and deal-desk economics are general industry practice.
