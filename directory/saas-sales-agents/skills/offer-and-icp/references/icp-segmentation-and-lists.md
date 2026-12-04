# ICP, segmentation and lists: procedure

**Won-deal table** (last 12-24 months): sub-sector, size band, region, who initiated / championed / signed, prior tool, trigger, deal size, cycle, discount, retention since (a churning segment is not ICP however easily it signs). Repeat for losses and churn. Hormozi: re-aim at the ~25% of customers producing most profit. **Ladder** (Finch): industry -> sub-sector -> size -> exact title -> tech or skill tag -> trigger; per persona note how success is measured, initiatives owned, what's in it for them. Region changes who decides: US mid-to-senior managers often have authority, much of Asia needs VP level (Harini); Saad sells home market first. Saad writes the persona as one person (title, location, salary, where they spend time). **Disqualifiers**: hard = don't pursue (no budget path, unsolvable, locked contract); soft = change the motion (nurture, self-serve, redirect).

**Segment score anchors** (Margaret): 1 = nice-to-have, no budget, shrinking, a handful, unfindable, nothing special; 3 = tolerated, budget elsewhere, flat, hundreds, findable with effort, some proof; 5 = bleeding and visible to the boss, budget line, growing, thousands (or few but very large), direct dials, niche case studies. Avoid markets of interchangeable vendors and price shoppers (Hormozi).

**Account models** (pick one): Harini's 1-20 signal score (under 10 marketing nurture; 10-15 warm on LinkedIn 1-2 weeks then 3-4 messages; top one-to-one); Chan's fit-plus-intent tiers, tier 1 called first; Murray warns over-personalising means never touching most of the territory. Inherited territory (Murray): renewals, open opportunities, installed base, then net-new A/B/C.

**Lists** (Murray): one per exact title per industry, split by trigger, ~100 each, one template and opener per list; he credits this with taking a rep from 25 to 100 quality dials a day. Exclude customers, open opportunities, board and investors, anyone contacted in 6-8 weeks; recycle after 6-8 weeks; add 5-10 accounts a day (Rickman). Look-alikes of every new win (Aitken, Michael). Own pools (closed-lost, stalled trials, old downloads, moved champions) each get their own message (Finch, Murray). Data (Saad; not endorsements): cheap databases (Apollo, Lusha) to start, coverage varies by country; waterfall enrichment is pricier, more accurate for UK and US; buy direct dials. Wrong numbers = data problem; can't find the people = targeting problem (Saad). Don't automate before a message works by hand (Finch, Mahrle).

## Clean before you send (general practice; stop-lines in `email-deliverability`)

| Result | Action |
|---|---|
| Valid | Send |
| Invalid | Remove, suppress, note the source |
| Catch-all | Dedicated checker or small separate batch; never full volume |
| Unknown | Re-verify in a few days |
| Role (info@) / disposable | Remove (report role apart from catch-all) |
| Trap or abuse | Remove, suppress, question the source |

A list over a quarter old is unverified. **Calendar**: each campaign verify, de-dup, suppress, ~3 contacts per company max, drop junk titles; daily suppress hard bounces and unsubscribes in every tool; weekly retry soft bounces a few times, then hard; monthly re-verify catch-all, unknown and 30+ days; quarterly refresh titles, purge two quarters of silence, re-check lost accounts that grew into ICP; yearly drop the worst provider.

**De-dup keys**: email (lowercased) > normalised LinkedIn URL > name + root domain > international phone > name + title + location with a human check. Companies by root domain; keep the newest verified record, one owner.

**Suppression list** (one, every tool): objected or unsubscribed permanently; hard bounce until a new verified address; "not interested" 6-12 months, then only with a new reason; customers and open deals routed to the owner; competitors, partners, investors always unless the user decides otherwise; contacted in 6-8 weeks until recycle. Store only email (or hash), reason, date. The UK ICO says keeping a suppression list after an objection is how you honour it, not direct marketing, so suppress rather than delete. Not legal advice.

**Enrichment order**: de-dup and suppress; hard filters, most selective first; contacts only at passing companies; enrich missing fields only; verify only rows with email; AI research only on verified in-ICP rows (`prospect-research`); phones last. Clean merge fields: casual company name, no all-caps, no "Info" first names.

**Testing a segment**: ~100 people, one message, one variable at a time (Finch). Judge on qualified opportunities and deal size: Buckley's 56-meeting month produced few deals; many meetings, few opportunities = list problem; small deals = targeting (Murray). Keep a deal-blocker ledger with pipeline value (Leese).

Sources (checked 3 December 2026): https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/direct-marketing-guidance/respect-peoples-preferences ; https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/direct-marketing-checklist/
