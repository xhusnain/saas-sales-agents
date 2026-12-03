---
name: competitive-selling
description: 'Use whenever a competitor, incumbent tool, in-house build or ''do nothing'' comes up in a B2B or SaaS deal: battlecards, ''they''re cheaper'', ''we already use X'', ''we heard bad things about you'', ''how do we beat X'', displacing an incumbent at renewal, or tracking competitor intel. Keeps every claim honest and sourced. Use it even when the competitor is mentioned in passing. For a non-competitive objection, see objection-handling.'
argument-hint: "<competitor name, deal notes or the buyer's words>"
---

# Competitive selling

Most B2B deals have a rival in them, even when nobody names one: another vendor, the tool the buyer already pays for, an internal build, or simply carrying on as they are. This skill turns that rival into a plan. It produces three things: a **battlecard** a team can keep and refresh, an **in-deal play** for one live opportunity, and **wording** for the moment a buyer mentions a competitor. Everything rests on one idea that runs through our sources: you win by helping the buyer see a real difference that matters to *them*, never by running the other side down.

Before starting: read .agents/sales-context.md if it exists, and follow ${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

**Inputs (ask once, only for what is missing):**
1. **Which rival.** A named vendor, the incumbent, "build it ourselves", or "do nothing". Never draft a battlecard without a named rival; ask.
2. **What we know about them, and how.** Their site and pricing page, review themes, what buyers have told us, win/loss notes. Each fact gets a source and a date.
3. **For a live deal:** the buyer's stated problem and goal (from discovery), the stage, who mentioned the rival and their exact words, and what the buyer likes about the rival.
4. **Our proof.** Customer results we are allowed to cite (public) and those that only inform strategy (internal). Read them from the sales-context file when it exists.

**Pick the mode:**

| The user wants | Mode | Output |
|---|---|---|
| A card the team keeps for one rival | Battlecard | `references/battlecard-template.md` filled in |
| Help winning one deal where a rival is present | In-deal play | The five-line play below, plus wording |
| A reply to a buyer who just mentioned a rival | Mention reply | The mention table in section 4 |
| "Their price is half ours, call in an hour" | Live price protocol | Section 5 |
| To take out a tool the buyer already uses | Displacement | Section 6 and `references/incumbent-displacement.md` |
| To learn why we keep losing to one rival | Intel and refresh | Section 7 |

**In-deal play format (verdict first):**
```
Rival: [name]   Stage: [stage]   Entered: [before us | after us | incumbent]
Where they honestly win for this buyer: [one line, or "nothing this buyer has raised"]
The gap: [a need THIS buyer stated] vs [what the rival does there, sourced and dated]
Difference question: "[one honest question that lets the buyer find the gap]"
Proof: [approved customer story or fact, with source] or [MISSING: proof for X]
What loses against them: [the move that has lost before, e.g. matching price on scope we don't share]
Walk away if: [the condition where the rival is the better fit]
Next: [one action with an owner and a date]
```

## The method

### 1. Rules that never bend
- **Never disparage.** The buyer assumes you will talk about them the same way when they are not in the room (Buckley, Sell Better). Concede real strengths out loud.
- **Report, don't attack.** Leese's form: "What I hear is they're strong at [X] and find [Y] harder. That's why teams come to us for [Y]." It concedes a strength and reads as honest.
- **Only differentiators the buyer reacted to.** A difference matters only if it touches something the buyer said they need. Ten differentiators the buyer never asked about are noise, and they make the deal look like a feature contest you can lose on price. Keep a list of what the buyer reacted to and use only that.
- **Every claim about a rival is dated, sourced and checkable.** Write "not listed on their pricing page as of [date]", never "they don't have it". Never state their motives as fact. A claim from a single buyer is "reported", not "confirmed" (see working-rules evidence grades).
- **Never repeat a buyer's claim about a rival as fact.** "They said it's half the price" is a claim about scope you have not seen. Ask what is inside it.
- **Mark internal-only material.** Win rates, roadmap, discount history, honest weaknesses and the "what loses" line are `[INTERNAL]`. They never appear in an email, deck or one-pager a buyer can see or forward.
- **Recommend the rival when they are the better fit.** Say so, and say why. It costs one deal and earns trust and referrals; Saad's practice of pointing bad-fit buyers to better-suited providers is the same move.
- **No false or unprovable claims, ever,** even when asked. If the user wants to say something about a rival that is not true or not provable, refuse that line, say why (trust and legal risk), and offer the honest version. See the claims rules in `references/battlecard-template.md`.
- **No improperly obtained intel.** No posing as a buyer, no using a rival's confidential documents, no pressing a new hire for their old employer's secrets.

### 2. Know which rival you are really facing
There are four, and the play differs:

| Rival | What it really is | The question that matters | Main play |
|---|---|---|---|
| Named vendor | Another product in the same evaluation | Which needs does each fit better? | Battlecard, difference questions, widen the decision |
| Incumbent | A tool they already pay for and know | Is the cost of staying now bigger than the cost of switching? | Displacement (section 6) |
| Build it ourselves | Their team's time and pride | What does the build really cost, and who owns it later? | Leese's build sequence (objection bank 11) |
| Do nothing | The status quo, the most common winner | What does another 6–12 months of this cost? | Cost of inaction (offer-and-icp section 8) |

Finch's point about why "do nothing" and "build" win so often: for a senior buyer, the only thing worse than adopting late is picking the wrong tool. Your job is to make the safe choice visible, not to frighten them.

### 3. Entry order: first or late
**Arriving first.** You can help shape what the buyer judges on. Ask about the needs where you are strongest *as genuine discovery*, and help the buyer write them down as criteria. Do this honestly: a criterion only belongs on the list if the buyer agrees it matters to their goal.

**Arriving late, criteria already set.** Do not fight the list head-on.
1. Ask what they like about the rival so far, and why. Their answer is the bar.
2. Compare the list with the goal they told you. Murray's RFP win came from saying it plainly: you told us the goal is [X], yet everything you've asked us to show is about [Y]; if [Y] is all you need, cheaper vendors will do it well. The buyer re-scoped the demo.
3. If the criteria are wired for the rival and the buyer will not revisit them, disqualify. Murray's lesson from a loss: getting out early would have been the win. Colleagues who have seen many cycles often know the pattern "this rival plus this focus area means we lose"; ask them before investing.

**Buyer leaning to the rival.** Ask what would have to be true for them to choose you, and whether that is realistic. If nothing would change their mind, say thank you, offer to stay in touch, and log the reason.

### 4. When a buyer mentions a competitor
Each kind of mention needs a different move. Find out which it is before answering.

| Mention | What it usually means | Move |
|---|---|---|
| "We're also looking at [X]" | Normal evaluation | Ask what drew them to X and what would make one stand out. Run difference questions. |
| "We already use [X]" (cold) | Reflex | Re-sell the time, not the product: "that's partly why I called; we work with teams who use X". See cold-calling and objection bank 10. |
| "We already use [X]" (in a deal) | Switching looks riskier than the gain | Like-then-change (Miner): "What do you like about it? … What would you change if you could?" Then section 6. |
| "[X] is cheaper" | An anchor, often on different scope | Compare like for like first (section 5). |
| "We love [X]" | Loyalty | Agree it sounds like it works. Ask what part of [area] it does not cover. If none, leave the door open and go. |
| "[X] does [feature] and you don't" | A capability gap, real or not | Answer honestly: yes, planned (with a date you can stand behind), or no. Then ask about the workflow behind the request. |
| "[X] told us you [bad thing]" | A planted doubt | "Thanks for telling me. What exactly did they say?" If true, own it and say what you do about it. If false, show the evidence calmly. Never return fire. |
| "We just signed with [X]" | Decision made | Congratulate them, ask what decided it (log it), and set a reminder well before their renewal. Do not try to unpick a signed contract. |
| A rival you have never heard of | Unknown | Ask what drew them to it. Never invent weaknesses. Research afterwards. |
| Complaints about [X] | Real pain, and a temptation to pile on | Listen and ask what it costs them. Do not pile on; the buyer chose X and pride is involved. |

### 5. Live protocol: "the competitor is half the price"
For the moment a rep has an hour before the call.
1. **Pin it down.** Who said it (champion, CFO, procurement), the exact words, the stage, and what happens next.
2. **Name the two likely readings and the question that separates them.** Different scope ("What does their number include?") or a real value gap ("If we were the same price, which would you choose, and why?" — Hormozi, Saad). Their answer to the second is why the prices differ, or it shows they would not choose you anyway.
3. **Compare like for like.** Lay out what reaching their stated outcome takes. Saad's model: the outcome needs A, B and C; the cheaper bid covers A and C. Offer to match the number by dropping B, and ask whether that still gets them to the outcome. Most buyers then want B. If they do not, the cheaper option may be right for them.
4. **One response the rep can say word for word,** built from the buyer's discovery facts. Example: "That's useful to know. So we compare the same thing, what does their [price] include for [onboarding / support / the integration you mentioned]?"
5. **Proof from approved material only.** No improvised customer numbers.
6. **Never** call their price a trick, imply they cut corners without evidence, or match price on scope you do not share.
7. **Say when it is a real fit gap.** If the buyer needs only what the cheaper product does, say so and qualify out.
8. **Log it** in the intel log (section 7).

Hormozi's price-match position is a useful frame to adapt: you will match any offer that includes the same components; if those components do not matter to the buyer, the other vendor is fairly cheaper because they are not doing them.

### 6. Displacing an incumbent
Short version (details, risk reducers and the switching maths in `references/incumbent-displacement.md`):
- **Timing beats talent.** Push hardest near renewal (start several months before), after a rival price rise or outage, or after a leadership change in the buying seat. Never right after they signed a long contract.
- **Never attack their past choice.** It was probably right at the time. Frame it as their needs having changed since.
- **Neutral words about the incumbent** (Miner): "fairly decent", "not bad". Praise reinforces staying; attack shows bias.
- **Put a yearly cost on the workarounds** they have built around the incumbent's gaps, in their numbers.
- **Shrink the switching risk:** migration help, a parallel run, a scoped first phase, a rollback plan, and a reference customer who made the same move.
- **Find who is hurt by a switch.** The admin who built the current setup is a likely blocker. Give them a role in the new one.

### 7. Intel log and refresh routine
**Log after every call where a rival comes up** (a row in the deal notes or the sales-context Learnings table):

| Date | Deal | Rival | What the buyer said (their words) | Type (price, claim, tactic, complaint, win reason) | Source | Confidence |
|---|---|---|---|---|---|---|

Confidence: confirmed (seen in writing or from two separate buyers), reported (one buyer), assumed. One-source items stay "unverified" on the card.

**Quarterly refresh (and after every loss to that rival):** 30–60 minutes per card.
1. Re-check every dated fact on their public site and pricing page; update or delete.
2. Read the intel log since the last refresh. Anything heard from two or more buyers goes on the card.
3. Count wins and losses against the rival, with the number of deals (write "3 of 5", never a bare percentage). Under about five deals it is a signal to watch, not a finding. Include wins, not only losses.
4. Retire differentiators no buyer has reacted to in the quarter.
5. Write the "what changed" line and the next review date at the top.

### 8. Prepare the team
- One card per main rival, plus one for "do nothing" and one for "build it ourselves".
- Flashcards: Murray suggests two or three ACE questions per main competitor for cold calls (see objection-handling section 4).
- Role-play the three hardest moments: the half-price call, "they told us you…", and the buyer leaning to the rival.

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Listing every way we beat them | Only differentiators the buyer reacted to |
| "They don't have X" | "Not listed on their site as of [date]"; let the buyer check |
| Repeating the buyer's claim about a rival as fact | Ask what is inside it |
| A battlecard line or win rate pasted into a customer email | Mark `[INTERNAL]`; check every customer-facing draft for it |
| Gotcha questions designed to embarrass the rival | Honest difference questions about needs the buyer named |
| Matching price on a smaller rival scope | Compare like for like, then offer to drop scope |
| Fighting an RFP wired for the rival | Challenge the criteria once, then disqualify |
| Attacking the incumbent the buyer chose | Their needs changed; the choice was fine then |
| Fear about the rival's stability or security with no evidence | Say only what you can show; otherwise say nothing |
| A card nobody has updated in a year | Dated facts, quarterly refresh, refresh after each loss |

## Where the experts disagree

**1. Neutral words (Miner) vs. report what you hear (Leese).** Miner keeps the incumbent at "fairly decent" and lets the buyer list the faults. Leese names a strength and a struggle on the rival's behalf. **Default:** use Miner's neutral frame while the buyer is still talking about their current setup (they find the gaps themselves and believe them), and Leese's form only when the buyer asks you directly how you compare. Reason: what the buyer says, they believe; what you say about a rival, they discount.

**2. Price comparison as a value lesson (Hormozi, Saad) vs. walking away (Saad's refer-away).** Both teachers use "same price, who would you pick?". Saad also simply agrees a buyer should go cheaper and points them elsewhere. **Default:** compare scope first; if the buyer truly needs only the smaller scope, recommend the cheaper option. It is honest and, per Saad, the buyers who go elsewhere and get burnt often come back.

## Quality checklist
- [ ] A named rival (or build / do nothing) and the mode are stated.
- [ ] Every fact about the rival has a source and a date; single-source items are marked unverified.
- [ ] "Where they win" is honest and specific.
- [ ] Differentiators used are only those the buyer reacted to, each with proof or `[MISSING: proof]`.
- [ ] Difference questions are genuine questions about needs the buyer named, not gotchas.
- [ ] No disparaging, unprovable or false claim; no motive stated as fact.
- [ ] Internal-only lines are marked and absent from anything customer-facing.
- [ ] A walk-away condition is included.
- [ ] Win/loss counts show the number of deals.
- [ ] The output ends with one next step and a refresh date for cards.

## References
- `references/battlecard-template.md` — the battlecard skeleton, field-by-field rules, honest difference questions, cards for "do nothing" and "build it ourselves", and the claims rules (with legal sources).
- `references/incumbent-displacement.md` — timing, discovery questions for a displacement, switching maths, risk reducers, handling the internal loyalist.
- `references/worked-example.md` — a filled battlecard and in-deal play for an invented scheduling SaaS against an invented rival.

## Related playbooks
- `objection-handling`: when the competitor mention is one objection among others, or for the bank entries on "someone is cheaper" (3), "we use [X]" (10) and "we'll build it" (11).
- `offer-and-icp`: when you keep losing to the same rival and the fix is the offer, pricing unit or target segment (sections 8–9).
- `discovery`: to ask difference questions early and record what the buyer reacted to.
- `closing`: when the rival forces a price or terms negotiation (trade, don't give).
- `deal-review`: to judge whether a competitive deal is still worth the effort.

## Learned from
Scott Leese (report what you hear, the build sequence); James Buckley and Sell Better (never run down competitors; renewal timing from tech-detection, via Michael); Jeremy Miner (neutral incumbent frames, like-then-change); Alex Hormozi (same-price question, preference questions, price matching); Saad Khaja (scope comparison, referring away); Connor Murray and Eric Finch, Tech Sales With Higher Levels (RFP wins and losses, why "do nothing" wins, competitor ACE questions). Battlecard structure, mention types and the refresh routine are general industry practice, written in our own words.
