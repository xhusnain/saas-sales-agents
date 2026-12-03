# SaaS Sales Agents

A Claude Code plugin that turns Claude into a B2B and SaaS sales team: a lead that
plans the work, specialist agents that research, write, coach and review, and
thirteen detailed playbooks covering every stage from the offer and the first cold
touch to closing and renewal.

The playbooks were distilled from hundreds of hours of public teaching by working
sellers and sales leaders (see [CREDITS.md](CREDITS.md)). They are specific: call
flows with branches, email skeletons, question banks, objection handling, activity
math, and the places where the experts disagree, each with a default for B2B and SaaS.

## Install

In Claude Code:

```
/plugin marketplace add xhusnain/saas-sales-agents
/plugin install saas-sales-agents@saas-sales-agents
```

Then just ask, for example:

- "Build my outbound for a scheduling SaaS for dental clinics, $200/month"
- "Research Acme Logistics and write a 4-touch sequence to their VP Ops"
- "Write a cold call script for my product and drill me on it"
- "Here's my discovery call transcript. How did I do?"
- "They said it's too expensive. What do I say?"
- "This deal went quiet after the demo. What now?"
- "I'm a technical founder with zero customers. Plan my first 30 days of selling."
- "How many calls a day do I need to hit $40k new MRR this quarter?"

## What's inside

### Playbooks (skills)

| Skill | Covers |
|---|---|
| `sales-team` | The lead: plans multi-stage jobs and routes them |
| `offer-and-icp` | Ideal customer profile, triggers, list building, the offer, guarantees, positioning |
| `prospect-research` | Account and contact research, the "why now", the personalised angle |
| `cold-email` | Cold email, LinkedIn and DMs, sequences, draft review and rewrite |
| `cold-calling` | Openers, first resistance, gatekeepers, voicemail, booking; script, coach and drill modes |
| `discovery` | Agendas, question sequences, root problems, cost of inaction, qualification |
| `demo` | Demos tied to discovery, tailoring, next steps |
| `objection-handling` | A general method plus a bank of specific objections |
| `closing` | Pricing, proposals, negotiation, mutual action plans |
| `follow-up` | Silence, no-shows, stalled deals, ghosting, multi-threading |
| `sales-psychology` | Tonality, rapport, trust, listening, influence without manipulation |
| `founder-led-sales` | First customers, founder outbound, first hire, early pricing, PLG vs sales-led |
| `pipeline-and-metrics` | Activity math, benchmarks, routines, pipeline review, team building, AI workflows |
| `retention-and-expansion` | Onboarding handoff, first value, upsell, referrals, case studies |

### Agents

| Agent | Does |
|---|---|
| `prospect-researcher` | Researches a company and contact; returns a brief with a why-now and an angle |
| `outreach-writer` | Writes emails, LinkedIn messages, follow-ups and sequences |
| `call-coach` | Writes call scripts and plans; scores calls you describe or paste |
| `deal-strategist` | Diagnoses a live deal and gives the next moves with wording |
| `buyer-roleplay` | Plays a sceptical buyer for practice, then debriefs you |
| `sales-reviewer` | Scores any sales copy against the playbooks and returns fixes |

## Principles

- **Problem before product.** Find the real problem and its cost before pitching.
- **Honest selling only.** No fake familiarity, invented urgency or claims you can't
  back up. The playbooks flag tactics from the sources that cross that line.
- **B2B and SaaS first.** Material from consumer or one-call-close selling is
  adapted, or marked when it only fits those settings.
- **Numbers are attributed.** Every benchmark names who claimed it.

## Repository layout

```
.claude-plugin/   plugin.json, marketplace.json
agents/           the six specialist agents
skills/<name>/    SKILL.md plus references/ for longer libraries
scripts/          the tools used to collect and prepare source material
```

Source transcripts are not part of this repository.

## Contributing

Issues and pull requests are welcome, especially field results ("this opener got X%
in Y market") and corrections. Keep contributions in your own words and credit the
person whose method you describe.

## License

MIT. See [LICENSE](LICENSE). The methods described remain credited to their teachers.
