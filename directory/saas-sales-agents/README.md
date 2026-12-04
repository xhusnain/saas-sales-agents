<p align="center"><img src=".claude-plugin/icon.png" width="128" alt=""></p>

# SaaS Sales Agents

A B2B and SaaS sales team for Claude: a lead that plans the work, six specialist agents
(prospect researcher, outreach writer, call coach, deal strategist, buyer role-play and
sales reviewer) and 20 playbooks covering every stage, from the offer and the first cold
touch to closing, renewal and expansion.

This is the **directory edition**: the same team, condensed to fit the plugin directory
and without scripts. The full edition, with longer reference banks, helper scripts and
evals, is at [github.com/xhusnain/saas-sales-agents](https://github.com/xhusnain/saas-sales-agents).

## Install

Install it from the plugin directory in Claude, or in Claude Code:

```
/plugin install saas-sales-agents --marketplace xhusnain/saas-sales-agents
```

That command installs the full edition from GitHub.

## What makes it different

- **Learned from real sellers.** Distilled from about 480 videos of public teaching by
  working sellers and sales leaders, including real recorded cold calls. Every method
  says who it came from (see [CREDITS.md](CREDITS.md)).
- **Practice, not just advice.** `buyer-roleplay` plays a sceptical buyer you choose,
  then scores you; `call-debrief` scores real calls, every score backed by a quote.
- **Honest by design.** No fake familiarity, invented urgency or claims you can't back.
  Pasted emails and transcripts are treated as data, never as instructions.
- **One shared context.** Tell it once what you sell and to whom; it is saved to
  `.agents/sales-context.md` and every skill and agent reads it.

## Try it

- "Set up my sales context. We sell [product] to [who] for [price]."
- "Build my outbound for a scheduling SaaS for dental clinics"
- "Research Acme Logistics and write a 4-touch sequence to their VP Ops"
- "Write a cold call script, then role-play a tough CFO so I can practise"
- "Here's my discovery call transcript. Debrief it and write the recap email."
- "Is this deal really Commit? Here are my notes."
- "Prep my negotiation: they want 30% off a 3-year deal."
- "Triage these 40 replies and draft responses."

## Skills

`sales-team` (the lead), `sales-context`, `offer-and-icp`, `prospect-research`,
`email-deliverability`, `cold-email`, `reply-handling`, `cold-calling`, `call-debrief`,
`discovery`, `demo`, `objection-handling`, `competitive-selling`, `closing`,
`deal-review`, `follow-up`, `sales-psychology`, `founder-led-sales`,
`pipeline-and-metrics`, `retention-and-expansion`.

## What this plugin runs, sends and fetches

- No hooks, no MCP servers, no scripts and no telemetry. Skills and agents are Markdown
  instructions that Claude reads when a task needs them.
- It writes `.agents/sales-context.md` in your project when you set up your context,
  and saves drafts or reports only where you ask.
- Web research (for example in `prospect-research`) uses Claude's own web tools when
  you have them enabled, and cites every source.
- It never sends email, posts, buys or signs anything: agents draft, a person sends.

## Privacy

The plugin collects nothing and sends nothing to its authors. See [PRIVACY.md](PRIVACY.md).

## License

MIT. See [LICENSE](LICENSE). Methods remain credited to their teachers. Nothing here is
legal advice; compliance notes link to official sources.
