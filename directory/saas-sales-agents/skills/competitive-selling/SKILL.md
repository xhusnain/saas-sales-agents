---
name: competitive-selling
description: 'Use whenever a competitor, incumbent tool, in-house build or ''do nothing'' comes up in a B2B or SaaS deal: battlecards, ''they''re cheaper'', ''we already use X'', ''we heard bad things about you'', ''how do we beat X'', displacing an incumbent at renewal, or tracking competitor intel. Keeps every claim honest and sourced. Use it even when the competitor is mentioned in passing. For a non-competitive objection, see objection-handling.'
argument-hint: "<competitor name, deal notes or the buyer's words>"
---

# Competitive selling

Most B2B deals have a rival, named or not: a vendor, the incumbent, an internal build, or no change. This skill gives a **battlecard**, an **in-deal play** for one opportunity, and **wording** for when a buyer mentions a rival. Core idea: win by helping the buyer see a real difference that matters to *them*, never by running the other side down.

Before starting: read .agents/sales-context.md if it exists, and follow ${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## Inputs and mode
Ask once, only for what is missing: **which rival** (never draft a card without one); **what we know and how** (site, pricing page, reviews, buyers, win/loss; sourced and dated); **live deal:** buyer's problem and goal, stage, who mentioned the rival and exact words, what they like about it; **our proof**, public vs internal-only.

| User wants | Mode | Output |
|---|---|---|
| A card for one rival | Battlecard | `references/battlecard-template.md` |
| To win one deal | In-deal play | Play below + wording |
| Reply to a mention | Mention reply | Section 4 |
| "Their price is half ours, call in an hour" | Live price protocol | Section 5 |
| Take out an incumbent | Displacement | Section 6 |
| Why we keep losing to one rival | Intel and refresh | Section 7 |

```
Rival: [name]   Stage: [stage]   Entered: [before us | after us | incumbent]
Where they honestly win for this buyer: [one line, or "nothing this buyer has raised"]
The gap: [a need THIS buyer stated] vs [what the rival does there, sourced and dated]
Difference question: "[one honest question that lets the buyer find the gap]"
Proof: [approved story or fact, with source] or [MISSING: proof for X]
What loses against them: [e.g. matching price on scope we don't share]
Walk away if: [condition where the rival is the better fit]
Next: [one action, owner, date]
```

## 1. Rules that never bend
- **Never disparage** (buyers assume you'll talk about them that way too: Buckley, Sell Better); concede real strengths.
- **Report, don't attack** (Leese): "What I hear is they're strong at [X] and find [Y] harder. That's why teams come to us for [Y]."
- **Only differentiators the buyer reacted to;** others make a feature contest you can lose on price.
- **Every rival claim dated, sourced, checkable:** "not listed on their pricing page as of [date]", never "they don't have it". No motives as fact. One buyer = "reported". Never repeat a buyer's claim about a rival as fact; ask what is inside it.
- **Mark `[INTERNAL]`:** win rates, roadmap, discount history, honest weaknesses, "what loses". Never in anything a buyer can see or forward.
- **Recommend the rival when they fit better**, and say why (Saad points bad-fit buyers to better-suited providers).
- **No false or unprovable claims, even when asked.** Refuse the line, say why (trust, legal risk), offer the honest version (claims rules in the template file).
- **No improper intel:** no posing as a buyer, no rival confidential documents, no new hires' old secrets.

## 2. Which rival you face
| Rival | Question that matters | Main play |
|---|---|---|
| Named vendor | Which needs does each fit better? | Battlecard, difference questions, widen the decision |
| Incumbent | Is staying now costlier than switching? | Displacement (section 6) |
| Build it ourselves | What does the build really cost, who owns it later? | Leese's build sequence (template file; `objection-handling`) |
| Do nothing (most common winner) | What do another 6–12 months cost? | Cost of inaction (`offer-and-icp`) |

Finch: to a senior buyer, worse than adopting late is picking wrong. Make the safe choice visible.

## 3. Entry order
- **First in:** ask about needs where you are strongest *as genuine discovery*; help the buyer write criteria only if they agree each matters to their goal.
- **Late, criteria set:** (1) ask what they like about the rival and why: that is the bar; (2) compare the list with their goal; Murray won an RFP saying: the goal is [X], yet everything you've asked us to show is [Y]; if [Y] is all you need, cheaper vendors will do it well; (3) wired for the rival and won't revisit: disqualify (Murray: getting out early would have been the win).
- **Leaning to the rival:** "What would have to be true to choose us?" Nothing → thank them, stay in touch, log why.

## 4. When a buyer mentions a competitor
| Mention | Move |
|---|---|
| "Also looking at [X]" | What drew them; what would make one stand out; difference questions |
| "We use [X]" (cold) | "That's partly why I called; we work with teams who use X" (`cold-calling`) |
| "We use [X]" (deal) | Miner: "What do you like about it? … What would you change?" → section 6 |
| "[X] is cheaper" | Section 5 |
| "We love [X]" | Agree; what part of [area] doesn't it cover? None → door open, go |
| "[X] has [feature], you don't" | Yes / planned (a date you can stand behind) / no; ask the workflow behind it |
| "[X] told us you…" | "What exactly did they say?" True → own it; false → evidence, calmly; never return fire |
| "Just signed with [X]" | Congratulate, ask why, log, reminder before renewal |
| Unknown rival | Ask what drew them; never invent weaknesses |
| Complaints about [X] | Ask what it costs; don't pile on (pride) |

## 5. Live protocol: "competitor is half the price"
1. **Pin it down:** who said it, exact words, stage, what's next.
2. **Two readings, one separating question each:** different scope ("What does their number include?") or real value gap ("If we were the same price, which would you choose, and why?", Hormozi, Saad).
3. **Like for like** (Saad): outcome needs A, B, C; cheaper bid covers A and C. Offer to match by dropping B; does that still reach the outcome? Most want B; if not, cheaper may be right.
4. **One word-for-word line** from discovery facts: "So we compare the same thing, what does their [price] include for [onboarding / support / the integration you mentioned]?"
5. **Approved proof only.**
6. **Never** call their price a trick or match price on scope you don't share. Hormozi: match any offer with the same components; if those don't matter, the other is fairly cheaper.
7. **Fit gap?** Qualify out. 8. **Log it.**

## 6. Displacing an incumbent
Most incumbent buyers are neither happy nor unhappy, just stuck (Hormozi). Find whether staying costs more than moving; if so, make moving feel safe.
- **Timing:** months before renewal (time to evaluate before the notice date); a rival price rise; an outage (listen, don't pile on); a new leader in the buying seat; merger or growth step. Never right after a multi-year signing. Renewal dates: ask; for prospecting, Sell Better's Michael estimates from when the tool first appeared in tech-detection data, assuming annual terms; timing only, never presented as inside knowledge.
- **Discovery**, incumbent kept neutral ("fairly decent", Miner): why it was right then → what to keep (must-match list) → like, then change → workarounds (each a cost) → trigger ("why now?"; none usually means no deal) → who built it, who feels a change → who decides renewal, when. "Everything's fine": "Sounds like it's pretty much perfect, then" (Miner); still fine → leave.
- **Switching maths** (buyer's figures; others `[ASSUMED]`): A = yearly cost of staying (workaround hours × loaded hourly cost × weeks + errors/lost revenue + gap-filling tools). B = one-off switch cost (migration/setup + people × hours × cost to learn + parallel-run weeks × cost). C = yearly price difference (ours − theirs). Break-even = B ÷ (A − C) years, only if A > C. If A < C, switching may not pay: say so.
- **Risk reducers** (only what you can deliver): migration plan with dates and test import; first phase on one team/site with a measure and end date; must-match list shown working; parallel run, written rollback; pilot or exit clause you're authorised to give; a real reference who made the same move; start aligned to renewal.
- **Never attack their past choice**; needs changed. The **loyalist** who built the setup blocks from rooms you're not in: give them a role, meet early.
- **Cold calls:** agree, re-sell the meeting, then one question about where teams fall back on manual work (Murray); not "open to switching?".
- **Stop when** it covers their needs and the gap doesn't pay back, they just renewed for years, or the decider won't meet you.

## 7. Intel log and refresh
After every call a rival comes up, log: date, deal, rival, buyer's words, type (price, claim, tactic, complaint, win reason), source, confidence: confirmed (in writing or two buyers), reported (one), assumed. Single-source stays "unverified" on the card.
**Refresh quarterly and after every loss** (30–60 min): re-check dated facts; add items heard from 2+ buyers; count "3 of 5" (never a bare percentage; under ~5 deals is a signal; include wins); retire differentiators nobody reacted to; write "what changed" and next review date.
**Team prep:** two or three ACE questions per main rival for cold calls (Murray); role-play the half-price call, "they told us you…", and the buyer leaning to the rival.

## Where the experts disagree
- **Miner's neutral words vs Leese's report-what-you-hear.** Default: Miner's frame while the buyer describes their setup (they believe gaps they find); Leese's only when asked how you compare.
- **Price as value lesson (Hormozi, Saad) vs referring away (Saad).** Default: compare scope first; if they need only the smaller scope, recommend the cheaper option (Saad: burnt buyers often come back).

## Quality checklist
- [ ] Named rival and mode stated; every rival fact sourced and dated, single-source marked unverified
- [ ] "Where they win" honest; only differentiators the buyer reacted to, each with proof or `[MISSING: proof]`
- [ ] Difference questions genuine; no disparaging, unprovable or false claim, no motive as fact
- [ ] `[INTERNAL]` lines absent from customer-facing text; walk-away condition; win/loss as deal counts
- [ ] One next step; a refresh date on cards

## Reference
- `references/battlecard-template.md`: card skeleton, field rules, difference questions, "do nothing" and "build" cards, claims rules with legal sources.

## Related playbooks
`objection-handling` (cheaper, "we use X", build), `offer-and-icp` (repeated losses: fix offer or segment), `discovery`, `closing` (trade, don't give), `deal-review`.

## Learned from
Scott Leese (report what you hear, the build sequence); James Buckley and Sell Better (never run down competitors; renewal timing from tech-detection, via Michael); Jeremy Miner (neutral incumbent frames, like-then-change); Alex Hormozi (same-price question, preference questions, price matching); Saad Khaja (scope comparison, referring away); Connor Murray and Eric Finch, Tech Sales With Higher Levels (RFP wins and losses, why "do nothing" wins, competitor ACE questions). Card structure, mention types, refresh: general practice.
