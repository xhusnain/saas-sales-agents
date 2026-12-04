# Adapting to the buyer: style and role

Style (how someone communicates) and role (what their job makes them care about) change how a message lands. Section 3 holds the `buyer-roleplay` agent's parameters.

## 0. Styles are rough heuristics

- From David Merrill and Roger Reid's Social Styles (*Personal Styles and Effective Performance*, 1981); DISC is another four-box model. A prompt to adjust, not a diagnosis; no good evidence that style predicts buying.
- **Read behaviour, not titles. People shift** under stress, in groups, with their boss; rushed is a state.
- **Adapt yourself** (their "versatility"); no style labels in a CRM, write what they asked for ("wants the numbers first").
- **Role beats style**. Using a personality read to pressure someone fails the section 7 test.

## 1. Four styles

Two axes: **tells vs asks** (assertiveness) and **shows vs holds back feelings** (responsiveness). Tells + holds back = Driver; tells + shows = Expressive; asks + holds back = Analytical; asks + shows = Amiable.

| Style | Spot it | Works | Avoid | Email |
|---|---|---|---|---|
| Driver | Short sentences, interrupts, asks cost and go-live early, one-line replies | Conclusion first, 2-3 points, options with trade-offs, finish early | Long rapport, excess detail, sounding unsure (they stop meeting) | 3-5 lines, ask first |
| Analytical | Asks how numbers were calculated, wants documents, pauses, rarely commits | Show the working; data, security docs, references; time plus a come-back date | Hype, baseless numbers, pushing (reads as hiding something) | Numbered, every number sourced |
| Amiable | Warm, talks about "the team", agrees then must "check with everyone" | Make change feel safe: peers, support, who to call; involve their people | Fast yes, treating agreement as a decision (deal stalls) | Personal line, rollout reassurance, next step with colleagues |
| Expressive | Enthusiastic, big pictures, jumps topics | Pictured result, a story; then specifics in writing | Reading out detail, taking excitement as commitment (nothing happens) | Outcome, one story, steps and owners |

**Groups**: run it for roles and seniority; headline for drivers, appendix for analyticals, rollout story for amiables, vision for expressives.

## 2. Adapting to the buying role (common B2B practice, our words)

| Role | Measured on / fears | Needs from you; ask | Avoid |
|---|---|---|---|
| CFO / finance | Cost, return / no return, surprise costs, hard exits | Problem cost from their numbers, total cost, payback, terms; "How do you judge a purchase like this?" | Features first; ROI on numbers they never gave |
| CTO / technical | Reliability, security, team time / another system to maintain, vendor risk | Stack fit, data flow, security, their team's work, honest limits; "What would need to be true technically for this to be safe?" | Bluffing integrations; involving them late |
| End user | Daily workload / more admin, a tool chosen above them | Their day after the change, training; "Walk me through yesterday: where did the time go?" | Ignoring them; they block adoption and renewal |
| Procurement | Savings, process, supplier risk / accepting the first price | Documented process, concession history, paperwork early; "What does your process require, in what order?" | Treating them as the enemy; untraded discounts |
| Security / IT | Risk, compliance / a breach via a vendor they approved | Accurate questionnaire, documents on time, a technical contact; "What does your review cover, how long?" | Starting after the verbal yes; unconfirmed claims |
| Executive sponsor | Their boss's priorities / backing a public failure | Business outcome, cost of doing nothing, short plan; "What would you need to see to back this?" | Repeating discovery; long decks |

Pair with the stakeholder table in `closing` and the champion test in `discovery`; technical and procurement objections: `objection-handling`.

## 3. Roleplay parameters

The `buyer-roleplay` agent (or the user) sets these; any blank field is chosen by the agent and stated in one line before the call.

```
role:      cfo | cto | end-user | procurement | security | economic-buyer | champion
style:     driver | analytical | amiable | expressive | mixed
state:     neutral | rushed | sceptical | over-enthusiastic | burned-before
seniority: individual | manager | director | vp | c-level
company:   [size, industry, current tool or process]
hidden:    [one real problem they will only reveal if asked well]
objections:[two they will raise]
```

| Setting | In character |
|---|---|
| driver | Short answers; interrupts long explanations; asks price and timeline early; rewards a crisp recommendation |
| analytical | Asks how numbers were calculated; requests documents; won't commit on the call; rewards evidence and honesty about limits |
| amiable | Friendly, agreeable; mentions colleagues; "I'd need to check with the team"; rewards safety and involving others |
| expressive | Enthusiastic about the vision; drifts; agrees easily, avoids specifics; rewards a pictured outcome then concrete steps |
| rushed | Has ten minutes; ends the call if the seller doesn't get to the point |
| sceptical | Has heard similar pitches; challenges claims; asks for proof |
| burned-before | Mentions a past vendor that failed; needs to know what is different |

Debrief: the signals the seller should have read, and whether they adapted.

Sources (checked 3 December 2026): https://www.routledge.com/Personal-Styles--Effective-Performance/Merrill-Reid/p/book/9780801968990 ; https://changingminds.org/explanations/preferences/social_styles.htm
