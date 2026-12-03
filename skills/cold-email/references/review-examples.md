# Review examples

Worked teardowns to model review mode on. Examples 1-5 are reconstructed from cases the experts discussed (paraphrased, details neutralised). Example 6 is an invented draft scored end to end in the exact output format review mode should produce. Example 7 is an invented draft full of AI tells.

---

## Example 1. The automated founder email (Finch)

**Context.** A founder of an AI-agent start-up sent 1,000+ automated emails to "e-commerce owners". Result reported: 2 replies, 0 meetings.

**Draft (paraphrased).**
> [Auto first line: congrats on the raise.] Before starting [new company] I ran [old company], a marketplace handling 4,000 sales, 10,000 new listings and 7,000 buyer and seller messages a day, not to mention constant fraud. I'm building [new company] for marketplace founders, with AI agents that tackle these exact issues. I'd love to see if there's overlap with challenges at [company]. Anything that jumps out that you'd like AI to do for you?

**Problems, by impact.**
1. *Targeting*: "e-commerce owners" is too broad; the problems described only bite for high-volume, low-margin marketplaces.
2. *Opening*: the auto "congrats" line is what every newly funded founder gets that week.
3. *About the sender*: the first paragraph reads as bragging; "these exact issues" are the sender's issues, not the reader's.
4. *CTA*: vague and heavy, it asks the reader to write paragraphs on what they want from AI.
5. *Differentiation*: nothing separates it from the other AI pitches in the inbox.

**What was right**: the intent (show credibility as a builder, not a salesperson).

**Rewrite that worked** (sent by hand to 14 marketplace CEOs; 3 meetings that morning by Finch's account): peer framing in line one ("fellow CTO in the marketplace space"); the two problems stated as already solved in the founder's own business; the metric the CEO is judged on (operating margin); "productise" and "free pilot" to make it plainly commercial; a direct ask for a call in the coming week tied to their milestone. Template in `email-skeletons.md` section 6.

**Test next**: Finch would add an outcome figure ("cut X by 7% for a peer") in email 2 or 3, not email 1.

---

## Example 2. The freelancer email (Finch)

**Draft (paraphrased).**
> Just watched your recent video. I'm a video editor with 2 years' experience. I help creators increase retention. I recently worked with [names the reader doesn't know]. Here's my portfolio.

**Problems, by impact.**
1. *Fake observation*: "your recent video" (which one of 700?) proves no attention was paid.
2. *Straight into the sender*: four of five sentences are about the writer.
3. *Undifferentiated claim*: anyone could write "I help increase retention".
4. *Proof from outside their world*: names the reader does not know.
5. *No ask*: a portfolio link is not a question.

**Better opening**: a specific, verifiable observation that shows the reader's real constraint: "Your channel went from 17k to 35k in a year while you also run a 9,000-member community. How do you have time for [the task you take off their plate]?"

---

## Example 3. The guru email (Murray)

**Draft (composite).**
> Congrats on the new role!
> A lot of [titles] tell me [problem].
> We helped [logo] get 35% ROI.
> Worth a chat?

**Problems, by impact.**
1. *CTA*: "Worth a chat?" asks for nothing; it lets the reader decide silently that it is not.
2. *Fake personalisation*: "congrats on the new role" is the same line everyone sends.
3. *Tone*: choppy one-line formula reads as templated and slightly manipulative.
4. *Proof*: a percentage with no context reads as made up.

**Rewrite direction**: Murray's who / why / what (`email-skeletons.md` section 1): who you are and that you support their segment, the three priorities and outcomes, then "What does your availability look like later this week?"

---

## Example 4. The enablement email (Murray)

**Draft shape**: five paragraphs; acronyms; three use cases; a case study from a global brand sent to a 150-person company.

**Problems, by impact.**
1. *Length*: nobody reads past the first screen; the ask is buried.
2. *Proof mismatch*: a giant's story tells a small company "this is not for you".
3. *Repeatability*: a rep can only produce 15-20 of these a day.

**Fix**: cut to three short paragraphs; keep one outcome line from the strongest use case; proof from a company their size; one direct ask.

---

## Example 5. Congratulations vs a "because" line (Heath)

| Weak | Strong |
|---|---|
| "Congrats on the Series B, I'd love to show you how we help growing companies." | "Because you just posted five AE openings and recently raised, your forecast accuracy is about to get worse before it gets better." |

Why: the weak line repeats the news and offers to "show", which reads as "sell". The strong line predicts a problem the reader will recognise, then the email maps the facts (going from 28 to 35 reps on a forecast built for 10-20) and asks how they are handling it.

---

## Example 6. Full review output (invented draft, neutral product)

**User's draft.** Sent to clinic operations directors.

> Subject: Quick question
>
> Hi {first_name},
>
> I hope this email finds you well! My name is Sam and I'm an Account Executive at SlotWise, the leading AI-powered scheduling platform trusted by healthcare organisations worldwide. Our platform offers smart reminders, online booking, waitlist automation, multi-location dashboards and EHR integrations.
>
> We recently helped a major hospital network improve efficiency significantly. I'd love to show you a quick demo if you're interested. Would it be worth a chat sometime?
>
> Warmest regards,
> Sam

**Score: 6 / 20**

| # | Check | Score | Note |
|---|---|---|---|
| 1 | Arrives and renders | 1 | Merge field written as {first_name}; check it resolves |
| 2 | Right person, one problem | 1 | Right title, but no problem named |
| 3 | Opening about them | 0 | Opens with a pleasantry, then the sender |
| 4 | One clear ask | 0 | "I'd love to", "if you're interested", "worth a chat" |
| 5 | Value as outcome | 0 | Feature list and "leading AI-powered platform" |
| 6 | Who / why / what in one screen | 1 | Who is clear; why them is missing |
| 7 | Length and format | 1 | ~75 words, but most are about the product |
| 8 | Believable proof | 0 | "Major hospital network" is too big and too vague for a clinic group |
| 9 | Their language, honest | 1 | Honest, but "show you a demo" is seller language |
| 10 | Subject and preview | 1 | "Quick question" is generic and the preview is a pleasantry |

**Problems, by impact.**
1. *Passive, double CTA* ("I'd love to show you a quick demo if you're interested. Would it be worth a chat?"). It asks for nothing a busy reader must answer. Fix: one direct ask with times.
2. *No problem for this reader.* An operations director at a clinic group is measured on things like empty slots and front-desk load; none is named. Fix: name the two or three priorities the role owns.
3. *Opens with the sender.* "Hope this finds you well" plus title plus "leading platform" uses the whole preview. Fix: first line about their world.
4. *Features instead of outcomes.* Five features, zero results. Fix: one sentence of outcomes for similar clinics.
5. *Proof mismatch.* A hospital network is not a peer of a 6-site clinic group, and "significantly" carries no number. Fix: a peer-sized customer and a real figure, or drop the line.
6. *Subject line.* "Quick question" with no question. Fix: specific to their world.

**Rewrite** (the user must fill the bracketed facts truthfully):

> Subject: Empty slots across [Clinic group]'s sites
>
> Hi [First name],
>
> I'm Sam, on the team at SlotWise that works with multi-site clinic groups in [region].
>
> Operations leads we work with are usually focused on three things: last-minute no-shows, front-desk time spent on phone bookings, and seeing capacity across every location in one place. [Peer clinic group, similar size] used us to [specific result, e.g. refill most cancelled slots the same day].
>
> I'm looking to set up 20 minutes to learn how you handle these today. Does Tuesday or Thursday afternoon work?
>
> Thanks in advance,
> Sam

**Test next**: keep the body; A/B the subject line only (observation vs priority) on the next 50 sends.

---

## Example 7. The email that reads machine-written (invented draft)

**User's draft.** Follow-up 1 to heads of operations at dental groups.

> Subject: Unlocking your team's potential
>
> Hi [First name],
>
> I hope this message finds you well. Scheduling isn't just a front-desk task. It's the heartbeat of your practice.
>
> The problem? Missed appointments, double bookings and overworked staff. The solution? A smarter, faster, more connected way to fill your calendar.
>
> No long contracts. No complicated setup. No headaches.
>
> Would you be open to a quick chat to explore how we can take your scheduling to the next level?

**Verdict.** Six AI tells in 70 words; a buyer who sees three such emails a day deletes it at line one. The content problem underneath is the same as ever: no observation about them, no proof, a passive ask.

| Line | Tell | Why it costs replies |
|---|---|---|
| "Unlocking your team's potential" | Inflated stakes in the subject | Promises nothing checkable; reads as a newsletter |
| "I hope this message finds you well" | Stock opener | Wastes the preview line |
| "isn't just a front-desk task. It's the heartbeat..." | Set-up and twist | Pattern-matches to generated copy; says nothing |
| "The problem? ... The solution? ..." | Self-answered questions | Same |
| "smarter, faster, more connected" | Tidy triplet | Three vague adjectives instead of one fact |
| "No long contracts. No complicated setup. No headaches." | Rhythmic negation list | Defends against objections nobody raised |
| "take your scheduling to the next level" | Inflated stakes plus passive ask | Asks for nothing specific |

**Rewrite** (bracketed facts must come from the user):

> Subject: Same-day cancellations at [Group]
>
> Hi [First name],
>
> Following up on my note about cancelled appointments. [Peer dental group, similar size] now refills most same-day cancellations from a waitlist without the front desk calling round.
>
> Could we take 15 minutes on Tuesday or Thursday to see whether that gap exists across your [number] sites?
>
> Reply "no thanks" and I won't email again.

**Test next**: keep the rewrite and A/B only the proof line (peer result vs a question about their cancellation rate).
