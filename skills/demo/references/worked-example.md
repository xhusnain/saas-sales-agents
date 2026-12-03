# Worked example: from discovery summary to demo plan

Everything here is invented: the product, the company, the people and the numbers.
It shows the input the `demo` skill expects and the complete output it should give.

## Input (what the user pasted)

> Prep my demo for Thursday, 45 minutes on video. We sell a scheduling SaaS for
> clinics (online booking, automated reminders, waitlist backfill, multi-site
> calendar). Here's my discovery summary from last week.
>
> SUMMARY: Northfield Physio Group / 24 Nov / Priya Shah, Operations Director
> Verdict: Qualified (educate on rollout effort)
> Current state: 9 clinics, 41 physiotherapists, phone booking only, reminders sent by
> front-desk staff by hand from a shared spreadsheet.
> Problems (her words): 1. "No-shows are killing us, about 60 a week across the group."
> 2. "Front desk spends the first hour of every day on reminder calls."
> 3. "When someone cancels we can't fill the slot, it just sits empty."
> Root cause: no automated reminders; cancellations only discovered at the time of the
> appointment.
> Cost: she worked it out on the call: 60 no-shows x £55 average session = £3,300 a
> week, roughly £170k a year. Rank: "top two this year, alongside hiring."
> Personal impact: she is the one the owners ask about utilisation every month.
> Desired state: "Utilisation over 90% and the front desk answering patients, not
> chasing them."
> Why now: new financial year starts 1 April; owners want utilisation up before then.
> Decision: Priya recommends; the two owners (Dr Tom Reyes, Dr Ana Kowal) sign. Tom
> is "sceptical about patients booking online". IT is outsourced to a local provider.
> Budget: "we've set aside something for this, under £15k a year."
> Champion candidate: Priya | champion (she booked both owners onto Thursday's call
> herself) | action done.
> Gaps: whether patient data can leave their current practice-management system;
> who at the IT provider approves integrations.
> Next step: demo Thu 4 Dec, 45 min, Priya + both owners + Leo (head receptionist).

Proof the user has confirmed (from `.agents/sales-context.md`): one customer story,
a 6-site sports-injury clinic group, no-shows down from 9% to 4% of appointments in
their first quarter (the customer's own figure, published case study). The product
integrates with two practice-management systems; whether Northfield's system is one
of them is not known.

## Output

**Verdict:** ready to demo. Three segments, one per problem, in the order Priya
ranked them. Two risks to handle on the call: Tom's doubt about online booking, and
the unknown integration with their practice-management system.

### Demo plan

```
DEMO PLAN: Northfield Physio Group / Thu 4 Dec, 45 min / video
Attendees:
  Priya Shah, Operations Director, measured on utilisation | champion
  Dr Tom Reyes, co-owner, measured on revenue and patient experience | sceptic (online booking)
  Dr Ana Kowal, co-owner, measured on revenue and clinician time | unknown
  Leo [surname not given], head receptionist, measured on front-desk workload | likely end-user ally
Goal of this demo: owners agree to a 2-site pilot plan review on [date]
  with the IT provider's integration check started.

Recap line (their words): "about 60 no-shows a week" (≈ £170k a year by Priya's
  numbers), "the first hour of every day on reminder calls", "slots just sit empty"
  after cancellations; priority: utilisation over 90% before 1 April.
Agenda line: "I'll show the three things Priya raised, in that order, then leave
  15 minutes for your questions and what a sensible next step would be. Anything
  you'd add?"

Segments (max 3):
 1. Problem: no-shows | Show: automated reminder sequence (text 48h and 2h before,
    one-tap confirm or cancel) on one physio's diary | Story: 6-site sports-injury
    group, no-shows 9% -> 4% in their first quarter (their published figure)
    | Benefit line: "the owners see fewer empty chairs without anyone making a call"
    | Confirm: "Would that make a dent in the 60 a week?"
 2. Problem: front desk on reminder calls | Show: Leo's morning view: confirmed,
    unconfirmed, cancelled, with only the unconfirmed flagged for a call
    | Story: none confirmed for this; say so | Benefit line: "the first hour goes
    back to patients at the desk and on the phone"
    | Confirm: "Leo, is that close to how your mornings would need to work?"
 3. Problem: cancelled slots sit empty | Show: waitlist backfill: a cancellation
    offers the slot to waitlisted patients by text, first to accept gets it
    | Story: none confirmed; offer to measure it in the pilot instead
    | Benefit line: "a cancellation at 8am can still be a paid session at 11"
    | Confirm: "How often would you have someone on a waitlist for that slot?"
Per-level value: Leo (workload) / Priya (utilisation, the monthly report) /
  owners (revenue recovered, patient experience, risk of change)
Questions to ask during:
  - Tom: "What makes you doubt patients would book online? What have you seen?"
  - Ana: "If the physios' diaries filled up, what would you want them to do with
    the extra time?"
  - All: "Who at your IT provider would need to look at the integration?"
Expected objections and the discovery fact that answers each:
  - "Our older patients won't book online" -> phone booking stays; reminders work
    by text, which needs no app; ask Tom what share of patients are over 70.
  - "Too much change for the front desk" -> Leo's own view in segment 2.
  - "Does it work with our system?" -> unknown; do not claim it. Offer the
    integration check with their IT provider this week.
Close: fit check against utilisation -> commitment question -> next step options
  [2-site pilot plan review with IT provider] or [owners' decision call]
Invite agenda: (see below)
Risks: integration unconfirmed; only one customer story; Tom's doubt; Ana's view
  unknown; budget "under £15k" not yet tested against the price.
```

### Talk track

**Opening (3 minutes)**
"Thanks for making time, all four of you. Priya and I spoke last week, and I want
to check I heard it right before I show anything. Three things came up: about 60
no-shows a week across the nine clinics, which Priya put at roughly £170k a year;
the front desk spending the first hour of every day on reminder calls; and cancelled
slots that just sit empty. The goal was utilisation over 90% before the new financial
year in April. Is that still right? Anything to add or change?"

Then to each owner, by name: "Tom, Ana, what would make this 45 minutes worth it for
you?"

**Segment 1 (8 minutes)**
"Starting with no-shows, since that's the biggest number. Here's one physio's diary
for tomorrow. Two days before each appointment the patient gets a text; two hours
before, another. They tap to confirm or cancel. No app, no login." [Show the patient's
text on a phone.] "One clinic group we work with, six sites, sports injury, went from
9% of appointments no-showing to 4% in their first quarter. That's their figure, from
their published case study. Would that make a dent in the 60 a week?"

**Segment 2 (6 minutes)**
"Leo, this one's for you. This is the morning screen. Everyone who confirmed is green;
only the ones who didn't respond are flagged. Instead of calling everyone, you'd call
those. I don't have a customer figure for time saved on this, so I won't guess one; we
could measure it in a pilot. Is that close to how your mornings would need to work?"

**Segment 3 (6 minutes)**
"Last one: the empty slot after a cancellation. When someone cancels, the slot is
offered by text to patients on the waitlist for that clinic, and the first to accept
gets it. I don't have a confirmed result to show you for this part, so I'd suggest it's
one of the things a pilot measures. How often would you have someone waiting for an
earlier slot?"

**Handling Tom's doubt (whenever it comes up)**
"That's a fair concern, and nothing here forces patients online. Phone booking stays
exactly as it is; the reminders are plain texts. What have you seen that makes you
doubt patients would use it?" Then listen; do not argue.

**If asked about integration with their system**
"I don't know yet whether we connect to [their system] directly, and I don't want to
guess. Who at your IT provider should I speak to? I can have an answer to you in
writing by [date]." See `objection-handling` for technical and security objections.

**Close (8 minutes)**
1. Fit check: "Priya, you said utilisation over 90% by April matters most. Does what
   you've seen map to that?"
2. Commitment: "Tom, Ana, do you feel this could help with the no-shows and empty
   slots? Why?" (If "yes, but", explore the "but" now.)
3. Next step: "What we'd usually suggest is a short plan for a pilot at two clinics:
   which sites, what we measure (no-shows, front-desk hours, backfilled slots) and for
   how long, with your IT provider checking the integration in parallel. We'd review
   that plan together. I have Tuesday at 10 or Wednesday at 2. Which works, and can we
   add someone from the IT provider?"
4. Book it on the call and ask them to accept the invite while everyone is present.

### Invite agenda for the next meeting
```
Northfield x [Product]: pilot plan review
Attendees: Priya Shah, Dr Tom Reyes, Dr Ana Kowal, [IT provider contact], [AE]
1. What we heard: 60 no-shows a week, reminder calls each morning, empty slots after cancellations
2. Pilot plan: 2 clinics, success measures, dates
3. Integration check: findings from [IT provider]
4. Decision: go / change / stop, and what would follow
```

### Follow-up email bullets (send within two hours)
- Their three problems, in their words, with Priya's figure for the cost.
- What they reacted to most (fill in from the call; do not assume).
- Open items with owners and dates: integration check (us, by [date]); pilot sites
  (Priya, by [date]).
- The booked next meeting.

### What this output deliberately does not do
- It does not claim the product integrates with their system, because that is unknown.
- It does not invent results for segments 2 and 3; it offers to measure them.
- It does not use the £15k budget to pitch a price; pricing belongs to the `closing`
  skill after the pilot plan.
- It does not invent Leo's surname or Ana's stance; both are marked unknown.
