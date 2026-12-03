---
name: demo
description: 'Use whenever the user prepares, runs or reviews a product demo or sales presentation for a B2B or SaaS buyer: what to show, the talk track, demoing to executives, committees or technical buyers, questions or security concerns raised mid-demo, a demo requested before any discovery, trials, or scoring a demo. Builds the demo from the buyer''s problems, not a product tour. For pricing and proposals, see closing; for the discovery call itself, see discovery.'
---

# Demo and presentation

A demo is the prescription after the diagnosis. Its job is to show the buyer, in their own terms, that the problems they named in discovery go away, and to earn the next step. It is not a feature tour. The source notes say much less about demos than about discovery and closing, so this skill combines the direct demo advice with what the discovery and closing material implies (marked "implied" where that is the case).

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

Inputs to collect (ask for up to three missing ones, then assume and label):
1. Discovery output: problems in the buyer's words, cost, desired state, priorities, who decides. If there is none, say the demo is premature and offer a discovery plan (see the `discovery` skill) or a short discovery block at the start of the demo.
2. Audience: names, titles, what each is measured on, who is the champion, who is sceptical.
3. Format and length: first-call mini-demo, dedicated demo, executive briefing, committee or RFP demo, recorded pre-call video.
4. Product capabilities that map to the problems, and the customer stories you can tell truthfully.
5. The next step you want (deeper technical session, scoped trial, proposal review, decision call).

Output, in this order:
1. **Demo plan** (template below): agenda, the problems-to-features map, stories, questions to ask during, risks.
2. **Talk track** for the opening, each segment, and the close.
3. **Next-step script**, including the calendar ask and the follow-up email bullets.

If the user asks to **score a demo** they ran, use section 11. A full worked example (discovery summary in, demo plan out) is in `references/worked-example.md`.

## The method

### 1. Rules that decide the demo
- **No demo before discovery.** Saad will not pitch until the qualification gates are passed; an AI voice-bot seller who opened with the demo lost the room. Asking a few questions first ("how many calls a day do you get? who follows up? how many times?") leaves the buyer watching the demo with their own unanswered problems in mind.
- **Show two features, not 47** (Leese). Show only what maps to what they said matters. A confused mind does not act.
- **Sell the result, not the process.** Elliott's contrast: describe the airport queue and the trip sounds awful; describe the beach and it sells. For software: show the working day after the problem is gone, not the setup steps. Never open with "first you create an account" (Finch).
- **Proof beats claims.** Hormozi calls proof the strongest persuader; Saad says meetings that do not convert usually lack it; Elliott says what customers say sells better than what you say.
- **Say less.** Hormozi keeps the pitch under two minutes on a one-call sale and says cutting 50–75% of script words usually raises sales. Saad: no monologue over 30 seconds without a question.
- **The product never sells itself** (Leese). The stories, the listening and the argument do.

### 2. Recap before you show anything
Open the demo with the diagnosis the buyer agreed to (implied by Hormozi's recap-and-label step and Elliott's "remember to remember"):
"Last time you told me three things: [problem 1 with their number], [problem 2], and [problem 3]. You said [priority one] matters most because [their reason]. Is that still right, or has anything changed?"
Then an agenda with a check: "I'll show you how we handle those three, in that order, and leave time for questions and next steps. Anything you'd add?"

If new people are in the room, ask each one a single question before you start: "What would make this hour worth it for you?" (implied by Finch's per-level value and Fisher's buying-committee mapping).

### 3. Build each segment the same way
Hormozi's pitch unit, repeated once per problem (rule of three):
1. **Their problem, their words:** "For the [no-show] issue you mentioned…"
2. **The specific feature or step that solves it.** Show it, briefly.
3. **Assurance:** who stands behind it, or a customer who had the same problem. Hormozi passes authority to the delivery person ("our implementation lead built this for [similar customer]"), which also sets up onboarding.
4. **The benefit in their working life:** "so your front desk stops [the thing they hate]".
5. **Confirm:** "Would that help with [problem]?" After the third confirmation, move to next steps.

Alternative order for a market with a strong false belief (Saad): belief-breaking question → proof → method → process.
1. Ask about a belief the market holds: "How long do you think it takes to [get result] with [usual approach]?"
2. State what you see instead, then at once: "I know that sounds hard to believe. Can I show you?" Show real evidence (real accounts, dates, numbers). Never break a belief without proof.
3. **Method:** the named way you get the result.
4. **Process:** what happens in week one, month one, month three. For results that take months, walk the roadmap month by month so the delay is expected, not a surprise (Saad).
5. Stop talking. If discovery was right, the buyer asks buying questions ("how much?", "how would we start?"). If they raise objections instead, the discovery or the method was weak.

Old way versus new way (Hormozi): how most teams do it, how you do it, why yours works. For a new category, attach it to something familiar first (Thompson's MAYA rule: to sell something new, make it feel familiar; to sell something familiar, give it one surprising angle). Too novel reads as risky.

### 4. Stories as proof
- Keep one or two customer stories per common problem, told well (Elliott: don't just tell it, sell it).
- Structure: who they were (so the buyer sees "someone like me"), the problem in the same words your buyer used, what changed, the result with a number, what the customer said.
- Vary the stories by buyer type (Hormozi's proof rule: different industries, sizes, cycle lengths, so each viewer finds one like them).
- Third-party words beat your words: show the testimonial, case study or reference call, not a paraphrase (Saad).
- Never invent or embellish a result. If you have no story for a problem, say so and offer a reference call or a scoped test instead.

### 5. Presenting to executives and committees
- **Speak to each level in its own terms** (Finch). The engineer cares about how it works; the director about the team's throughput; the VP and C-suite about ROI, risk and strategy. A technical CTO with a $40M budget still wants "why I'll be glad I bought this a year from now", not a syntax walkthrough.
- **Map to what the boss cares about.** Executives protect themselves first by delivering their own boss's priority (Fisher). Frame the outcome against that priority.
- **Executive opening:** "We've spent [time] with your team. These are the three challenges we heard. How does that compare with your view?" Never ask an executive to repeat basic discovery.
- **Translate symptoms to business impact:** "the database fails every three days" → hours down × revenue per hour × customers affected.
- **Keep the people below informed** so they do not feel bypassed (Finch).
- **Watch the room.** If someone crosses their arms or looks away on a slide, stop and ask that person, with concern rather than challenge: "[Name], you looked unsure there. What's on your mind?" (Miner).
- **RFP demo scripts:** if the requested script does not match the priorities they told you, say so and propose changing it. Murray's team did this and won; he says he would have withdrawn if the buyer had refused.

### 6. Handling questions during the demo
- Answer briefly, then tie back: "Good question. Short answer: [answer]. Is that related to [problem they named]?" (implied by Saad's "end on a question").
- If the question opens a new problem, treat it as discovery: "What's behind the question?" (Miner) before answering.
- Price question mid-demo: give the range calmly if you have enough to size it; otherwise "I'll cover that at the end once we know which pieces you need. Is that OK?" Do not over-explain; over-explaining price loses status (Finch).
- Competitor comparisons: never run them down. "What I hear is they're strong at [X]; people who come to us usually need [Y]" (Leese).
- Questions you cannot answer: say so, write it down, give a date for the answer. A kept small promise builds trust (Hormozi's trust definition: rely on your word, reality does not punish them).
- Rambling or off-track: "That's useful. Before we go there, can I show you the one piece that relates to [priority]?" (Saad).

**Technical buyers and security review.** Common practice in B2B SaaS, not from our expert notes:
- When an engineer, architect or security lead attends, ask before the demo what they need to see to be comfortable (integration, data flow, permissions, hosting). Give them their own segment or a separate technical session with a sales engineer; do not let one deep question take over the business audience's hour.
- Security questions (certifications, data residency, SSO, penetration tests, the questionnaire) are answered only with facts the user has confirmed. Never state a certification, SLA or integration that is not confirmed in the sales context; say "I'll confirm that in writing by [date]" instead.
- Ask early who runs security and legal review and how long it takes, and start it alongside the evaluation rather than after it. A security review started only after the verbal yes often pushes the close date by weeks.
- For how to answer security, technical-fit and "we'd need to build an integration" objections, see the `objection-handling` skill.

### 7. Ending with a next step
Most demos fail at the end, not the middle (implied by Murray's "no ask, zero chance" and Martell's BAMFAM). For pricing, proposals and the decision itself, hand over to the `closing` skill; for objections raised here, the `objection-handling` skill.
1. **Check fit, not feelings.** Not "was that valuable?" (yes/no) but "You said [priority one] mattered most. Does what I showed map to that?" (Finch).
2. **Commitment question:** "Do you feel this could solve [their problem]?" → "Why?" Their reason is the strongest argument, and a "yes, but" surfaces the objection while you are there (Miner).
3. **Scale check (optional):** "On 1 to 10, where are you?" → "Why not lower?" (they list what they like) → "What would make it a 10?" (the real gap). Credited by Saad to Hormozi.
4. **Next step as logistics, not a favour:** "The usual next step is [technical deep-dive / scoped trial / proposal review] with [people]. I have [day] or [day]. Which works?" Martell and Elliott use the assumptive this-or-that.
5. **Book it while on the call.** Send the invite, ask them to accept it now, add the people who must be there.
6. **No-show protection:** "If anything comes up, could you message me beforehand so I can give the slot to someone else?" (Martell).
7. **Agenda in the invite:** attendees with titles, then one line per item using their words (Murray's template: introductions; their current approach to [area], with the issue they named; how you handle it for their industry; next steps).

### 8. Trials and proofs of value
- No unscoped trial. Agree what is being tested, the success criteria, the end date, and get the manager into at least one meeting first (Finch): "We'd love you to move fast. What we've seen is a trial fades after a week, or we build something a director would never approve. Let's agree what we're testing and get [manager] on a short call to see the plan."
- One use case, a measurable result, one to two months at most for AI products (Finch's "AI purgatory": interest without purchase).
- A self-serve card trial for a cheap PLG product is different: it is lead capture.
- At enterprise level: if nobody senior can see the trial and verify it, Finch declines to run it.

### 9. Pre-call education (recorded demo / VSL)
For high-volume or repeat sales, Hormozi records short videos that the buyer watches before calls, so the live call is about them. Order: promise → pain → proof (several different customers) → plan → old way versus new way → top objections (what they think → why it is wrong → what is true → proof) → a small ask (reply with one fact, such as team size). Short before a step the buyer must take (booking), longer after it. A B2B version: one video before call one, one before the proposal call, one for the absent executive who signs but will not attend. This suits one- or two-call sales; in long enterprise cycles use it as the leave-behind for the absent decision maker.

### 10. Logistics
Screen share ready, proof tabs open, plain background, light in front, upper body in frame (Saad). Rehearse the first two minutes aloud. If you use AI to draft slides, give it your standard deck skeleton and the account's call transcripts, and check policy before uploading customer material (Finch, Murray).

### 11. Scoring a demo
Use when the user asks to score a demo from a transcript, recording notes or their own account. Six phases, each 0, 2 or 4, built from the rules above.

| Phase | 0 | 2 | 4 |
|---|---|---|---|
| Recap and agenda | Opens with the product or a company overview | Recaps, but in the seller's words or without checking it is still true | Buyer's problems recapped in their words with their numbers, "has anything changed?" asked, agenda agreed |
| Focus | Feature tour; most of what was shown maps to nothing the buyer said | Some segments tied to named problems, others filler | Two or three segments, each opened with a problem the buyer named |
| Proof | Claims only | A story or number, but generic or unattributed | A true customer story or result matched to this buyer's situation, attributed |
| Audience | Same pitch to everyone; a sceptic or senior person ignored | Some translation to roles, or one person's hesitation noticed but not asked about | Value stated in each attendee's terms; a hesitant person asked directly and kindly |
| Questions and control | Long monologues; questions answered at length or dodged | Questions answered but not tied back; some talk over 30 seconds without a check | Short answers tied back to a named problem; a confirm question after each segment; unknowns promised with a date |
| Close and next step | "Was that helpful?" then "I'll send the deck" | Next step discussed but not booked, or booked without the people who decide | Fit check against the stated priority, commitment question, a dated next step with the right people accepted on the call |

Same rules as discovery scoring: a quote behind every score above 0; phases that did not happen are N/A; a false claim, invented result or pressure is reported above the total and never averaged away; a booked meeting does not by itself earn a 4. Total out of 24, then the two changes that would have helped most, each as a rewritten line. For the full debrief (actions, CRM, recap email), hand off to the `call-debrief` skill.

## Demo plan template
```
DEMO PLAN: [Company] / [date, length] / [format]
Attendees: [name, title, measured on, stance: champion/neutral/sceptic]
Goal of this demo: [the next step we want]

Recap line (their words): [problem 1 + number], [problem 2], [problem 3]; priority: [..]
Agenda line: [..]

Segments (max 3):
 1. Problem: [..] | Show: [one screen / workflow] | Story: [customer, result]
    | Benefit line: [..] | Confirm: "Would that help with [..]?"
 2. ...
 3. ...
Per-level value: engineer [..] / manager [..] / exec [..]
Questions to ask during: [2-3]
Expected objections and the discovery fact that answers each: [..]
Close: fit check -> commitment question -> next step options [A] or [B]
Invite agenda: [4 lines]
Risks: [missing decision maker, untested claim, competitor strength]
```

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Full product tour | Two or three things, each tied to a named problem (Leese, Finch) |
| Demo first, questions later | Discovery first; if none was done, open with five minutes of it |
| Features without the buyer's words | Problem in their words → feature → story → benefit → confirm (Hormozi) |
| Claims without proof | Real customer evidence on screen (Saad, Hormozi) |
| Over-promising to win the room | Promise only what you control; Cuban's version: "I can't promise a win; I can promise the experience" |
| Same pitch for every level | Translate to each person's measure (Finch) |
| Ignoring a sceptic in the room | Name the hesitation kindly and ask (Miner) |
| "Was that helpful?" | "Does this map to [priority]?" (Finch) |
| Ending with "I'll send the deck" | Book the next step on the call (Martell, Saad) |
| Handing out an open-ended trial | Scope, criteria, end date, manager involved (Finch) |
| Sharing a screen during discovery | Discovery without slides; screen only for the demo (Finch) |

## Where the experts disagree

| Question | Positions | Default for B2B/SaaS |
|---|---|---|
| Demo on the first call? | Finch: a six-minute mini-demo of one to three things on call one, aimed at earning the next call. Saad: no pitch until all gates are passed. Miner: keep discovering rather than present features. | Mini-demo on call one only if discovery found a clear priority; otherwise book the demo. |
| Pitch length | Hormozi: under two minutes (one-call, high-volume sales). Enterprise demos run longer with several audiences. | Short segments of a few minutes each, a question after each. |
| Closing at the end of a demo | Martell and Elliott: assume the sale, offer a this-or-that. Miner: the decision is made by the questions earlier; closing lines do not cause it. | Use an assumptive next-step choice for the mechanics; rely on discovery for the decision. |
| Pre-call video | Hormozi: one at every step. Most B2B sellers use none. | Useful for repeatable mid-market sales and for absent executives; optional for enterprise. |
| Who presents | Hormozi: the closer is not the expert; pass authority to the delivery person. Founders and AEs often present as the expert. | AE runs the meeting; bring a sales engineer or delivery lead for the technical part (Finch's sales-engineer role). |

## Quality checklist (run before handing over)
- [ ] Every segment maps to a problem the buyer named, in their words
- [ ] No more than three segments; a confirm question after each
- [ ] At least one true customer story per segment, or the gap is flagged
- [ ] Per-level value stated when more than one level attends
- [ ] The close has a fit check, a commitment question and a concrete next step with dates
- [ ] Trial or proof of value, if proposed, has criteria, an end date and a senior sponsor
- [ ] No invented numbers, no promise the product cannot keep, no competitor bashing
- [ ] Anything that only suits one-call, high-ticket or B2C selling is flagged
- [ ] No security, compliance or integration claim beyond what the user confirmed
- [ ] Any demo score cites a quote per phase; absent phases are N/A

## Reference files
- `references/worked-example.md`: a discovery summary for an invented clinic group turned into a complete demo plan, talk track and next-step script. Read before building a first demo plan, or to show the user what good looks like.

## Related playbooks
- `discovery`: when there is no discovery output yet, or the demo raised new problems that need diagnosing.
- `objection-handling`: for objections raised in the demo, including security, technical fit and integration concerns.
- `closing`: after a successful demo, for pricing, the proposal, the mutual action plan and the decision.
- `call-debrief`: after the demo, for the full debrief and recap email.
- `competitive-selling`: when the buyer is comparing you with a named rival or running a bake-off.

## Learned from
Scott Leese, Andy Elliott, Eric Finch and Connor Murray (Tech Sales With Higher Levels), Alex Hormozi (Acquisition.com), Saad Khaja (saadsells), Jeremy Miner (NEPQ), Dan Martell, Erik Fisher, Vanessa Van Edwards (analysing Mark Cuban's pitch), Derek Thompson (MAYA).
