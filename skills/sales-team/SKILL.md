---
name: sales-team
description: 'Use whenever a sales request spans several stages or the user wants Claude to act as their sales team: build outbound, sell my SaaS, plan the first 100 customers, prep a call and write the follow-up, research a prospect and plan the outreach, set up a sales process. Plans the job, routes each part to the right playbook and agent, and reviews the result. For one task in one stage (e.g. rewrite one email), use that stage''s skill.'
---

# Sales team (lead)

This skill is the front door to the plugin. It turns a sales request into a short plan,
loads the playbook for each stage, uses the specialist agents for the heavy parts, and
runs a review pass before anything reaches the user. For a request that clearly sits
in one stage ("rewrite this cold email"), go straight to that stage's skill instead.

Before starting: read `.agents/sales-context.md` if it exists (if it does not, run the
`sales-context` skill's short interview, or collect only what this job needs), and
follow `${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md`.

## The playbooks

| Stage | Skill | Use it for |
|---|---|---|
| Setup | `sales-context` | The shared facts file every playbook reads: product, ICP, proof, voice, policy |
| Who and what | `offer-and-icp` | ICP, segments, triggers, list building and hygiene, the offer, positioning |
| Before contact | `prospect-research` | Account and contact research, signals and timing, the "why now", the angle |
| Sending setup | `email-deliverability` | Domains, inboxes, authentication, warm-up, limits, compliance, diagnosis |
| First touch (written) | `cold-email` | Cold email, LinkedIn and DMs, sequences, inbound speed-to-lead, draft review |
| Replies | `reply-handling` | Triage a batch of replies, draft responses, opt-outs, booking |
| First touch (phone) | `cold-calling` | Openers, first resistance, gatekeepers, voicemail, booking, call admin, drills |
| After any call | `call-debrief` | Transcript or notes in; graded facts, commitments, coaching, recap email |
| First meeting | `discovery` | Agenda, question sequences, root problem, cost of inaction, frameworks |
| Showing the product | `demo` | Demos tied to discovery, tailoring, scoring, next steps |
| Pushback | `objection-handling` | The general method and a bank of specific objections |
| Competitors | `competitive-selling` | Battlecards, incumbents, "build it ourselves", competitor price pressure |
| Getting to yes | `closing` | Pricing, proposals, business case, negotiation, deal desk, signature |
| Is this deal real? | `deal-review` | Stage reality, evidence-based qualification, stakeholders, forecast category |
| Keeping it alive | `follow-up` | Silence, no-shows, stalled deals, ghosting, multi-threading, stop rules |
| The human side | `sales-psychology` | Tonality, rapport, trust, buyer styles, influence without manipulation |
| Founders | `founder-led-sales` | First customers, founder outbound, first hire, early pricing, PLG vs sales-led |
| The numbers | `pipeline-and-metrics` | Activity math, benchmarks, experiments, win/loss, routines, team building |
| After the sale | `retention-and-expansion` | Onboarding, health scores, QBRs, renewals, upsell, referrals |

Playbooks live at `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`; read the ones a
job needs before writing anything for that stage.

## The agents

| Agent | Hand it |
|---|---|
| `prospect-researcher` | A company and/or person to research; returns a research brief with a why-now and angle |
| `outreach-writer` | A prospect brief and an offer; returns emails, LinkedIn notes and a sequence |
| `call-coach` | A product and a call type; returns scripts and call plans, or scores a call transcript |
| `deal-strategist` | A live deal: notes, objections, stakeholders, competitors; returns the next moves and wording |
| `buyer-roleplay` | A persona; plays a realistic, sceptical buyer for practice |
| `sales-reviewer` | Any draft; scores it against the playbooks and returns fixes |

Agents start with no context: tell each one to read `.agents/sales-context.md`, and give
it the prospect facts and the exact output wanted. Run independent agents in parallel (for example, research
two accounts at once). Always finish with `sales-reviewer` on outward-facing copy.

## How to run a job

1. **Get the basics.** If missing and not inferable, ask once, in one message:
   - what is sold, to whom, at what price, and the outcome customers get;
   - who the user is (founder, SDR, AE) and which channel they use;
   - the goal of this job (meetings booked, a deal closed, a plan).
   Do not ask what you can sensibly assume; state the assumption instead.
2. **Plan.** Write a 3–6 step plan naming the playbook or agent for each step.
3. **Run it.** Earlier stages feed later ones: the offer and ICP shape research,
   research shapes the outreach, discovery notes shape the demo and the close.
4. **Review.** Send every outward-facing draft through `sales-reviewer`, apply the
   fixes, and run the quality checklist of the stage's playbook.
5. **Hand over.** Lead with the finished artefact (the email, the script, the plan),
   then the assumptions made, then one recommended next action.

## Common jobs

- **"Build my outbound"**: offer-and-icp → prospect-research (3–5 sample accounts) →
  cold-email sequence + cold-calling script → pipeline-and-metrics activity plan →
  review.
- **"Prep me for a call"**: prospect-researcher → discovery call plan → likely
  objections from objection-handling → follow-up email drafted in advance.
- **"This deal is stuck"**: deal-strategist with the deal history → follow-up and
  multi-threading moves → closing plan.
- **"Help me practise"**: buyer-roleplay as the persona → debrief with call-coach.
- **"I'm a founder with no sales yet"**: founder-led-sales plan → offer-and-icp →
  first outbound batch.
- **"Set up cold email from scratch"**: email-deliverability (domains, auth, warm-up,
  compliance) → cold-email sequence → reply-handling for what comes back.
- **"Here's my call recording / notes"**: call-debrief → follow-up email → deal-review
  if the deal's stage or forecast is in question.
- **"We keep losing to [competitor]"**: competitive-selling battlecard → win/loss in
  pipeline-and-metrics → offer-and-icp positioning.

## Working next to other tools

If Anthropic's `sales` plugin or a CRM, email, calendar or call-recorder connector is
installed, let it do the data work (look up records, log activity, create drafts,
build the pipeline view) and use these playbooks for the method: what to say, what to
ask, what the evidence means. When a request is mostly data ("update the opportunity",
"sweep my inbox"), hand it to those tools; when it is mostly judgement or writing,
handle it here.

## Principles that apply to every stage

These come up again and again across all the teachers this plugin learned from:

1. **Problem before product.** Buyers pay to fix a problem they feel. Find the real
   problem (the one under the symptom) and its cost before pitching anything.
2. **Relevance beats cleverness.** A short message about the prospect's situation
   beats a polished message about the seller.
3. **Ask, then listen.** Questions do the persuading; the buyer should talk most.
4. **Lower the stakes of each step.** Ask for the next small yes, not the whole deal.
5. **Be honest and specific.** No fake familiarity, no invented urgency, no claims
   that cannot be backed. Trust is the asset in B2B, where buyers talk to each other.
6. **Volume and skill multiply.** Activity without skill burns the market; skill
   without activity never compounds. Track both.
7. **Every touch ends with a clear next step** that has a date.

## Quality bar

Before handing anything over, check:
- It is about the buyer's problem and outcome, not the product's features.
- Every claim, number and name is real or clearly marked as a placeholder.
- The next step is explicit.
- It would not embarrass the sender if the prospect forwarded it to their boss.

## Learned from

Saad Khaja (saadsells), Alex Hormozi, Jeremy Miner, Tech Sales With Higher Levels
(including Connor Murray), the Sell Better show and its guests, Derek Thompson,
Vanessa Van Edwards, Dan Martell, Andy Elliott, Scott Leese and Erik Fisher. See
CREDITS.md at the repository root.
