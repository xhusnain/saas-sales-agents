# Negotiation prep: alternatives, walk-away, trades and tactic counters

Read before any pricing call, a discount request, a procurement round or a redline meeting. Fill the prep sheet first; the scripts in `pricing-and-negotiation.md` work better once you know your floor and what you can trade. Expert claims carry the expert's name. Everything without a name is general negotiation practice (the alternatives and walk-away ideas come from the principled-negotiation tradition; "BATNA" means best alternative to a negotiated agreement).

The honesty line for this whole file: no invented approvals, no fake deadlines, no "my manager will kill me" theatre. Every lever here works when told straight.

## 1. Prep sheet (fill before the call)

| Line | Our side | Their side (our estimate, graded) |
|---|---|---|
| Best alternative if this deal does not happen | e.g. other deals in the quarter, the same deal next quarter, a smaller start | e.g. the incumbent, a competitor, build it, do nothing |
| How strong is that alternative? (weak / fair / strong, with the reason) | | |
| Cost of no deal | Revenue, a reference logo, a market | Their cost of the problem per month (from discovery) |
| Target (what a good outcome looks like) | Price, term, start date, scope | What they need to show their boss |
| Opening position | The proposal as quoted | Their likely first ask |
| Walk-away point | Lowest acceptable effective price and worst acceptable terms | Their likely ceiling or budget line |
| Who approves | Our approval bands (`contract-terms.md` §2) | Who signs; above what amount it goes higher |
| Pressures and dates | Quarter end (ours, not theirs) | Their go-live, budget year, contract end of the current tool |
| What they value that is cheap for us | | |
| What we value that is cheap for them | | |

Rules for the sheet:
- **Set the walk-away from your alternative, not from margin.** If the alternative is "this deal next quarter at full price", a deep discount now is worse than waiting. Margin sets a hard floor below which you never go; the walk-away can sit well above it.
- **Grade their side.** "They have a competing quote" is Reported until you see it. Mark guesses as guesses (working-rules §2).
- **If their alternative is stronger than yours, do not cut price first.** Raise the value of a yes (a smaller first scope, faster time to value, risk reduction) or the cost of their alternative (switching effort, the cost of another quarter of the problem, in their numbers).
- **Self-check before any concession:** did the buyer actually say the price fails, or am I assuming it? Many reps negotiate against themselves before the buyer has pushed at all.
- Run `scripts/deal_margin.py` on the opening position and on the walk-away so you know the margin and effective discount of each before you are asked.

## 2. Tradeables: give and get

Every give is paired with a get. Price each give in the "cost to us" column so trades are like for like; `deal_margin.py` prints the discount equivalent of payment terms, billing and free months.

**What we can give** (cheapest first: use the top of the list before you touch price)

| Give | Cost to us | Value to them | Notes |
|---|---|---|---|
| Extra onboarding or training sessions | Team hours | High for adoption | First move: costs little, speeds time to value |
| A named success contact for the first 90 days | Hours | High for risk-averse buyers | |
| A later start date on a signed order form | Revenue timing | Fits their budget year | Signature now, billing later |
| A pilot or phased start with a written expansion price | Some revenue delay | Lower risk | Write the trigger and price into the contract |
| Payment terms (net 30 to net 60) | Cash cost (see the script) | Helps their cash | Smaller than it sounds; price it anyway |
| Quarterly or monthly billing | Cash cost and admin | Helps their cash | |
| Ramped pricing (lower year one, list by year two) | Year-one revenue | Fits a budget ramp | Better than a flat discount: list price stays intact |
| Multi-year term with an opt-out at year one | Some lock-in loss | Price certainty | |
| A price discount | Margin dollars, and the next renewal's base | Direct | Last among routine gives |
| Renewal price cap, price hold, most-favoured pricing, termination for convenience | Binds every future renewal | High | Last resort: these outlive the deal. See `contract-terms.md` |

**What we ask for in return** (ranked by what usually matters most to a SaaS seller)

| Get | Why it is worth something |
|---|---|
| Signature by a date the buyer chose and can hit | Forecast certainty; a real date, never one we invent |
| Annual or multi-year prepayment | Cash now, no collections (Hormozi trades about 10% for prepayment in his businesses) |
| Longer term | Revenue certainty, lower churn risk (Finch: "20% is something we consider for a multi-year commitment") |
| More scope: seats, teams, modules | Larger base for renewal |
| A reference call, capped in number per year | Proof for the next deal |
| A case study or logo use, with their approval | Marketing proof |
| An executive sponsor meeting or a quarterly review | Access to power and expansion |
| A faster legal or security review | Shorter cycle |

Phrase every trade as a conditional: "If you can [get], then we can [give]." Never the other way round, which hands over the give before the get is secured.

## 3. Concession pattern

- **Never concede on the first ask** (Finch). An instant 20% makes the buyer wonder what they left on the table, and they return for the next 10%.
- **Each concession smaller and slower than the last.** 8%, then 4%, then 1% signals a limit; 5%, 5%, 5% signals there is more.
- **One concession per email.** Call before answering any hardball ask in writing.
- **A concession is an exact number, conditional, and final**: "If you sign the two-year agreement by the 28th, it's 38,400 a year. That is as far as I can take it."
- **Never reveal your floor**, and never say "the most I can do is" unless it is.
- **Never re-offer a rejected item** as if it were new; keep a round tracker (§6).
- **Let them reach the option.** An offer from the seller is valued less than one the buyer helped design. Ask "what would make the two-year option work for you?" before proposing it.
- **Route each concession to the person who values it.** Finance values payment terms; the user team values onboarding; procurement values a documented saving.
- **Package, then shrink.** Offer two or three packages that cost you the same but differ in shape (a longer term with lower price; a shorter term at list with extra onboarding; a smaller scope at list). The buyer chooses the shape.

## 4. Buyer and procurement tactics, and a counter for each

| Tactic | How it shows | Counter |
|---|---|---|
| The flinch | "Wow, that's a lot." Then silence | Stay quiet. Then: "What were you expecting?" Their answer is information, not a demand |
| "Do better" with no number | "You'll need to sharpen your pencil" | "Better on what, and by how much? Price, terms, scope?" Make them name it |
| Their low anchor | "We were thinking 20k" against a 48k quote | Do not split from their number. "How did you get to 20k? What would that cover?" Then show which scope fits 20k |
| Good cop, bad cop | Champion is friendly; procurement or "the CFO" is the hard one | Name both openly: "I understand [CFO] has concerns. Could we get 20 minutes with them so I hear them first-hand?" |
| Authority limit | "I can only sign up to 25k" | "Who signs above that? Let's include them." Or shape a first phase under the limit if that serves both sides (Finch's approval cliffs) |
| The nibble | After agreement: "And you'll include the API module, right?" | Trade for it, or reopen the whole package: "Happy to add it; that changes the price to [X], or we keep it as agreed" |
| Their deadline as pressure | "Sign today or we go with the other vendor" | Test it against their own process: "Your security review takes three weeks; is signing today realistic for you?" |
| Competing quote | "Vendor B is 30% cheaper" | "Could you share it in writing? I'll show you line by line where the scope differs." Price the difference; offer to match scope, not price |
| Unbundling | "Price each component separately" | Re-price components honestly; bundles are priced together because they are delivered together. Say what the standalone prices are |
| Cherry-picking | Premium features at the basic tier's price | "Each tier is priced for what is in it. If [feature] matters, [tier] is the one; or we drop [other items] to fit." |
| Sob story | "Our budget was cut, help us out" | Empathy, hold the price, change the shape: smaller scope, later start, ramped pricing |
| Split the difference | "Let's meet in the middle" | Only if the middle is above your walk-away, and still trade for it: "I can do the middle with a two-year term" |
| Quarter-end squeeze | "We know you need this by the 31st" | Cap what quarter end can unlock in advance; their timeline, not yours, sets the date. Never let your quota show |
| Silence or delay after the proposal | Stretching time to make you nervous | Do not discount into silence. Run the decision-call steps in `mutual-action-plan.md` §7–8 |
| Last-minute legal redlines | New terms after price is agreed | Price agreements are linked to terms: "Those changes affect what we agreed; let's review both together." See `contract-terms.md` |

**Working with procurement.** Procurement is often measured on savings and on following a process. Give them something they can report: a documented concession history (list price, what was traded, what they saved), standard paperwork early, and a straight answer on approval steps. Keep the champion briefed on every procurement ask and your counter, so procurement cannot quietly reset the deal.

## 5. Quote, defer or escalate

When "what does it cost?" or "can you do better?" arrives, choose one of three answers by stage.

| Stage | Request | Default | Wording |
|---|---|---|---|
| First call, before scope | "Ballpark?" | Quote a range after one sizing fact (Finch) | "About 100 users? A conservative range is 40–55k a year. Is that in line with what you expected?" |
| Mid-discovery | "Send pricing" | Defer the exact number, never hide the range | "The range stands. The exact number depends on [scope]; let's confirm that Thursday and I'll walk you through it." |
| After scope, before decision process is known | "Send the quote" | Defer until you know who decides (Saad's two questions) | "Happy to. Who else will read it, and when are you looking to decide?" |
| Proposal walked through | "Best price?" | Isolate, then trade (`pricing-and-negotiation.md` §5) | "If we find a way on price, is everything else agreed?" |
| Within your band | A specific ask | Trade for a get | "If you can [get], then [give]." |
| Above your band | A specific ask | Escalate honestly | "That is outside what I can approve. I'll take it to [role] with the trade you've offered and come back by [day]." Only say this if it is true |
| Off-policy terms (liability, MFN, payment beyond your limit) | Any | Escalate to legal or finance | "I'll need our legal team to review that clause; can we keep going on the rest meanwhile?" |

Never claim a concession needs special approval when it does not. Buyers who later learn it was theatre stop trusting every number you give.

## 6. Round tracker

Keep it in the deal notes; share a clean version with the champion if helpful.

| Round | Date | Their ask | Our response | Traded for | Still open |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |

After any verbal agreement, send a written recap within 24 hours listing every term agreed, and make sure each concession appears on the order form. Concessions that live only in email get disputed at renewal.

## 7. Scripts for common moments

- **"Send a quote I can take to my boss."** "Of course. Let's confirm the line items together so nothing surprises them. Who else will read it, and what will they look for first?"
- **"My boss will never approve this."** "What would they need to see to approve it? Is it the total, the term, or the return?" Then build that with the champion (`business-case.md`).
- **"We need 20% off to go ahead."** "Where is the 20% coming from?" Then isolate and trade (`pricing-and-negotiation.md` §5).
- **"Your competitor will do it for less."** "If we were the same price, who would you choose, and why?" (Saad). The why is your value case.
- **"Can you hold this price if we sign next quarter?"** Only if your pricing really allows it. If a price change is coming, say when and what; if not, do not invent one.

## 8. Walking away well

Walk when the best available deal is below your walk-away point, or the terms carry risk you cannot accept.
- Say it calmly, with their own numbers (Finch's qualify-out line in `pricing-and-negotiation.md` §6).
- Record their final position, your final offer, and what would reopen the deal (budget year, a change of scope, a new leader).
- Leave the door open: "If [condition] changes, I'd be glad to pick this up." Set a dated check-back in the follow-up plan (`follow-up` skill, nurture and revival).
- Finch reports buyers returning six to nine months later at full or higher price; his experience, not a rate to expect.

## Sources
No legal or statistical claims in this file need an external source. Expert claims are attributed inline from the project's expert notes (Finch and Murray of Tech Sales With Higher Levels, Hormozi, Saad Khaja).
