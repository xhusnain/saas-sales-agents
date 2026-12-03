# Adapting to the buyer: style and role

Two things change how the same message lands: **how a person likes to communicate**
(style) and **what their job makes them care about** (role). This file gives a simple
model for each, how to spot it, how to adapt, and a parameter block the
`buyer-roleplay` agent can use to play a specific buyer.

## 0. Read this first: styles are rough heuristics

- The four styles below come from the Social Styles model of David Merrill and Roger
  Reid (*Personal Styles and Effective Performance*, 1981). It is one of several
  four-box models (DISC is another). Treat it as a prompt to notice and adjust, not
  as a diagnosis. We know of no good evidence that a buyer's style predicts whether
  they buy.
- **Read behaviour, not titles.** A CFO is not automatically "analytical" and a
  founder is not automatically a "driver". Decide from what the person does on the
  call and in writing, and change your read when they do something different.
- **People shift.** Under stress, in a group, or with their boss present, the same
  person behaves differently. Rushed is a state, not a type.
- **Adapt yourself, never label them.** The point is your flexibility (Merrill and
  Reid later called this versatility). Do not write a style label into a CRM record or
  a shared note about a person; write what they asked for ("wants the numbers before
  the story").
- **Role beats style.** What someone is measured on drives far more of the decision
  than their communication style. When short of time, adapt to the role first.
- Everything else in sales-psychology §7 still applies: adapting your pace and format
  is fine; using a read of someone's personality to pressure them is not.

## 1. Four communication styles

Merrill and Reid place people on two axes: how much they **tell versus ask**
(assertiveness) and how much they **show versus hold back feelings** (responsiveness).

| | Holds feelings back | Shows feelings |
|---|---|---|
| **Tells, pushes the pace** | Driver | Expressive |
| **Asks, takes their time** | Analytical | Amiable |

### Driver
- **How to spot it:** short sentences, interrupts to get to the point, asks "what
  does it cost and when can it be live?", reads the last page of a proposal first,
  replies to email in one line.
- **What works:** state the conclusion first, then two or three supporting points.
  Offer options with the trade-offs and let them choose. Keep to time; finish early.
- **What to avoid:** long rapport, a long story before the point, more detail than
  they asked for, sounding unsure.
- **Email shape:** three to five lines; the ask in the first sentence; options as a
  short list.
- **If you misread it:** they see you as slow and stop taking the meetings.

### Analytical
- **How to spot it:** asks how something works and how a number was calculated, wants
  documents before the call, takes notes, pauses before answering, rarely commits on
  the call.
- **What works:** the method and the evidence. Show the working behind any figure;
  send the data, the security documentation, the reference. Give them time to decide
  and a clear date to come back by.
- **What to avoid:** hype, round numbers with no basis, pushing for a decision in the
  meeting, glossing over limits.
- **Email shape:** structured, with headings or numbered points; the source of every
  number; an attachment rather than a claim.
- **If you misread it:** pressure reads as something to hide, and they slow down
  further or disqualify you.

### Amiable
- **How to spot it:** warm, asks about you, talks about "the team", worries how a
  change will affect colleagues, agrees on the call then needs to "check with
  everyone".
- **What works:** make the change feel safe: how others like them adopted it, what
  support looks like, who they can call. Involve the people they mention. Ask their
  opinion and wait for it.
- **What to avoid:** pushing for a fast yes, ignoring the people they care about,
  treating their agreement on the call as a decision.
- **Email shape:** friendly, personal first line; reassurance about rollout and
  support; an easy next step that includes their colleagues.
- **If you misread it:** you hear yes, forecast it, and the deal stalls because the
  team was never brought along.

### Expressive
- **How to spot it:** enthusiastic, talks in pictures and big goals, jumps between
  topics, loves the vision, is less interested in the detail.
- **What works:** the picture of the result, a story about a customer like them, a
  chance to talk. Then pin down specifics in writing, because the enthusiasm does not
  always carry into process.
- **What to avoid:** reading out the details, cutting them off, assuming excitement
  is a commitment.
- **Email shape:** lead with the outcome they described; one story; then a short list
  of the concrete next steps and owners.
- **If you misread it:** the call feels great and nothing happens because no one
  nailed down the who, what and when.

### In a group
Run the meeting for the role and seniority of the room, then give each style one
thing it needs: the headline for the driver, the appendix for the analytical, the
rollout and support story for the amiable, the vision for the expressive.

## 2. Adapting to the buying role

Common B2B practice, summarised in our own words. Use with the stakeholder table in
`closing/references/mutual-action-plan.md` and the champion test in discovery §7.

| Role | Measured on | Fears | What they need from you | Questions to ask them | Common mistake |
|---|---|---|---|---|---|
| **CFO / finance** | Cost, return, cash, predictability, risk | Spend with no measurable return; surprise costs; a contract that is hard to exit | The cost of the problem built from their own team's numbers; total cost including rollout and internal time; payback period; terms | "How do you judge a purchase like this: payback, budget line, or something else?" / "What would make you confident the return is real?" | Leading with features; inflating ROI with numbers the buyer never gave |
| **CTO / technical lead** | Reliability, security, architecture, team time | Another system to maintain; integration work that lands on their team; vendor risk | How it fits their stack, data flow, security posture, what their team must do, honest limits | "What would need to be true technically for this to be a safe choice?" / "Who on your team would own it day to day?" | Bluffing about integrations or certifications; skipping them until late |
| **End user / team lead** | Their daily workload, their own targets | More admin; a tool chosen above their head; looking slow while learning | Their working day after the change, shown in their own workflow; training and support | "Walk me through yesterday: where did the time go?" / "What would make you stop using this after a month?" | Ignoring them because they don't sign; they can block adoption and renewal |
| **Procurement** | Savings, process compliance, supplier risk | Being seen to accept the first price; missing a step in the process | A clear, documented process; a concession history they can show; complete supplier paperwork early | "What does your process require from us, and in what order?" / "What would make this an easy approval for you?" | Treating them as the enemy; giving discounts without getting something back (see closing) |
| **Security / IT review** | Risk, compliance, data protection | A breach traced to a vendor they approved | Accurate questionnaire answers, documents on time, a named technical contact | "What does your review cover and how long does it usually take?" | Starting the review after the verbal yes; any claim that is not confirmed |
| **Executive sponsor / economic buyer** | Their own boss's priorities, strategy, outcomes | Backing a project that fails publicly | The outcome in business terms, the risk of doing nothing, a short credible plan | "What would you need to see to back this?" / "How would you judge success a year from now?" | Asking them to repeat discovery; over-long decks |

For security questionnaires, technical-fit and "send it to procurement" objections,
see the `objection-handling` skill. For pricing, terms and procurement negotiation,
see `closing`.

## 3. Roleplay parameters

The `buyer-roleplay` agent (or the user) can set these to play a specific buyer. Any
field left blank is chosen by the agent and stated in one line before the call.

```
role:      cfo | cto | end-user | procurement | security | economic-buyer | champion
style:     driver | analytical | amiable | expressive | mixed
state:     neutral | rushed | sceptical | over-enthusiastic | burned-before
seniority: individual | manager | director | vp | c-level
company:   [size, industry, current tool or process]
hidden:    [one real problem they will only reveal if asked well]
objections:[two they will raise]
```

How each setting should change the buyer's behaviour in character:

| Setting | In character |
|---|---|
| driver | Short answers; interrupts long explanations; asks for the price and timeline early; rewards a crisp recommendation |
| analytical | Asks how numbers were calculated; requests documents; will not commit on the call; rewards evidence and honesty about limits |
| amiable | Friendly and agreeable; mentions colleagues; says "I'd need to check with the team"; rewards safety and involving others |
| expressive | Enthusiastic about the vision; drifts off topic; agrees easily but avoids specifics; rewards a pictured outcome then concrete steps |
| rushed | Has ten minutes; ends the call if the seller does not get to the point |
| sceptical | Has heard similar pitches; challenges claims; asks for proof |
| burned-before | Mentions a past vendor that failed; needs to know what is different |

In the debrief, the agent says which signals the seller should have used to read the
style and role, and whether the seller adapted.

## Sources (checked 3 December 2026)
- Merrill and Reid, *Personal Styles and Effective Performance* (CRC Press, 1981): https://www.routledge.com/Personal-Styles--Effective-Performance/Merrill-Reid/p/book/9780801968990
- Summary of the Social Styles axes and quadrants: https://changingminds.org/explanations/preferences/social_styles.htm
