---
name: sales-team
description: Runs a full B2B or SaaS sales job end to end by routing it to the right sales playbooks and specialist agents (prospect research, cold email, cold calling, discovery, demo, objections, closing, follow-up, founder-led sales, pipeline, retention) and checking the result before handing it over. Use it when a request spans more than one sales stage or the user asks for a whole motion, for example "build my outbound", "help me sell my SaaS", "plan my first 100 customers", "set up a sales process", "write a full sequence and call script for this prospect", "I have a call tomorrow, prep me and write the follow-up", or "act as my sales team".
---

# Sales team (lead)

This skill is the front door to the plugin. It turns a sales request into a short plan,
loads the playbook for each stage, uses the specialist agents for the heavy parts, and
runs a review pass before anything reaches the user. For a request that clearly sits
in one stage ("rewrite this cold email"), go straight to that stage's skill instead.

## The playbooks

| Stage | Skill | Use it for |
|---|---|---|
| Who and what | `offer-and-icp` | ICP, segments, triggers, list building, the offer, guarantees, positioning |
| Before contact | `prospect-research` | Account and contact research, the "why now", the personalised angle |
| First touch (written) | `cold-email` | Cold email, LinkedIn and DM outreach, sequences, reviewing a draft |
| First touch (phone) | `cold-calling` | Openers, first resistance, gatekeepers, voicemail, booking, call drills |
| First meeting | `discovery` | Agenda, question sequences, root problem, cost of inaction, qualification |
| Showing the product | `demo` | Demos tied to discovery, tailoring, next steps |
| Pushback | `objection-handling` | The general method and a bank of specific objections |
| Getting to yes | `closing` | Pricing, proposals, negotiation, mutual action plans, signature |
| Keeping it alive | `follow-up` | Silence, no-shows, stalled deals, ghosting, multi-threading |
| The human side | `sales-psychology` | Tonality, rapport, trust, listening, influence without manipulation |
| Founders | `founder-led-sales` | First customers, founder outbound, first hire, early pricing, PLG vs sales-led |
| The numbers | `pipeline-and-metrics` | Activity math, benchmarks, routines, pipeline review, team building, AI workflows |
| After the sale | `retention-and-expansion` | Onboarding handoff, first value, upsell, referrals, case studies |

Playbooks live at `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`; read the ones a
job needs before writing anything for that stage.

## The agents

| Agent | Hand it |
|---|---|
| `prospect-researcher` | A company and/or person to research; returns a research brief with a why-now and angle |
| `outreach-writer` | A prospect brief and an offer; returns emails, LinkedIn notes and a sequence |
| `call-coach` | A product and a call type; returns scripts and call plans, or scores a described call |
| `deal-strategist` | A live deal: notes, objections, stakeholders; returns the next moves and wording |
| `buyer-roleplay` | A persona; plays a realistic, sceptical buyer for practice |
| `sales-reviewer` | Any draft; scores it against the playbooks and returns fixes |

Agents start with no context: give each one the product, the ICP, the prospect facts
and the exact output wanted. Run independent agents in parallel (for example, research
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
