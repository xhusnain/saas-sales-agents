# Deal desk: discount economics, approvals, contract terms

Read when a discount is requested, terms are non-standard, redlines arrive, or someone asks "can I approve this?". General commercial practice, not legal advice; check your own counsel. The output is a recommendation and the name of who signs it off, never "approved".

## 1. The numbers (work them by hand)

**Inputs:** list price per year L, headline discount d, gross margin at list g (or yearly cost to serve C = L × (1 − g)), term in years T, free months F, billing (annual / quarterly / monthly / upfront, in advance), payment days, acquisition cost (CAC) if known, cost of capital (default 10% a year).

| Output | Formula |
|---|---|
| Effective price per year | P = L × (1 − d) |
| Contract value | P × T × (months − F) ÷ months; at list: L × T |
| Average revenue per year R | contract value ÷ T |
| Margin per year | list: L − C; deal: R − C. Margin % = (R − C) ÷ R |
| Share of margin dollars removed | ((L − C) − (R − C)) ÷ (L − C); with no free months this is d ÷ g |
| Payback on CAC (months) | CAC ÷ ((R − C) ÷ 12); none if margin ≤ 0 |
| Effective discount incl. terms | 1 − (present value of the deal's cash ÷ present value of list price on standard terms, e.g. annual in advance, net 30) |

**Present value of cash:** each invoice is discounted by (1 + monthly rate)^months until paid, where monthly rate = (1 + yearly rate)^(1/12) − 1 and "months until paid" = billing month + payment days ÷ 30.4. Free months come off the first invoices.

**Concession equivalents:** price each ask (payment +30 or +60 days, monthly billing, extra free months; whole-term prepayment is a gain) as 1 − PV with the change ÷ PV without, so trades are like for like.

Margin removed by 10 / 20 / 30% off (arithmetic, not a benchmark): at 85% margin 11.8 / 23.5 / 35.3%; at 80% 12.5 / 25 / 37.5%; at 70% 14.3 / 28.6 / 42.9%; at 60% 16.7 / 33.3 / 50%.

**Flags:** margin zero or negative (not without finance); margin below floor; effective discount above ceiling; payment over 60 days; free months stacked on a discount; payback past 24 months.

**Renewal base:** a discount lowers every renewal. Prefer gives that end (ramp, one-time onboarding credit, free months). If a permanent discount is given, write list price and discount separately so renewal starts from list. Trade, never give (Finch, Hormozi).

## 2. Approval levels (template; fill in the real policy in sales-context)

Up to [x]% effective discount: rep (sees the trade) · up to [y]%: sales manager (plus margin after, competitor context) · up to [z]%: head of sales (plus strategic value) · above [z]% or margin below [floor]: finance or CEO (full §1 numbers, business reason) · any non-standard legal term: legal or founder (clause, reason, counter).

Measure the effective discount, not the headline. Stacked gives need the level of the total. Terms that bind the future (renewal caps, MFN, termination for convenience) move approval up whatever the discount. Keep an exception log; repeated exceptions are a pricing signal.

## 3. Risky terms and the usual counter

| Term | Usual counter (reviewer) |
|---|---|
| Uncapped liability or indemnity | Cap at a multiple of prior-12-month fees; carve-outs (IP, data breach) with their own higher cap (legal) |
| Cap far below fees, or excluding payments | Mutual caps; payment never capped (legal) |
| Personal data, no DPA | EU/UK GDPR Article 28(3) requires a written processor contract with set terms: offer your DPA early (legal, security) |
| Most-favoured pricing | Decline, or same product, volume, term, fixed period (founder, finance) |
| Auto-renewal, long notice, no reminder | Reasonable notice, reminder before the notice date; e.g. New York GOL §5-903 makes some such clauses unenforceable without a written reminder (legal) |
| Renewal cap or multi-year hold | Index or fixed %, limited renewals, traded for term (finance) |
| Termination for convenience | Only after the initial term, with notice, no refund of prepaid fees; or price it (founder) |
| Payment beyond your limit (net 90+) | Net 30; trade or price longer terms (§1). EU Late Payment Directive 2011/7/EU: 60-day B2B default unless expressly agreed and not grossly unfair (finance) |
| Perpetual licence back, unclear IP | Licence for the term only; you own platform and improvements, they own their data (legal) |
| Exclusivity, broad non-solicit | Decline, or narrow, mutual, time-limited (founder, legal) |
| Uncapped SLA credits, open-ended acceptance | Capped credits as sole remedy; deemed-acceptance date (legal) |
| Escrow, audits, distant venue | Escrow only for large contracts at their cost; limited audits; home or neutral law (legal, security) |

Redlines: run legal and security in parallel with evaluation (Murray); lead with your paper and a counsel-approved "positions we accept" list; review price and terms together; ask why (termination for convenience may only need a pilot exit); put agreed positions on the order form.

## 4. Deal-desk output
> **Recommendation:** [approve / approve with changes / do not approve], for [named approver] to decide.
> **Effective discount:** [x]% (headline [y]% plus terms). **Margin after:** [z]%. **Margin dollars removed:** [w]%. **Payback:** [n] months.
> **Trade received:** [term, prepay, date, reference] or "none (do not concede yet)".
> **Non-standard terms:** [each with counter and reviewer]. **Renewal impact:** [base for next renewal]. **Missing:** [inputs].

## Sources (checked 3 December 2026)
- GDPR Article 28: https://www.legislation.gov.uk/eur/2016/679/article/28 ; ICO contract guidance: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/contracts-and-liabilities-between-controllers-and-processors-multi/what-needs-to-be-included-in-the-contract/
- Late Payment Directive 2011/7/EU, Article 3(5): https://eur-lex.europa.eu/eli/dir/2011/7/oj
- New York General Obligations Law §5-903: https://www.nysenate.gov/legislation/laws/GOB/5-903

Not legal advice; check your own counsel.
