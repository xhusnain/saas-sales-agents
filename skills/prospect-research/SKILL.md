---
name: prospect-research
description: Researches a target account and a specific contact before outreach, a cold call or a first meeting, finds a credible reason to reach out now (the trigger and "why now"), forms a hypothesis about the problem they likely have, maps who else to contact, and turns all of it into a personalised angle, opening lines and the right-sized ask. Sizes research depth to account tier so reps do not over-research low-value dials or under-prepare strategic ones, and includes AI-assisted research workflows with verification steps. Use when the user says "research [company]", "look into [person] before I call", "prep me for outreach to [account]", "find a reason to reach out", "why now for [account]", "what's the angle for [prospect]", "write a research brief", "who should I contact at [company]", "is this signal worth acting on", "turn this funding/hiring news into an email", or "build a research prompt for my accounts".
---

# Prospect research

Research exists to answer three questions a busy stranger silently asks: why me, why now, and why should I hear it from you. Good research produces a specific, checkable hypothesis about a problem the prospect probably has this quarter, the evidence for it, and a message or opener that names it without being creepy or flattering. Bad research produces trivia ("congrats on the round", "fellow alum") that every other seller found with the same tool. This skill sets how deep to go for each tier, where to look, how to turn a signal into a reason to reach out, and how to write it up as a brief a rep can act on in under a minute.

## How to use this skill

**Inputs to collect** (ask only for what is missing):

1. What the user sells, and the 2–4 problems it solves, per persona. If an ICP exists (see the `offer-and-icp` skill), use it.
2. The account (and contact, if known): name, website, LinkedIn URL, anything already in the CRM (past opportunities, trials, closed-lost notes, previous contacts).
3. Account tier or deal size, to set depth.
4. The channel and goal: cold email, cold call, LinkedIn, first meeting, re-engagement.
5. Any first-party signal: site visit, pricing-page view, trial sign-up, content download, webinar, reply.

**Steps:**

1. **Set depth by tier** (section 1). Decide the time budget before starting.
2. **Check fit** against the ICP filters. If the account fails, say so and stop, or route it to nurture.
3. **Gather signals** from the sources in section 2, newest first, recording source and date for each.
4. **Stack and rank signals** (section 3). Discard any that only repeat news.
5. **Turn the best signal into a trigger and a hypothesis** (section 4).
6. **Map contacts** (section 5): who owns the problem, who sits one level below and above, who could be a source of internal knowledge.
7. **Choose the angle, proof and ask** per contact, sized to their awareness stage (section 6).
8. **Write the research brief** (output format at the end) and run the quality checklist.
9. **Log what you learn** so the next touch in the account starts warmer (section 7).

If the user wants AI to do the heavy lifting across many accounts, follow `references/ai-research-workflow.md`. For the full signal list and reusable signal plays, read `references/signals-and-triggers.md`.

## The method

### 1. Research depth follows tier

The experts disagree on how much to research (see "Where the experts disagree"); the resolution all of them land on is tiering.

| Tier | Time per account | What to produce | Whose practice |
|---|---|---|---|
| Strategic / Tier 1 | 20–60 min, done in a weekly research block | Full brief: priorities from filings or earnings calls, triggers, contact map, hypothesis per persona, internal language | Fisher, Murray (strategic bucket), Chan (exec calls) |
| Tier 2 | 3–5 min | Segment template + one account-specific line (trigger or observation) | Murray, Kelly (role-level messaging) |
| Tier 3 / high-volume dials | Under 1 min | Confirm title and fit; know the 2–3 value propositions for the list; open their profile so you know who you are calling | Rickman, Saad |

Rules:
- Do research in its own block, never between dials (Chan).
- Segment-level relevance beats individual "personalisation" at volume (Murray): name the priorities, challenges and outcomes that title in that industry cares about, and let timing do the rest.
- AI can cut first-pass account research from around 20 minutes and 15 tabs to a few minutes (Finch); discovery prep from about 30 minutes to about 3 (Murray's expectation for 2026). Spend the saved time verifying and thinking, not on more accounts with less care.

### 2. Where to look

Ranked by how often they produce a usable "why now":

1. **Your own data first.** Prior trials, closed-lost deals, old opportunities, past contacts, call notes, support tickets, content downloads, site visits (Finch, Murray, Gardner). A warm history beats any external signal.
2. **What the company says about itself.** Annual reports, 10-Ks, earnings calls and their transcripts, investor letters, executive interviews and posts: stated priorities in their own words (Murray, Chan, Finch).
3. **Job postings.** What they are hiring for, how many, which tools are named. Hiring an executive assistant suggests an executive short of time (Harini).
4. **Funding and M&A news**, read to the end: the article usually says what the money is for (Venetz).
5. **People moves.** New executive in the buying seat; champions from past deals who moved companies (Rivero, Michael).
6. **Technographic data** (with care: one employee's free trial can show up as "uses X") (Michael, Aitken).
7. **Their customers' view.** Reviews of their product or service, their website, their public channels; visiting as a customer where possible (Finch's example: ordering from the business and photographing what actually arrives).
8. **The contact's own posts**: what they have said publicly about their work (Miner: "What was behind you saying that?").
9. **People inside the account.** The best source of all for strategic accounts (Murray, Fisher): individual contributors below the decision-maker will often explain how things work and give you the internal vocabulary.

### 3. Rank and stack signals

- **First-party, buyer-initiated signals outrank third-party ones** (Gardner, Venetz). A pricing-page visit is about the strongest signal there is; 5 seconds on site is weak, several minutes is strong (Gardner).
- **Stacked signals beat single ones** (Gardner, Heath). Funding plus specific job posts plus a content download on one account is a priority; one signal alone usually is not.
- **Third-party intent**: check the surge against the account's own baseline and how many people are researching. One person may be personal curiosity; five to ten suggests an internal meeting happened (Gardner).
- **Most bought "intent" lists do not say why** (Michael, Aitken). If you cannot see the source, you cannot write the message. Treat them as a hint to look, not as a reason.
- **The first vendor to define the buyer's requirements usually wins** (Gardner claims about 7 in 10), so speed on comparison and intent signals matters.

### 4. Signal → trigger → hypothesis

A **signal** is an observable event. A **trigger** is that signal plus the context that tells you what to do (Heath, Venetz). Heath's analogy: three cars pull into a dealership (signal); one driver wants a lease, one is over-financed, one just had a third child and needs a van (triggers). The trigger answers "why now".

Turn every signal into a sentence of this shape before writing anything:

> Because [signal with a specific detail], [persona] is probably dealing with [problem we solve], which will [consequence they care about] unless [change].

Example (invented): "Because they posted five AE openings after a funding round, the RevOps lead is probably about to see forecast accuracy drop as the team grows past what their current process was built for, right when the board wants tighter numbers." This mirrors Heath's own worked example.

Rules:
- **Do not repeat the news back** (Venetz, Buckley). "Congrats on the round" is what everyone sends; a newly funded founder gets dozens of near-identical messages (Finch). They did not raise money to buy from you; connect your value to what the money is for.
- **Be specific** (Aitken): "you're hiring two systems analysts and still running [legacy system]" beats "looks like you're hiring". Enough stacked specifics almost write the message.
- **Detailed observations are rare and easy** (Finch): a growth number, a stated goal, a first-hand experience of their product. "Noticed your channel went from 17K to 35K in a year while you also run a large community" beats "just watched your recent video".
- **Lead with a problem they may not know they have** when the research supports it (Finch's packaging example: noticing the product arrived in packaging that contradicted the company's own published sustainability pledge).
- **Name the elephant** (Saad): if research shows they are not focused on your area, say so and ask why ("I'm aware [area] isn't where you're investing right now; is there a particular reason?").
- **Turn the observation into a question, not a criticism** (Saad): "I was looking at [their page]; is [gap] something you're working on?" rather than "your site is bad".
- **Hold the hypothesis loosely.** It is a guess to be confirmed on the call. If the prospect disputes your research, do not argue (Saad): say what you looked at, why you thought it was relevant, and leave the door open.

The TRIGGER sequence (Heath, partly reconstructed in the notes) is the same idea as a checklist: right account → right persona in their environment → problems you solve for that persona → gauge the signal → generate a hypothesis → execute a specific action → reinforce with proof only after they confirm the problem.

### 5. Map the contacts

- **Who owns the problem?** Use the won-deal personas from the ICP. Ask what each role is measured, promoted, bonused or fired on (Aitken).
- **When only the account shows intent:** use the location attached to the signal for multi-site companies, then target one level below the likely decision-maker (directors are often told to do the research) and one level above (Gardner, Buckley). Vary the message per person; identical emails get compared and binned.
- **Work bottom-up on strategic accounts** (Fisher, Murray): talk to individual contributors first to learn the environment and the internal acronyms, then use that with directors and VPs.
- **Junior sign-ups are a route, not a deal** (Michael, Finch). An individual contributor using a free trial is a reason to approach their manager: "people on your team have been looking at [topic]; it made me think you may be trying to solve this."
- **Past customers and champions** now at the account are the warmest route in (Rivero, Michael). Sell Better's panel cites LinkedIn's figure that people in the first 90 days of a new job are 63% more likely to respond.

### 6. Choose the angle, the proof and the ask

- **Match the ask to the awareness stage** (Venetz): problem-unaware and option-unaware people should get a question or a resource, not a demo link. A webinar registration is not a request for a meeting.
- **Earn the right before proof** (Heath, Venetz): show you understand their world, ask how they handle the problem, get it confirmed, then bring proof.
- **Choose proof by similarity**: a named look-alike customer is best; a peer or larger company in the same space makes people listen (Michael's example: naming a direct competitor of the prospect as a customer). Otherwise aggregate proof ("30 CPOs told us…"). Never self-awarded claims (Venetz).
- **Size the ask to seniority and company size** (Finch): a large-company CEO will not book a cold meeting from an email; ask a point-of-view question ("am I off base?"). A 30-person startup CEO may take a call. If the senior person will not engage, start with someone on their team.
- **Personalise to what the person values, not trivia about them.** Fisher's team congratulated a CIO on an award and spoke to a value she had stated publicly; she took the meeting. Murray warns that formula personalisation ("fellow alum", shared pets, "congrats on the new job") reads as manipulative. The test: is it something they chose to say publicly about their work or values, and does it connect to why you are writing?
- **Internal-reference opener** (Murray): "I spoke with [name/role] and understand [priority] is a big focus this year." The strongest line available, and only usable when true. The same goes for parlaying one call into the next ("I just spoke with your team in [region]"): it works because it is real.

### 7. Use and reuse what you learn

- **Write a short note after every touch** (Hormozi's six-line summary): whoever speaks to them next should get the picture in 30 seconds. Prospects hate re-explaining.
- **Before a meeting, plan from the notes** (Hormozi): what kind of person this is, which offer fits, which objections are likely, which case study to have ready.
- **Keep one running file per strategic account** with every transcript and email, so later questions ("summarise everything so far") have the full context (Finch).
- **Record personal details they offered** (Saad): if they mentioned a wedding or a hospital stay, open the next call with it before business.
- **Stay on a rejecting call long enough to learn one fact** you can use with the next contact in the same account (Higher Levels host).

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Same depth for every account | Set the time budget by tier before starting. |
| Researching between dials | Research in a separate weekly block (Chan). |
| Opening with the news ("congrats on the Series B") | Connect the news to a problem it creates or a goal it funds. |
| Generic observation ("saw your recent post") | Name the specific detail; if you cannot, you have not found a signal. |
| Formula personalisation (shared school, pets) | Use only what connects to their work or stated values. |
| Revealing tracking ("you spent 17 minutes on our pricing page", renewal dates) | Act on it without naming it, or hedge ("it looks like you might be using X") (Michael, Aitken, Venetz). |
| Treating one signal as intent to buy | Stack signals; match the ask to the awareness stage. |
| Trusting AI research without checking | Ask for sources, quote the passage, verify against filings and your CRM (see the AI workflow reference). |
| Criticising their business in the opener | Ask about the gap as a question. |
| Pitching the product in the research-led opener | The opener sells the conversation, not the product. |
| Probing questions with no context ("do you have an in-house team?") | Say who you are and why you are asking first (Saad); Higher Levels uses "I only ask because…". |
| Inventing an internal reference or a shared connection | Use these only when true. Anything else is a pretext and destroys trust when found out. |

## Where the experts disagree

| Question | Positions | Default for B2B/SaaS and why |
|---|---|---|
| How much to personalise | Murray: templates per persona and industry, change name and company, 100+ a day, deep research only for a few strategic accounts. Fisher: templated sequences "don't work"; every email should be relevant and highly personalised. Rickman: do not over-research each dial. | Tier it. Deep account research for Tier 1; segment-level relevance plus one specific line for Tier 2; fit check only for high-volume dials. Both camps accept this split. |
| Reference tracked behaviour? | Michael, Aitken, Venetz: never reveal tracked data; it feels creepy. Buckley does reference document page views ("looks like you spent most time on page 5"). | Do not reveal web tracking or private data. Referencing engagement with something you sent them directly is acceptable if done lightly. |
| Personal personalisation | Fisher: speak to what the person values (his CIO example). Murray: personal hooks read as manipulative formula. | Use only what they said publicly about their work or values, and only when it connects to the reason for writing. |
| Pretext openers | Miner's cold-call opener uses an implied familiarity and a researched artefact ("I'm holding a copy of your…"). Venetz, Michael and Aitken warn against anything that feels creepy or deceptive. | Use the real-artefact part (their job ad, their published review, their stated goal) and drop any implied familiarity. Say who you are plainly. |
| Research before or during the call | Saad does little pre-call research and qualifies on the call. Murray and Fisher prepare strategic accounts heavily. | Light pre-call research for volume calling; heavy for strategic accounts and any meeting with an executive. |

## Quality checklist (run before handing over)

- [ ] The depth matches the tier; the time spent is stated.
- [ ] The account passes ICP fit, or the brief says it does not.
- [ ] Every signal has a source and a date; nothing older than its usefulness (a funding round from two years ago is not a trigger).
- [ ] The "why now" is written as a because-sentence with a specific detail.
- [ ] The hypothesis names a problem the product solves and a consequence the persona cares about.
- [ ] Contacts are mapped with role, what they are measured on, and their angle.
- [ ] The ask matches seniority and awareness stage.
- [ ] Proof chosen is the most similar available.
- [ ] No revealed tracking data, no invented familiarity, no formula flattery, no criticism of their business.
- [ ] AI-sourced facts are marked verified or unverified.
- [ ] The brief fits on one screen for Tier 2, two for Tier 1.

## Output format: research brief

```
RESEARCH BRIEF — [Account] — [Contact, title] — Tier [1/2/3] — [date] — time spent [min]

FIT: [passes / fails] ICP — [industry > sub-sector], [size], [key filter]. Notes: [ ]

HISTORY WITH US: [prior trials, opportunities, closed-lost reason, past contacts] / none

SIGNALS (newest first)
| Signal (specific detail) | Source | Date | First- or third-party | Strength (H/M/L) |

WHY NOW (trigger)
Because [signal + detail], [persona] is probably dealing with [problem], which will [consequence] unless [change].

HYPOTHESIS TO CONFIRM
- Problem: [ ]
- Evidence for: [ ]
- Evidence against / unknowns: [ ]
- Questions that confirm or kill it: 1. [ ] 2. [ ]

CONTACT MAP
| Name / title | Role in deal (owner / user / signer / source of intel) | Measured on | Their angle | Status |

ANGLE FOR [primary contact]
- What they care about: [ ]
- Our relevant outcome: [ ]
- Proof to use: [most similar customer / metric]
- Awareness stage: problem-unaware / problem-aware / option-aware / vendor-aware
- Right-sized ask: [question / resource / 15-min conversation / meeting]

OPENERS
- Email first line: [because-line or observation, no congratulations]
- Call opener reason: [one sentence: why I'm calling you specifically]
- Point-of-view question: [ ]

INTERNAL LANGUAGE TO USE: [their terms, acronyms, initiative names]
DO NOT SAY: [tracked data, sensitive news, unverified claims]
NEXT STEP AND OWNER: [ ]
```

For a Tier 3 dial, compress to: fit (Y/N), title confirmed, list value proposition, one observation if seen in under a minute.

## Learned from

- Connor Murray and Eric Finch (Tech Sales With Higher Levels), plus the channel host's call examples
- Sell Better panel: Heath (Mixmax), Leslie Venetz, Will Aitken, James Buckley, Jonathan Gardner, Michael (Clay solutions partner), Harini, Veronica Rivero (LinkedIn Sales Navigator), Marcus Chan, Chelsea Rickman, Donald Kelly, Matt (Prospeo)
- Erik Fisher (expert videos set)
- Saad Khaja (saadsells)
- Jeremy Miner (NEPQ)
- Alex Hormozi (call-notes practice from the "$100M Sales Team" training)
