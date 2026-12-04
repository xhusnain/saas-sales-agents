---
name: retention-and-expansion
description: 'Use whenever the user works on existing customers in B2B or SaaS: onboarding and first value, account health scores, usage drops, success plans, QBRs and business reviews, renewals, churn and cancellation requests, NRR and GRR, upsell and expansion, referrals, case studies or win-back. Keeps cancellation honest (no dark patterns). Use even for a quick NRR calculation. For new deals, see closing; for a live deal''s health, see deal-review.'
---

# Retention and expansion

The cheapest revenue is from customers you have: a handoff so they never repeat themselves, a fast first win, renewal driven by usage signals, early expansion, referrals and case studies asked for at the right moment. Default B2B SaaS. Sources are thin here; service and consumer examples are flagged.

Before starting: read .agents/sales-context.md if it exists, and follow `${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md`.

## How to use

1. **Moment**: just closed, first 30-90 days, live account, near renewal, or lost.
2. **Ask only what is missing**: sold and promised; problem and target; signer, users, champion; renewal date; usage trend; complaints.
3. **Apply the section**; wording in `references/scripts-and-templates.md`; health, success plan, reviews and saves in `references/health-and-reviews.md`.
4. **Output**: who does what by when, plus ready messages or scripts with [placeholders]. Risk cases lead with hypothesis and evidence.

## 1. Churn starts in the sales conversation

- **Don't oversell** (Martell). Saad: mis-sold customers cost far more in delivery; bad clients are the salesperson's responsibility.
- **Qualify for fit**: NRR above 100% starts with selling only to people who need it (Hormozi); the eager unqualified buyer causes most problems (Saad).
- **De-scope to help adoption** (Finch): "Modules four and five now would be premature; you wouldn't use them well until month 8-12. Start with these three."
- **Free pilots are commercial from day one** (Finch): agree on the first call when and on what result it becomes paid, or it almost never converts.
- **Commitment check** (Martell's takeaway close): restate the three problems, ask if anything would stop them using it. Sincere, not pressure.

## 2. Handoff

Onboarding confirms, never re-discovers (Martell: discovery is "where all the gold is"; Leese: few, complete handoffs). The note (template in scripts): problem, target, baseline in their words; sold and explicitly not promised; stakeholders and their measures; first win and date; risks; pilot criteria. Opener (Martell): "I spoke with [rep]. You're dealing with [problems], target [X]. Let me confirm, then here's the plan." **Alignment check** (Saad): a senior person runs the first onboarding call; if sold doesn't match deliverable, realign or offer to unwind: "If you don't correct it, it's a cancer." Mis-sold promises go to the AE and manager the same day.

## 3. First value, fast

- **Churn concentrates early**: Hormozi cites hundreds of thousands of memberships on one platform: worst in month one (over 20% in every category), drops near months three and six, then ~2% a month. Consumer data: use the shape (bridges at months 1, 3, 6).
- **Early daily use predicts use** (Higher Levels: no daily use in the first three days meant never). "Affection is not retention."
- **Adoption needs a human, even in AI** (Daneshgar): the first 30-60 days decide it.

First win: one result within about seven days (Hormozi); baseline first (Saad); make the win produce proof (SaaS: a forwardable results note, permission to quote); keep early users close (Higher Levels: shared chat, founders' numbers); give them someone to complain to (Saad's calm account manager, credited with lower churn).

## 4. Retention and renewal

**Two numbers** (Hormozi): logo retention and NRR (above 100% when stayers spend more than leavers took). Fix voluntary churn, not structural (closed, merged). One fixed cohort, one window, new customers excluded: **GRR = (start - contraction - churn) ÷ start** (never above 100%); **NRR = (start + expansion - contraction - churn) ÷ start**; **logo retention = start customers remaining ÷ start customers**. Invented: 200 customers, $1,000,000 start, $150,000 expansion, $30,000 contraction, $70,000 churn, 18 lost = GRR 90%, NRR 105%, logo 91%. Report all three; show the arithmetic (definitions checked 3 December 2026 against https://www.gainsight.com/blog/net-revenue-retention and https://corporatefinanceinstitute.com/resources/valuation/nrr-meaning-calculation-guide/).

**Health score**: weighted, coverage-aware, trend over snapshot; model in `references/health-and-reviews.md`.

**Renew by signal, not calendar** (Heath, Sell Better): a hypothesis from product data, their usage as evidence.

| Signal | May mean | First move |
|---|---|---|
| Pricing-page visits (6 months to renewal) or review-site comparisons | Shopping (Heath, Gardner) | Call; open on value and goals |
| Power user's usage drops | Champion moved or lost interest | Check their job status first |
| Seats up, key usage down | New department, reorg, new champion | Who are the new users? |
| Single-threaded | One departure ends it | Contacts at 2+ levels |
| Complaints going outside | Nowhere to vent | A named person on the account |

- **Stay in touch** (Martell; Hormozi: call past customers every 6-12 months). Saad: good to clients, not friends.
- **Terms**: short auto-renewing terms with mid-term reminders (Hormozi); state auto-renewal plainly, remind before the notice window. Renewals due this year first (Murray).
- **Business reviews are their results, not your roadmap**; expansion only when green and not falling.
- **Saves**: ask what changed before offering anything, match the offer to the reason; no hidden cancel path, obstruction, or deep discount on first ask (it teaches threats).

## 5. Expansion

- **Land and expand doesn't expand itself** (Finch). From month two: one introduction per landed-team member; tell the champion before going around them; share first-team results.
- **Ask mid-flight** (Hormozi): at the end only, about a third take the next step; at halfway, two-thirds and end, half to two-thirds. SaaS: at the first milestone and mid-term.
- **Upgrade path** (Hormozi): if 20% of a cheap tier leaves but 10% take a much larger upgrade, revenue grows. **Prescribe, don't push**: remove unused add-ons, add the one module their goals need.
- **Their own facts** (Finch): two engineers in two years hadn't solved it, so "we'll hire one" fails.
- **New scope is a contract change** (Saad). Four or five sign-ups from one company: call (Finch). Discounts only for prepayment, term or a case study (Hormozi, Finch).

## 6. Referrals

Hormozi: 20-30% of his sales; Martell: asking alone adds ~30% (both unsourced). Ask at high trust (after signature, first "wow", a big win; "anyone else?" after a name) for one or two names, intro now, wording supplied, permission to use their name. Give standing, not cash, e.g. priority onboarding for the person introduced (Hormozi). Unbooked cold call: "Who would this be relevant to, if not you?" (Saad). Referred buyers still get full discovery.

## 7. Testimonials and case studies

Ask every successful customer, video first (Finch). Proof for exactly what you claim (Saad). Trade the last discount points: "the extra 5% only with a video testimonial and write-up in two months" (Finch; Daneshgar did the same per new industry). Quantify early (Finch's retention up 25% belonged at minute one). Problem, change, measured result, quote; a library by industry.

## 8. Win-back

Churned customers first: call, acknowledge, re-pitch on what they valued (Cuban via Van Edwards). Lost to cheaper (Saad): "providers who cut fees often can't support you later; call me if that matters"; returners stay. Reactivation (Hormozi): monthly 2-3 emails; he claims 20-30% added revenue. Stale trials, closed-lost and moved champions are pipeline (Finch; Higher Levels; Sell Better).

## Defaults where experts disagree

Annual with clear auto-renewal, multi-year only for price. Referrals lightly at signature, properly at the first measured win. Guarantee process, not outcome (Hormozi vs Saad). Land smaller, raise the next step at the first measured success (Finch vs Hormozi).

## Quality checklist

- [ ] One owner and date per action; handoff in their words incl. not promised; baseline and dated first win.
- [ ] Risk calls from hypothesis and evidence, never creepy; expansion with the champion's knowledge; asks small and worded.
- [ ] Numbers attributed; consumer and service examples flagged; placeholders not real names.
- [ ] No pressure; cancellation easy; saves name reason and matched offer; health shows weights, coverage, trend; retention maths on one cohort.

## Related playbooks

`deal-review` · `closing` (renewal or expansion price talks) · `follow-up` (silent contacts, closed-lost) · `pipeline-and-metrics` (NRR, GRR reporting) · `objection-handling`.

## Learned from

Alex Hormozi ($100M Sales Team and Scale or Fail); Eric Finch and Connor Murray (Tech Sales With Higher Levels) with guest David Daneshgar; Saad Khaja (saadsells); Dan Martell, Andy Elliott, Erik Fisher, Scott Leese, and Mark Cuban as described by Vanessa Van Edwards (expert interviews); Sell Better (Daily Sales Show) reps, especially Heath and Gardner. General customer-success practice for the health score, success plan, business review and save conversation (no single named source).
