# Deal desk: discount economics, approvals and contract terms

Read when a discount is requested, a deal has non-standard terms, procurement or legal sends redlines, or someone asks "can I approve this?". This file is general commercial practice for SaaS sellers, not legal advice; check your own counsel before agreeing to any contract term.

**The stance:** the output of a deal-desk check is a recommendation and the name of who must sign it off. It is never "approved". People approve; agents draft (working-rules §8).

## 1. What a discount does to margin

With a fixed cost to serve, a discount comes entirely out of gross margin. So the share of margin dollars a discount removes is larger than the discount itself:

**Share of gross-margin dollars removed = discount ÷ gross margin at list**

| Gross margin at list | 10% off removes | 20% off removes | 30% off removes |
|---|---|---|---|
| 85% | 11.8% | 23.5% | 35.3% |
| 80% | 12.5% | 25.0% | 37.5% |
| 70% | 14.3% | 28.6% | 42.9% |
| 60% | 16.7% | 33.3% | 50.0% |

(Arithmetic, not a benchmark.) Show this line on every discount request. A rep who says "it's only 20%" on an 80% margin product is giving away a quarter of the margin.

**Terms cost money too.** Longer payment terms, monthly instead of annual billing and free months all reduce the value of the deal even when the headline price stays the same. `scripts/deal_margin.py` converts each into an equivalent discount and adds them up, so a buyer asking for "net 90 and 15% off" can be shown the total.

**A discount also lowers the base for every renewal.** Prefer gives that end: a ramp (lower year one, list from year two), a one-time onboarding credit, or free months, over a permanent cut. If a permanent discount is given, write down the list price and the discount separately on the order form so the renewal starts from list, not from the discounted figure.

**Trade, never give** (Finch, Hormozi). Discount only for term, prepayment, volume, a real signature date, a reference or a case study. See `negotiation-prep.md` §2.

## 2. Approval levels

Every team needs a written policy. The pattern below is a template to fill in, not a recommendation of these numbers; record the real one in `.agents/sales-context.md` under "Discount policy".

| Effective discount (price plus terms) | Who approves | What they need to see |
|---|---|---|
| Up to [x]% | Rep | The trade received |
| Up to [y]% | Sales manager | The trade, margin after discount, competitor context |
| Up to [z]% | Head of sales | The above plus the deal's strategic value |
| Above [z]%, or margin below [floor] | Finance or CEO | Full `deal_margin.py` output and the business reason |
| Any non-standard legal term (§3) | Legal / founder | The clause, the buyer's reason, our counter |

Rules:
- **Measure the effective discount**, not the headline one. A 10% discount with net 120 and three free months is not a 10% deal.
- **No stacking** unless the policy says so: a promotion plus a volume discount plus free months needs the approval level of the total.
- **Approval moves up when terms bind the future** (renewal caps, most-favoured pricing, termination for convenience), whatever the discount.
- **Keep an exception log**: date, deal, term, who approved, why. When the same exception keeps coming up, make it standard or change the price list; repeated exceptions are a pricing signal.
- Never tell a buyer a concession needs special approval when it does not (`negotiation-prep.md` §5).

## 3. Risky contract terms and how to counter each

For a small or mid-size SaaS seller, these are terms not to accept quietly. Each needs a named reviewer. The counter is the usual commercial position; your counsel decides what you can actually accept.

| Term | Why it is risky for the seller | Usual counter | Reviewer |
|---|---|---|---|
| Uncapped indemnity, or liability with no cap | One claim could exceed the value of the whole company | Cap liability at a multiple of fees paid in the prior 12 months; carve-outs (e.g. IP infringement, data breach) with their own higher cap rather than unlimited | Legal |
| Liability cap far below fees, or excluding the buyer's payment obligations | Asymmetric risk | Mutual caps; payment obligations are never capped | Legal |
| Personal data processed with no data processing agreement | Under the EU and UK GDPR, a processor acting for a controller must be bound by a written contract with set minimum terms (Article 28(3)) | Offer your standard DPA early in the cycle; keep a security pack ready | Legal / security |
| Most-favoured-customer pricing | Every future discount to anyone flows back to this customer | Decline; or limit it to the same product, volume and term, for a fixed period | Founder / finance |
| Auto-renewal with a long cancellation notice window, or no renewal reminder | Disputes at renewal; some jurisdictions restrict auto-renewal clauses (for example, New York's General Obligations Law §5-903 makes an auto-renewal clause in certain service contracts unenforceable unless the customer gets a written reminder) | Reasonable notice window, a renewal reminder sent before the notice date, renewal price rule stated | Legal |
| Renewal price cap or multi-year price hold | Limits every future renewal | Cap tied to a stated index or a fixed percentage, for a limited number of renewals; trade it for term | Finance |
| Termination for convenience | Turns a multi-year deal into month-to-month | Only after an initial term, with notice and no refund of prepaid fees; or price the flexibility | Founder / finance |
| Payment terms beyond your limit (e.g. net 90 or more) | Cash cost and collection risk. For EU buyers, the Late Payment Directive (2011/7/EU) sets a 60-day default for business-to-business payment terms unless expressly agreed and not grossly unfair to the creditor | Net 30 standard; trade longer terms for price or term; run the cash cost through `deal_margin.py` | Finance |
| Perpetual or irrevocable licence back to the customer | You lose control of your product | Licence for the subscription term only | Legal |
| Unclear IP ownership of custom work or improvements | The customer may claim your product improvements | You own the platform and all improvements; the customer owns their data and their content | Legal |
| Exclusivity (not selling to their competitors) | Shrinks your market | Decline; or narrow, time-limited and paid for | Founder |
| Broad non-solicitation of employees | Hiring restrictions | Mutual, limited to people who worked on the account, time-limited; general job ads excluded | Legal |
| Service levels with uncapped credits or termination rights | Revenue at risk | Credits capped at a share of monthly fees, as the sole remedy for downtime | Legal / engineering |
| Acceptance testing with no end date | Revenue never recognised | Acceptance criteria and a deemed-acceptance date | Legal / finance |
| Source-code escrow, on-site audits, unlimited security questionnaires | Cost and exposure | Escrow only for large contracts, at their cost; audits limited in frequency and scope; standard security pack | Security / legal |
| Governing law and venue in a distant jurisdiction | Cost of any dispute | Your home jurisdiction or a neutral one | Legal |

**How to run redlines without losing the deal:**
- Start legal and security review in parallel with evaluation, not after (Murray; `mutual-action-plan.md` §4).
- Lead with your standard paper; keep a short "positions we can accept" list approved by counsel so small edits do not wait for legal.
- Link price and terms: if new terms arrive after price was agreed, review both together.
- Ask why: a buyer asking for termination for convenience may only need a pilot exit clause.
- Put every agreed position in the redline summary and the order form.

## 4. Deal-desk output format

> **Recommendation:** [approve as is / approve with these changes / do not approve], for [named approver] to decide.
> **Effective discount:** [x]% (headline [y]%, plus terms). **Margin after:** [z]%. **Margin dollars removed:** [w]%.
> **Trade received:** [term, prepay, date, reference] or "none (do not concede yet)".
> **Non-standard terms:** [list, each with our counter and reviewer].
> **Renewal impact:** [what the next renewal starts from].
> **Missing:** [inputs not provided].

## Sources
Checked 3 December 2026.
- GDPR Article 28 (processor contracts): https://www.legislation.gov.uk/eur/2016/679/article/28 ; ICO guidance on what the contract must include: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/contracts-and-liabilities-between-controllers-and-processors-multi/what-needs-to-be-included-in-the-contract/
- Late Payment Directive 2011/7/EU, Article 3(5) (60-day default for B2B payment terms): https://eur-lex.europa.eu/eli/dir/2011/7/oj
- New York General Obligations Law §5-903 (automatic renewal of service contracts): https://www.nysenate.gov/legislation/laws/GOB/5-903

Not legal advice; check your own counsel.
