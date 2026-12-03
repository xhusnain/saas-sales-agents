# Battlecard template

Read this when building or refreshing a card for one rival. One card per main rival, plus a card for "do nothing" and one for "build it ourselves". Keep each card to about one page; link to longer research rather than pasting it.

Save cards as markdown files the team keeps (for example `battlecards/<rival>.md`), with the dates at the top. A card is a living document: if the "last verified" date is older than a quarter, treat every fact on it as unverified.

---

## 1. The skeleton

```markdown
# Battlecard: [Rival]                                   [INTERNAL]
Last verified: [YYYY-MM-DD]   Next review: [YYYY-MM-DD]   Owner: [name]
What changed since last version: [one line]

## Snapshot
- What they sell, in one sentence (their words, from [source, date]):
- Who they sell to best:
- How they usually enter our deals: [inbound / incumbent / brought by a consultant / bundled with X]
- Pricing model (public facts only, dated): [per seat / per location / usage]; [list price if published, date]

## Where they honestly win
- [Strength] — why buyers like it, in buyers' words: "[quote]" ([source, date])
- When they are the better fit for a buyer: [conditions]. If a buyer matches this, say so.

## Where we win, and for whom
| Our difference | Matters to buyers who… | Proof (public / internal) | Evidence grade |
|---|---|---|---|
| [difference] | [stated need] | [customer story or fact, source] | confirmed / hypothesis |

Without win/loss evidence, label rows "hypothesis" and name what would confirm them.

## Honest difference questions (ask early, in discovery)
| Question | The buyer need it tests | What a "yes, that matters" tells us |
|---|---|---|

## What they say about us, and the facts
| Their claim (as reported, by whom, date) | The facts | What we say if asked |
|---|---|---|

## Questions they may plant about us
| Question the buyer may arrive with | Honest answer | Proof |
|---|---|---|

## Price conversations
- Typical gap vs us, and why (scope differences):
- Like-for-like comparison: [components we include that their entry price does not, per their public page, date]
- What never to do: match price on scope we don't share.

## Win / loss record                                     [INTERNAL]
- Wins: [n] of [n] decided deals since [date]. Common win reason: [ ] (n = )
- Losses: [n]. Common loss reason: [ ] (n = )
- We tend to win when: [ ]   We tend to lose when: [ ]
- What has lost against them before: [ ]

## Play by stage
- They demoed first:
- We demoed first:
- Buyer leaning to them:
- They are the incumbent: see incumbent-displacement.md

## Walk away when
- [conditions where they are the better fit or the deal is wired for them]

## Do not say
- [disparaging lines, unprovable claims, anything about their finances, security or staff without public evidence]

## Sources
- [URL or document, date checked]
```

---

## 2. Field rules

| Field | Rule |
|---|---|
| Any fact about the rival | Source and date. Public sources only: their site, pricing page, docs, public reviews, buyers who told us directly. |
| "They don't have X" | Write "not listed on their site / docs as of [date]". Products change; buyers check. |
| Buyer quotes | Verbatim only, with who, role, account and date. A paraphrase is context, not a quote. |
| Win rates | Always "x of n deals". Under about five deals: "signal, not finding". Count wins against the rival too, not just losses. |
| Their motives | Never as fact ("they're dumping price to buy share"). Write what you can observe. |
| Strengths | At least two real ones. A card with no rival strengths is not believed by reps or buyers. |
| Customer-facing use | Only the "what we say" columns and approved proof may be used with buyers. Everything else is `[INTERNAL]`. |

---

## 3. Honest difference questions

A difference question is a genuine discovery question about a need the buyer has, asked early, whose honest answer shows where options differ. The buyer is better off for having thought about it, whichever vendor they pick.

**Test before using one:**
1. Would the buyer benefit from answering it even if they chose the rival? If not, drop it.
2. Is it about the buyer's need, not the rival's flaw? It must not name the rival.
3. Would you be comfortable if the buyer later learned why you asked? If not, drop it.

**Good shapes** (fill from your product and the buyer's situation):
- Time to value: "When would you need the first [team] fully live, and what happens if it slips a month?"
- Total cost: "When you compare options, will you include [setup / add-ons / support tiers], or the licence alone?"
- Support: "When something breaks at [busy time], how fast do you need a person, not a ticket?"
- A specific workflow: "Walk me through how [the step they described] works on a bad day."
- Ownership: "Who looks after this once it's set up, and how much of their week can it take?"

Hormozi's preference questions work the same way: ask whether each component the cheaper option leaves out matters to the buyer, each tied to risk, speed or ease. Each "yes" becomes a line in your offer: "since you said [X] matters, we include [Y]".

**Not allowed:** questions built to make the buyer distrust a rival without evidence, questions that imply a flaw you cannot show, and questions you would not want the buyer to know the reason for.

---

## 4. The "do nothing" card

```markdown
# Battlecard: Do nothing / stay as we are               [INTERNAL]
Why it wins: no budget fight, no risk of picking wrong, no change for the team.
Signs it is winning: "not a priority", "next quarter", agreement on value but no date.
The cost of staying (in the buyer's numbers): [now] / [in 6–12 months] / [who feels it]
Questions: "What happens if this is still the same in a year?" "Who notices first?"
Lower the cost of starting: [smallest first scope, pilot with an end date, phased start]
Walk away when: the problem honestly does not rank this year. Set a recontact date.
```
See offer-and-icp section 8 for the positioning, and objection-handling bank 9 and 13 for wording.

## 5. The "build it ourselves" card

```markdown
# Battlecard: Internal build                            [INTERNAL]
Why it wins: control, pride, an engineer who wants the project, no vendor risk.
Questions (Leese's sequence): what have you tried before / how will [builder] know what to do /
  how will you support them / what isn't getting done meanwhile, and what does that cost?
Hidden costs to ask about (not assert): maintenance, on-call, security reviews, the builder leaving.
Sell the missing piece (Saad): compliment the team; offer what complements them.
Walk away when: building it is core to their product or a real advantage for them.
```
Wording: objection-handling bank 11.

---

## 6. Claims rules (what we must never say)

These apply to the card, to calls and to anything written.

- **No false or misleading statement about a rival,** even in passing, even when a user asks for it. Offer the honest version instead.
- **No claim you cannot show.** "Faster", "cheaper", "more secure" need evidence a buyer could check, with the basis stated ("on [measure], in [test], as of [date]").
- **No statements about a rival's finances, security incidents, legal troubles or staff** unless public, sourced, relevant to the buyer's decision, and stated neutrally.
- **No absolutes** ("the only", "never fails") without proof.
- **Escalate before sending** anything that compares named rivals in writing, promises a price match, or mentions security certifications: confirm with whoever owns legal, pricing or security.

**Why this is also a legal matter.** In the US, the FTC's policy on comparative advertising allows naming competitors and even disparaging comparisons, but only when they are truthful and not deceptive (16 CFR 14.15). In the EU, the comparative advertising directive allows comparisons only when a set of conditions are all met, including that the comparison is not misleading and does not discredit or denigrate a competitor (Directive 2006/114/EC, Article 4). Sales emails and decks can count as advertising. Not legal advice; check your own counsel.

---

## Sources (checked 2026-12-03)
- FTC, Statement of Policy Regarding Comparative Advertising: https://www.ftc.gov/legal-library/browse/policy-statements/statement-policy-regarding-comparative-advertising
- 16 CFR 14.15 (Cornell LII copy): https://www.law.cornell.edu/cfr/text/16/14.15
- Directive 2006/114/EC on misleading and comparative advertising (EUR-Lex): https://eur-lex.europa.eu/eli/dir/2006/114/oj
- Directive 2006/114/EC, Article 4 (legislation.gov.uk copy): https://legislation.gov.uk/eudr/2006/114/article/4
