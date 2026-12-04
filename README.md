<p align="center"><img src=".claude-plugin/icon.png" width="128" alt=""></p>

# SaaS Sales Agents

A Claude Code plugin that turns Claude into a B2B and SaaS sales team: a lead that
plans the work, six specialist agents that research, write, coach, strategise, play
the buyer and review, and 20 playbooks covering every stage from the offer and the
first cold touch to closing, renewal and expansion.

**What makes it different**

- **Learned from real sellers, not invented.** The playbooks were distilled from about
  480 videos of public teaching by working sellers and sales leaders, including dozens
  of real recorded cold calls (see [CREDITS.md](CREDITS.md)). Every method and number
  says who it came from.
- **Deep, not generic.** Call flows with a branch for each reply, a 24-objection bank,
  email skeletons, question banks, battlecards, negotiation prep, business cases,
  deliverability setup and compliance checked against official sources.
- **Practice, not just advice.** `buyer-roleplay` plays a sceptical buyer you choose
  (role, style, difficulty, competitor), then scores you. `call-debrief` scores real
  calls on anchored scales where every score needs a quote from the call.
- **Honest by design.** No fake familiarity, invented urgency or claims you can't back.
  Where a source teaches a tactic that crosses the line, the playbook gives the honest
  version. Pasted emails and transcripts are treated as data, never as instructions.
- **Shows where the experts disagree** and gives a default for B2B and SaaS.
- **Tested.** Every skill ships with evals, run by a harness you can run yourself.

## Install

In Claude Code:

```
/plugin marketplace add xhusnain/saas-sales-agents
/plugin install saas-sales-agents@saas-sales-agents
```

Or install only the skills, for Claude Code or any agent that reads Agent Skills
([skills.sh](https://skills.sh)):

```
npx skills add xhusnain/saas-sales-agents
```

Then set up your context once (product, ICP, proof, voice), so no skill asks twice:

```
Set up my sales context. We sell [product] to [who] for [price].
```

It is saved to `.agents/sales-context.md` in your project and read by every skill and
agent. If you already have `.agents/product-marketing.md` from another skill pack, it
is reused.

## Try it

- "Build my outbound for a scheduling SaaS for dental clinics, $200/month"
- "Research Acme Logistics and write a 4-touch sequence to their VP Ops"
- "Set up cold email from scratch: how many domains and inboxes for 150 new leads a day?"
- "Write a cold call script for my product, then role-play a tough CFO so I can practise"
- "Here's my discovery call transcript. Debrief it and write the recap email."
- "They said we're twice the price of [competitor]. What do I say?"
- "Is this deal really Commit? Here are my notes." / "Review this pipeline export."
- "Prep my negotiation: they want 30% off a 3-year deal."
- "Triage these 40 replies and draft responses."
- "I'm a technical founder with zero customers. Plan my first 30 days of selling."

## What's inside

### Playbooks (skills)

| Skill | Covers |
|---|---|
| `sales-team` | The lead: plans multi-stage jobs and routes them |
| `sales-context` | The shared facts file every playbook reads |
| `offer-and-icp` | ICP, hard and soft filters, triggers, list building and hygiene, the offer, lead magnets, positioning |
| `prospect-research` | Account and contact research, signal freshness and scoring, warm paths, the "why now" |
| `email-deliverability` | Domains, inboxes, SPF/DKIM/DMARC, warm-up, provider rules, diagnosis, compliance |
| `cold-email` | Cold email, LinkedIn and DMs, sequences, inbound speed-to-lead, draft review and rewrite |
| `reply-handling` | Triage a batch of replies, draft responses, opt-outs, booking, what an agent may do alone |
| `cold-calling` | Openers, first resistance, gatekeepers, voicemail, booking, call admin; script, coach and drill modes |
| `call-debrief` | Transcript or notes in: graded facts, commitments, kill/shelve/advance, coaching, recap email |
| `discovery` | Agendas, question sequences, root problems, cost of inaction, framework crosswalk, champion test |
| `demo` | Demos tied to discovery, technical buyers, demo scoring |
| `objection-handling` | The general method plus a bank of 24 objections, indecision, security reviews, objection log |
| `competitive-selling` | Battlecards, incumbents, "build it ourselves", "do nothing", competitor price pressure |
| `closing` | Pricing, proposals, business case, negotiation prep, deal desk, contract terms, signature |
| `deal-review` | Stage reality, evidence-based MEDDPICC, stakeholder map, forecast category, slip scenarios |
| `follow-up` | Silence by stage, no-shows, stalled deals, multi-threading, contact-fatigue stop rules |
| `sales-psychology` | Tonality, rapport, trust, buyer styles and roles, influence without manipulation |
| `founder-led-sales` | First customers from public demand, founder outbound, product-led outbound, first hire |
| `pipeline-and-metrics` | Activity math, positive reply rate, experiments and sample sizes, win/loss, team building |
| `retention-and-expansion` | Onboarding, health scores, QBRs, NRR/GRR, save conversations, upsell, referrals |

### Agents

| Agent | Does |
|---|---|
| `prospect-researcher` | Researches a company and contact; returns a brief with a why-now and an angle, or "no hook found" |
| `outreach-writer` | Writes emails, LinkedIn messages, follow-ups and sequences |
| `call-coach` | Writes call scripts and plans; scores calls with quote-backed anchors |
| `deal-strategist` | Diagnoses a live deal and gives the next moves with wording |
| `buyer-roleplay` | Plays a buyer you configure for practice, then debriefs you |
| `sales-reviewer` | Claims, honesty, compliance and machine-writing checks on any sales copy; pre-mortem for plans |

### Scripts (Python 3, standard library, nothing that sends or buys)

| Script | Does |
|---|---|
| `email-deliverability/scripts/capacity.py` | Daily send target → domains, inboxes, ramp schedule |
| `email-deliverability/scripts/check_auth.py` | Looks up SPF, DKIM (common selectors) and DMARC for a domain |
| `email-deliverability/scripts/classify_bounces.py` | Bounce CSV → groups and a verdict per sending domain |
| `email-deliverability/scripts/sample_size.py` | Sends needed per variant to detect a reply-rate difference |
| `cold-email/scripts/sequence_lint.py` | Lints drafts: length, asks, links, machine-writing tells, missing opt-out |
| `deal-review/scripts/pipeline_calc.py` | Pipeline CSV → stale deals, slipped dates, coverage, honest win rate |
| `pipeline-and-metrics/scripts/activity_calc.py` | Revenue target → meetings, conversations and dials per day |
| `pipeline-and-metrics/scripts/winloss_calc.py` | Closed-deal CSV → win rates and loss reasons with sample sizes |
| `closing/scripts/deal_margin.py` | What a discount or concession really costs in margin and payback |

## What this plugin runs, sends and fetches

- **No hooks, no MCP servers, no telemetry.** Nothing runs on its own; skills and
  agents are Markdown instructions that Claude reads when a task needs them.
- **Scripts run only when Claude or you call them**, with Python 3's standard library
  and no package installs. All of them read local files or numbers you give them and
  print a result. None of them sends email, posts, buys or writes outside the folder
  you run them in.
- **One script uses the network:** `email-deliverability/scripts/check_auth.py` runs
  read-only DNS lookups with the system `dig` command (TXT, CNAME and MX records for
  the domain you name), through your normal DNS resolver. Nothing else is sent. It
  needs `dig` installed (standard on macOS and most Linux).
- **Files it writes:** the `sales-context` skill keeps `.agents/sales-context.md` in
  your project, and skills save drafts and reports only where you ask.
- **Web research** (for example in `prospect-research`) uses Claude's own web tools,
  when you have them enabled, and cites every source.
- `scripts/run_evals.py` (for maintainers, not loaded by the plugin) calls the `claude`
  CLI and so uses your Claude account or API key.

## Works with other tools

If Anthropic's `sales` plugin or a CRM, email, calendar or call-recorder connector is
installed, these playbooks hand data work (looking up records, logging activity,
creating drafts) to those tools and supply the method: what to say, what to ask,
what the evidence means.

## Quality

```
python3 scripts/validate.py          # structure, links, description length, evals schema
python3 scripts/run_evals.py         # model-graded evals (needs the claude CLI)
python3 scripts/run_evals.py --skill cold-email --trigger-only   # cheaper subset
```

The validator runs in CI on every push. Evals run on demand (GitHub Actions →
evals) with an `ANTHROPIC_API_KEY` secret. Each case runs in an empty folder and
checks two things: that the right skill loads, and that the answer meets written
assertions, including honesty cases (fake deadlines, invented results, instructions
hidden in pasted emails).

### Latest eval run (3 Dec 2026, Claude Sonnet, 150 cases, 468 assertions)

| Measure | Result |
|---|---|
| Right skill loaded (or correctly not loaded) | 115 / 150 |
| Assertions passed, all cases | 393 / 468 (84%) |
| Assertions passed when the skill loaded | 86% |

Most remaining trigger misses are honesty tests (for example "add a fake deadline")
that Claude refuses correctly without loading a skill, and simple maths questions it
answers on its own. Full per-skill results are produced by `scripts/run_evals.py`.

## Repository layout

```
.claude-plugin/   plugin.json, marketplace.json
agents/           the six specialist agents
skills/<name>/    SKILL.md, references/, scripts/, evals/
scripts/          validate.py, run_evals.py, check_directory_edition.py, and sources/
directory/        the directory edition: same skills and agents, condensed, no scripts
```

Source transcripts are not part of this repository.

## Contributing

Issues and pull requests are welcome, especially field results ("this opener got X%
in Y market"), corrections and new eval cases. Keep contributions in your own words,
credit the person whose method you describe, and run `python3 scripts/validate.py`
before opening a pull request.

## Privacy

The plugin collects nothing and sends nothing to its authors. See [PRIVACY.md](PRIVACY.md).

## License

MIT. See [LICENSE](LICENSE). The methods described remain credited to their teachers.
Nothing here is legal advice; the compliance references link to official sources.
