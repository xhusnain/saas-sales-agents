---
name: sales-context
description: 'Use whenever the user tells Claude what they sell, who they sell to, their pricing, proof points, competitors or voice, or asks to set up, remember or update sales context. Saves it to .agents/sales-context.md, which every sales playbook reads first so no skill asks twice. Also use when a sales task lacks basic facts about the product. Never invents customers or results. For working out the ICP or offer itself, see offer-and-icp.'
---

# Sales context

Every playbook in this plugin needs the same facts: what is sold, to whom, why they
buy, what proof exists, how the seller writes. This skill collects them once, saves
them to `.agents/sales-context.md` in the project root, and keeps the file current.
Other skills read the file first and only ask for what is missing.

## How to use this skill

1. **Look for existing context, in this order:**
   - `.agents/sales-context.md` (ours)
   - `.agents/product-marketing.md` (written by other marketing skill packs): reuse
     its product, audience and positioning sections rather than asking again
   - a README, pitch deck, website copy or pricing page the user points to
2. **Fill the gaps with one short interview.** Ask only for what is missing, grouped in
   one message. Offer to draft answers from the user's website or docs instead.
   Never block work on it: if the user wants to go straight to a task, collect the two
   or three facts that task needs and save those.
3. **Write or update the file** using the template below. Mark anything inferred
   `[ASSUMED]`, and anything only for internal use `[INTERNAL]`.
4. **Show the user what changed** (a short diff-style summary) and add a line to the
   changelog.
5. **Keep learning.** When a later task produces a result worth keeping (an opener
   that got replies, an objection heard three times, a lost-deal reason), offer to add
   it to the Learnings table.

## Rules
- Store facts, not secrets: no passwords, API keys, personal phone numbers or
  customer data beyond company names the user is allowed to cite.
- Proof points must be real. Each one says whether it may be used with prospects
  (`public`) or only to inform strategy (`internal`).
- Keep it under about 300 lines; link to longer documents rather than pasting them.
- If the file and the user disagree, the user's latest statement wins: update the file.

## Template: `.agents/sales-context.md`

```markdown
# Sales context
Version: 1   Last updated: [YYYY-MM-DD]

## Product
- What it is (one sentence):
- The outcome customers get (in their words):
- How it works, in 3 bullets:
- What it does NOT do (honest limits):

## Pricing and terms
- Plans and list prices:
- Typical first-deal size and term:
- Discount policy (who can approve what): [INTERNAL]
- Trial / pilot policy:

## Ideal customer profile
- Company: industry, size, geography, tech, other hard filters
- Buyer roles: economic buyer / champion / users / blockers
- Triggers that make them buy now:
- Bad-fit signals (disqualify):

## Problems we solve
| Problem (buyer's words) | Cost of leaving it | How we fix it | Proof |
|---|---|---|---|

## Proof points
| Claim | Evidence | Use: public / internal |
|---|---|---|

## Competitors and alternatives
| Alternative (incl. do nothing, build it, spreadsheets) | Where they win | Where we win |
|---|---|---|

## Common objections (with what has worked)

## Voice
- How we write (3 adjectives, banned words, sign-off):
- Sample of an email the user liked:

## Channels and setup
- Seller role (founder / SDR / AE), channels used, sending domains, CRM:

## Learnings
| Date | What we learned | Evidence | Applies to |
|---|---|---|---|

## Changelog
- [YYYY-MM-DD] v1 created
```

## Quality checklist
- Every section either filled, marked `[ASSUMED]`, or explicitly empty.
- No invented proof points, customers or numbers.
- Internal-only items marked.
- Changelog updated.

## Related playbooks
- `offer-and-icp`: to work out the ICP, offer or positioning when they are unclear.
- `prospect-research`: uses the ICP and triggers to research accounts.
- `cold-email` and `cold-calling`: use the problems, proof and voice.
- `sales-team`: runs multi-step jobs on top of this file.

## Learned from
The shared-context convention is common practice across Claude skill packs; the
template is our own.
