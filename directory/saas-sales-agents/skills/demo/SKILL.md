---
name: demo
description: 'Use whenever the user prepares, runs or reviews a product demo or sales presentation for a B2B or SaaS buyer: what to show, the talk track, demoing to executives, committees or technical buyers, questions or security concerns raised mid-demo, a demo requested before any discovery, trials, or scoring a demo. Builds the demo from the buyer''s problems, not a product tour. For pricing and proposals, see closing; for the discovery call itself, see discovery.'
---

# Demo and presentation

A demo is the prescription after the diagnosis: show, in the buyer's terms, that the problems they named go away, and earn the next step. Not a feature tour. Some advice is implied from discovery and closing material and marked "implied".

Before starting: read .agents/sales-context.md if it exists, and follow ${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## Inputs and output
Collect (ask for up to three missing, then assume and label): discovery output (problems in their words, cost, desired state, priorities, who decides; none → say the demo is premature, offer a `discovery` plan or a short discovery block first); audience (titles, what each is measured on, champion, sceptic); format and length; capabilities and truthful customer stories that map to the problems; the next step wanted.
Output: **demo plan** (template below), **talk track** (opening, segments, close), **next-step script** (calendar ask + follow-up email bullets). Scoring: section 9. Example: `references/worked-example.md`.

## 1. Rules that decide the demo
- **No demo before discovery** (Saad: no pitch until gates pass). A few questions first make the buyer watch with their own problems in mind.
- **Two features, not 47** (Leese): only what maps to what they said; a confused mind does not act.
- **Result, not process:** show the day after the problem is gone (Elliott: the beach, not the airport queue); never open with "first you create an account" (Finch).
- **Proof beats claims** (Hormozi; Saad: non-converting meetings usually lack proof; Elliott: customers' words sell better than yours).
- **Say less:** Hormozi keeps a one-call pitch under two minutes and finds cutting 50–75% of script words usually raises sales; Saad: no monologue over 30 seconds without a question.
- **The product never sells itself** (Leese).

## 2. Recap before showing anything
(Implied by Hormozi's recap-and-label, Elliott's "remember to remember".) "Last time you told me [problem 1 + their number], [2], [3]. You said [priority] matters most because [reason]. Still right, or has anything changed?" → "I'll show those three in that order, then questions and next steps. Anything to add?" New people: ask each "What would make this hour worth it for you?"

## 3. Each segment (Hormozi's pitch unit, max three)
1. Their problem in their words → 2. the feature that solves it, briefly → 3. assurance: a customer with the same problem, or authority passed to the delivery person → 4. benefit in their working life → 5. confirm: "Would that help with [problem]?" After the third confirm, go to next steps.

Strong false market belief (Saad): belief-breaking question ("How long do you think [result] takes with [usual approach]?") → what you see instead + "I know that sounds hard to believe. Can I show you?" with real evidence (never break a belief without proof) → named method → process (week one, month one, month three; walk long roadmaps month by month) → stop talking. Buying questions mean discovery worked; objections mean it or the method was weak.
Old way vs new way (Hormozi). New category: make it feel familiar first (Thompson's MAYA); too novel reads as risky.

## 4. Stories as proof
One or two per common problem (Elliott: don't just tell it, sell it): who they were, the problem in your buyer's words, what changed, result with a number, what the customer said. Vary industry, size, cycle (Hormozi). Show third-party words, not paraphrase (Saad). Never invent or embellish; no story → say so, offer a reference call or scoped test.

## 5. Executives and committees
- Each level in its terms (Finch): engineer how it works, director throughput, VP/C-suite ROI, risk, strategy. A technical CTO still wants "why I'll be glad I bought this a year from now".
- Frame against the boss's own boss's priority (Fisher).
- Executive opening: "These are the three challenges we heard from your team. How does that compare with your view?" Never make them repeat discovery.
- Symptom → impact: hours down × revenue per hour × customers affected.
- Keep people below informed (Finch). Someone looks away: "[Name], you looked unsure there. What's on your mind?" (Miner).
- RFP script not matching their stated priorities: say so, propose a change (Murray's team did and won).

## 6. Questions during the demo
- Brief answer, tie back: "Is that related to [named problem]?" (implied, Saad). New problem → "What's behind the question?" (Miner).
- Price: give the range calmly if you can size it, else "I'll cover that at the end once we know which pieces you need." Over-explaining price loses status (Finch).
- Competitors: "I hear they're strong at [X]; people who come to us usually need [Y]" (Leese). Never run them down.
- Can't answer: say so, note it, give a date; a kept small promise builds trust (Hormozi).
- Off-track: "Before we go there, can I show the piece that relates to [priority]?" (Saad).
- **Technical/security buyers** (common SaaS practice, not from the notes): ask beforehand what they need to see; give them a segment or separate sales-engineer session. State only confirmed certifications, SLAs, integrations; else "I'll confirm in writing by [date]". Ask early who runs security/legal review and start it alongside the evaluation; started after the verbal yes it often pushes the close by weeks. Objections: `objection-handling`.

## 7. Ending with a next step
Most demos fail at the end (implied, Murray "no ask, zero chance", Martell BAMFAM).
1. Fit, not feelings: "You said [priority] mattered most. Does what I showed map to that?" (Finch).
2. Commitment: "Do you feel this could solve [problem]?" → "Why?"; a "yes, but" surfaces the objection now (Miner).
3. Optional scale: "1 to 10?" → "Why not lower?" → "What would make it a 10?" (Saad, credited to Hormozi).
4. Logistics, this-or-that: "The usual next step is [..] with [people]. [Day] or [day]?" (Martell, Elliott). Book it on the call, ask them to accept now, add deciders.
5. No-show line: "If anything comes up, could you message me beforehand so I can give the slot to someone else?" (Martell).
6. Invite agenda in their words (Murray): introductions; current approach to [area] with the named issue; how you handle it for their industry; next steps.
Pricing, proposal, decision → `closing`.

## 8. Trials, pre-call video, logistics
- **Trials:** never unscoped; agree test, success criteria, end date, and get the manager on a call first (Finch: trials fade after a week or build what a director won't approve). One use case, measurable, one to two months max for AI products (Finch's "AI purgatory"). A cheap PLG card trial is lead capture. Enterprise: nobody senior can verify it → Finch declines.
- **Pre-call video (Hormozi):** promise → pain → proof (several customers) → plan → old vs new way → top objections (belief → why wrong → truth → proof) → small ask. B2B: before call one, before the proposal, for the absent signer.
- **Logistics:** proof tabs open, light in front (Saad); rehearse the first two minutes; check policy before giving customer material to AI (Finch, Murray).

## 9. Scoring a demo (each phase 0 / 2 / 4)
| Phase | 0 | 2 | 4 |
|---|---|---|---|
| Recap and agenda | Opens with product/company | Recap in seller's words or unchecked | Their words and numbers, "anything changed?", agenda agreed |
| Focus | Feature tour | Some segments tied to problems | 2–3 segments, each opened with a named problem |
| Proof | Claims only | Generic or unattributed | True, attributed, matched story |
| Audience | One pitch for all; sceptic ignored | Some translation, hesitation unasked | Each attendee's terms; hesitant person asked kindly |
| Questions and control | Monologues, dodges | Not tied back; 30s+ unchecked | Short, tied back, confirm per segment, unknowns dated |
| Close | "Was that helpful?" / "I'll send the deck" | Discussed not booked, or no deciders | Fit check, commitment, dated next step accepted on the call |

Quote behind every score above 0; absent phases N/A; a false claim, invented result or pressure is reported above the total, never averaged away; a booked meeting alone does not earn a 4. Total /24 plus the two most useful changes as rewritten lines. Full debrief: `call-debrief`.

## Demo plan template
```
DEMO PLAN: [Company] / [date, length] / [format]
Attendees: [name, title, measured on, champion/neutral/sceptic]
Goal: [next step wanted]
Recap (their words): [problem 1 + number], [2], [3]; priority: [..]
Segments (max 3): Problem | Show | Story | Benefit line | Confirm question
Per-level value: engineer / manager / exec
Questions to ask during: [2-3]
Expected objections -> discovery fact that answers each
Close: fit check -> commitment -> next step [A] or [B]; invite agenda
Risks: [missing decider, untested claim, competitor strength]
```

## Where the experts disagree
| Question | Positions | Default |
|---|---|---|
| Demo on call one? | Finch: six-minute mini-demo of 1–3 things. Saad: no pitch before gates. Miner: keep discovering. | Mini-demo only if a clear priority surfaced |
| Pitch length | Hormozi: under two minutes (one-call). Enterprise runs longer. | Few-minute segments, a question after each |
| Closing | Martell, Elliott: assumptive this-or-that. Miner: earlier questions decide. | Assumptive for mechanics; discovery for the decision |
| Who presents | Hormozi: pass authority to delivery. | AE runs it; sales engineer for technical parts (Finch) |

## Quality checklist
- [ ] Max three segments, each a named problem in their words, confirm after each; a true story or the gap flagged
- [ ] Per-level value; close has fit check, commitment, dated next step; trial has criteria, end date, sponsor
- [ ] No invented numbers, unkeepable promise, competitor bashing, or unconfirmed security/integration claim
- [ ] Advice suiting only one-call, high-ticket or B2C selling is flagged
- [ ] Demo scores cite a quote per phase

## Related playbooks
`discovery` (no discovery yet, new problems), `objection-handling` (incl. security, integration), `closing` (pricing, proposal, decision), `call-debrief` (debrief, recap email), `competitive-selling` (named rival, bake-off).

## Learned from
Scott Leese, Andy Elliott, Eric Finch and Connor Murray (Tech Sales With Higher Levels), Alex Hormozi (Acquisition.com), Saad Khaja (saadsells), Jeremy Miner (NEPQ), Dan Martell, Erik Fisher, Vanessa Van Edwards (analysing Mark Cuban's pitch), Derek Thompson (MAYA).
