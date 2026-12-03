---
name: follow-up
description: 'Use whenever a prospect who has engaged goes quiet or a deal needs a next touch: recaps, confirmations, no-shows, ghosting after a demo, proposal or verbal yes, stalled deals, breakup emails, disqualifying a bad fit, reviving a lost deal, when to stop chasing, or reaching more people at the account. Reads silence by deal stage and sets stop rules. For first-touch cold sequences, see cold-email; for answering a reply, see reply-handling.'
---

# Follow-up, stalled deals and multi-threading

This skill handles everything after a prospect has engaged: a reply, a call, a meeting, a demo, a proposal. The experts agree on one thing above all: most results come from follow-up, and most reps either stop too early or follow up in ways that only serve themselves. The method is: never leave an interaction without the next one booked; make every later touch carry a reason (proof, relevance, a decision, or a time); follow up out of concern for the buyer's problem, not need for the deal; move silent deals to a clear yes or no quickly; and never rely on one person inside an account. Persistence has limits: contact is judged across every channel and every person at the account together, and some signals mean stop now.

Before starting: read .agents/sales-context.md if it exists, and follow ${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

1. **Classify the situation** with the table below. First check it is not dead (an explicit no or an opt-out) and not an out-of-office (section 9). If unclear, ask: what was the last real interaction, when, what did they say they would do, what was booked, who else is involved, and what is the deal size and region.
2. **Diagnose before writing** if the deal is stalled or ghosting (section 5): the message depends on the cause.
3. **Produce**: the next 1-5 messages with day, channel and exact wording; the next step each message is trying to book; when to stop or move to nurture. Use templates from `references/message-library.md`; adapt to the buyer's own words from the last call.
4. For stalled or enterprise deals, add an account plan: who else to contact, what each is measured on, the message per person. Use `references/stalled-deals-and-multithreading.md`, and the stakeholder map in the `deal-review` skill.
5. **Check the stop rules** (section 9) against everything already sent to anyone at the account.
6. **Run the quality checklist** before handing over.

| Situation | Go to |
|---|---|
| Call or meeting just ended | 1. Book the next step; 2. Recap |
| Meeting booked, not yet happened | 3. Show rate |
| They did not show | 4. No-show recovery |
| Silent after engaging, or "let me think about it" | 5. Ghosting and stalled deals |
| "Not now", "call me in six months", lost to timing | 6. Nurture and re-engagement |
| Lost the deal | 7. After a loss |
| One contact only, or champion went quiet | 8. Multi-threading |
| How much is too much; when to stop or pause | 9. Contact fatigue and stop rules |
| Proposal sent, or demo done, and you need the dated plan | `references/message-library.md` sections L and M |
| They are not a fit (budget, size, need, region, chose a rival) | `references/message-library.md` section N |
| They replied and you need to answer it (including an angry reply) | `reply-handling` skill |
| Never replied to cold outreach | `cold-email` skill |

## The method

### Principles

- **Cold and warm follow-up are different games** (Murray vs Martell, Elliott). Cold: a few short bumps in a week, then a fresh list. Warm (someone who has engaged): keep going well past five touches, each with value. Do not apply cold-sequence brevity to a live deal, or warm-deal persistence to a stranger.
- **No random follow-ups** (Saad). A follow-up has a date, time, place and purpose agreed by both sides. Anything else is nurture, and nurture has rules too.
- **Ban "just following up" and "checking in"** (Martell, Saad, Venetz). Every touch carries one of: **proof** (a customer with the same problem got the result), **relevance** (something specific about them or their market), **the original reason** ("when we booked this it was to solve [priority]; is that still top of mind?"), a **binary** (yes or no), or **a specific time**.
- **Follow up out of concern, not need** (Saad). The posture is "I'm worried this problem is still costing you", not "I need this deal". Neediness loses deals and invites discounting (Finch). Enough pipeline is what makes detachment real (Fisher: carry about 4x pipeline you sourced yourself).
- **The pipeline exists to be emptied** (Saad). The job is to get each deal to a clear yes or no quickly, not to keep hopeful names in the CRM.
- **Speed signals what working with you will be like** (Hormozi). "I'll have this to you by tomorrow; what time works to go through it?" beats "let's meet in five days".
- **Multi-channel, different channel each time** (Elliott): call, email, text, video, voice note, social. Stay where they respond.
- **Persistent, never annoying.** Bombarding a busy person is the main reason people start avoiding you (Saad). Never attack ("you were supposed to sign"); always leave the door open, because people who have ghosted a few times are embarrassed to come back.

### 1. Book the next step before the call ends (BAMFAM)

Book A Meeting From A Meeting (Martell, Hormozi, Saad). A call ends in a purchase or a booked next step. Keep the last 2-3 minutes for it (Hormozi). You are far more likely to get the booking while still on the call than after.

- Learn during the call how they decide and how long it takes (Saad); the next date comes from their process, not your cadence.
- Attach the booking to the blocker: bring the other decision maker onto the next call, or book just after the date the budget or approval lands (Hormozi).
- Say the purpose out loud: "The reason we're meeting Tuesday at 2 is to decide whether we move forward." (Saad)
- Send the invite while still on the call and wait while they accept it (Martell).

**If they say "I'll get back to you"** (Hormozi's ladder, adapted):
1. Offer two specific times: "How's 2 or 4 tomorrow?"
2. Give the reasons: booking now saves us both a to-do, and we can always move it.
3. Shrink it: 15 minutes instead of 30.
4. "When were you planning to let me know?" and book that moment.

Saad's B2B-safe framing: "I'd rather not chase you with random calls. Let's put 15 minutes on [day] to decide either way. If it's a no, that's completely fine; I just want clarity."

If a qualified prospect will not book any next step, treat it as a symptom: something earlier in the process was missed, or they should have been disqualified (Saad).

**Enterprise exception** (Finch): do not force SMB pace. Large buyers expect 5-10 discovery-type calls, often repeating with different teams, and months of apparent drift. BAMFAM still applies to each call; just do not push them from discovery to trial in one step.

### 2. Recap after a call

Same day. Short. In their words, not yours.
- What they told you: the problem, what it costs, what they have tried, what happens if nothing changes.
- What was agreed and the booked next step (date, time, purpose, who attends).
- One piece of proof matched to their main concern (Hormozi: "Great talking; we can fix this", plus a customer in the same situation).
- **Nothing the buyer did not say.** Every problem, number and commitment in the recap traces to the call notes or transcript; anything you are unsure of goes in a private "open gaps" list for you, not in the email. The buyer owns at least one action in the recap; if they own none, the next step is weak.
- If a proposal is owed, the delivery time ("by tomorrow 10am"), and a booked slot to walk through it live. Several experts (Saad, Hormozi) refuse to send a proposal or price as a cold attachment: walk through it on a screen share.

Between the meeting and the next one (Hormozi): one value message around day 3 (a customer in the same situation getting the result), then reminders the day before and the morning of.

### 3. Raise the show rate

- **A specific agenda in the invite** (Murray). Blank or fluffy invites cause no-shows because by the day they have forgotten why they agreed. Template: Introductions; [Their company]'s current approach to [area], with one line naming the issue they raised; how [you] handle [area] for [their industry], with one specific capability; next steps. Feed the call transcript in so the agenda uses their words (Finch).
- **Ask for a heads-up** (Martell): "If anything comes up, could you text me beforehand so I can plan around it?" Martell says a yes here prevents most no-shows. His original wording says you will give the slot to someone else; use that only if it is true.
- **Confirm on the day** (Saad, Hormozi): morning message, "Talk at 3 today." For a decision call: "We're meeting at 3 to make a decision; can you confirm?"
- **Reminders**: day before and day of (Saad, Hormozi). Hormozi's cadence for longer gaps: 7, 3 and 1 days before, and the day of.
- **Shorten the gap**: same-day or next-day meetings show better than ones days out (Hormozi; getting appointments within 7 days raised show rate about 10 points in his example).
- **Fix no-shows at the booking** (Saad): they come from booking too pushily, not checking intent, or a yes given just to end the call. Confirm intent when booking: "What would make this 30 minutes worth it for you?"

### 4. No-show recovery

A no-show is not a no (Hormozi). No irritation, no guilt; give them an easy way back.
- Same day: call, then message: "Looks like we got our wires crossed, it happens. Want to grab a new time? I have [A] or [B]." Always offer two times; never "when works for you?" (Hormozi).
- Or restate the purpose (Venetz): "When we set this up it was to help you get answers on [priority]. Is that still top of mind, or have priorities or timelines changed?"
- Week 1: one call and one message a day. Week 2: lighter. After two weeks of direct asks, switch to the value ladder in section 5 (Hormozi's sequence; it comes from high-volume inbound selling, so for enterprise accounts space the touches out).

### 5. Ghosting and stalled deals

**Ghost or dead first.** An out-of-office is not ghosting: pause until the return date. An explicit no, an opt-out or "please stop" is dead: stop, everywhere, and record it. Only then read the silence.

**Read the silence by the stage it started in** (general practice; weigh what came before it: a warm, fast-moving buyer who goes quiet is a different case from one whose replies were already getting slower and shorter):

| Silence after | Most likely meaning | Best next move |
|---|---|---|
| A first reply or booked meeting | Low priority or a casual yes | Confirm intent: restate the reason they agreed and offer two times or an easy out |
| Discovery | The problem ranks low this year, or no compelling event | Go back to impact and "why now"; if none, a binary and then nurture |
| A demo | They are evaluating, and may be struggling to sell it internally | Equip the champion: a one-page summary, a short recording, answers to the questions their boss will ask |
| A proposal | Price, timing, confidence, or a stakeholder you have not met | Run the dated proposal ladder (message library L); name the likely reason by day 14 |
| Negotiation or legal | Waiting on approval, or cold feet | Ask directly: "Is this waiting on approval, or has something changed?" Offer to join the internal review |
| A verbal yes, near signature | A red flag: a new blocker, a competitor, a budget freeze | Act today: call the champion, then the economic buyer; find out what changed |

**Early warning before silence:** replies get slower and shorter, meetings get rescheduled, new people stop joining. Name it gently and offer to slow down: "It feels like this has moved down your list, which is fine. Would it help if I came back in [month]?"

**Then diagnose the cause.** Silence has a cause. Check, in this order:
1. *Never a real next step*: the last call ended without a booked, purposed meeting.
2. *No compelling event*: the pain is real but nothing makes it urgent now (Finch's lost cloud deal: same symptoms as a win, but no deadline).
3. *Single-threaded*: your contact is not the one deciding, or lost influence (Murray's lost RFP).
4. *Hidden agenda*: the real project is bigger than your piece (a platform migration, a sale of the company), and you are a line item (Finch).
5. *Priority, not pain*: they have the problem, but it ranks below others this year; a buyer may have 100 problems and budget for five (Harini).
6. *Bombarded*: too many touches made avoiding you easier than answering (Saad).
7. *Just busy*: usually it is not about you (Saad).

Fixes for 2-5 are in `references/stalled-deals-and-multithreading.md`. For 1, 6 and 7, run a sequence:

**Saad's five-touch close-out** (for a deal at decision stage):
1. Decision call, booked in advance: "You said you were facing [problem] and had tried [X]. This is our solution. Are we doing this?"
2. No answer or no decision, 1-2 days later: "Quick question: what's stopping us moving forward? Is it timing, price, or not being sure we can get you the result?" Whatever they answer, that is the objection to handle.
3. A few days to a week later: something light that shows you are human (Saad uses humour, GIFs or a short self-made video). Tone check for B2B: only with people you already have rapport with; in enterprise use a short personal video or a relevant customer story instead.
4. About two days later: "OK to close your file for now?"
5. The breakup: "Looks like the timing is off right now, so I'll close this for now. If you want to pick it back up, just reply and we'll restart." Then let go. Replies are usually "yes, close it" or "we just need more time", which reopens the conversation with a real date.

**Hormozi's value ladder** (deals cold for 2+ weeks; one rung at a time, call before each message):
1. Value: "You mentioned [problem]; a customer just sent me this." (their result)
2. Question: "What questions came up when you looked at [what I sent]?"
3. Bump: "[Name]?" then "Should I assume this isn't a priority right now?"
4. Re-offer: an opening or offer that is genuinely time-bound. Only say a slot or offer is scarce if it is.

**Elliott's rule for live opportunities**: rotate channels, and lead with a story from a happy customer with the same product rather than another check-in. "I thought of [customer] and what happened for them; wanted to share it." No reply needed.

**Martell's reason-to-call template**: "I was talking to [someone] and it reminded me of [resource]; sending it over in case it helps", plus one line leaving the door open to solve [their problem] faster.

**Phone persistence** (Saad): missed calls are not rejection. For a deal that nearly signed, call about every two weeks for at least three months; when they pick up, never "what happened?" but "Good to hear you, it's been a while. Did you end up solving [problem]?" They usually have not.

### 6. Nurture and re-engagement

- **"Come back in six months" is a pipeline asset** (Harini, Aitken). Get a specific month, put it in the calendar, and stay visible in between (connect, comment, share) without asking for time.
- **Never-ask nurture** (Venetz, Heath): personal, newsletter-style touches from the rep that only give. Saad's three allowed forms: proof, relevance, or a binary that turns a stuck "talk in two months" into a yes or no.
- **Roster of not-now prospects** (Saad): ICP-fit but not ready goes on a call-back list with permission to send material and call in 3-6 months. Ask for that permission on the call.
- **Re-engaging after a long gap** (Saad): lead with value. "Did you end up finding someone for [problem]?" or "We just found something in [their space] that surprised us; can I send it?"
- **Reuse signals later** (Michael): come back when the funded money is being spent, a new leader is 30-90 days in, or a competitor contract is near renewal.
- **Time the revival by the reason it stopped** (general practice):

| Why it stopped | When to come back | Hook |
|---|---|---|
| No budget this year | A month before their budget planning; ask on the call which month their financial year starts | "Planning for [year] usually starts about now. Is [problem] on the list?" |
| Chose a competitor | 6-12 months later, and about 90 days before their renewal | "How is [chosen option] working for [the problem you described]?" |
| Not a priority | Only on a trigger: new leader, funding, a related hire, an incident, a change in their market | The trigger itself |
| Timing ("next quarter", "after the launch") | The month they named, in the calendar now | "You said to come back after [event]. How did it go?" |
| Champion left | Within their first 30-90 days at the new company; start fresh with their replacement | Section I of the message library |
| Unknown | One binary at about 30 days, then nurture | "Is this a no, or a not-now?" |

  Changes on your side count as triggers: a new feature they asked for, a new plan that fits their size, a case study in their segment. **Repeat limits:** a second revival needs at least six months and a new hook; after that, once a year or on a trigger only. Start a new email thread rather than replying on the dead one.
- **Open deals keep signalling** (Gardner): an in-pipeline account researching competitors or new topics is still buying; respond with relevant content, without revealing that you track them.

### 7. After a loss

- **Thank them** (Fisher): a handwritten note thanking the buyer for the opportunity. In his story a director kept the card for years, said no other vendor had done it, and millions in later business came from that relationship. One anecdote, but cheap to copy.
- **Run a loss review** (Fisher, Finch, Murray): were the right relationships in place; was there a person or agenda you did not know about; was there a compelling event; did you challenge requirements that did not match their stated priorities; was there enough other pipeline. Ask "what did I not know?", not only "what should I have asked?" (Finch).
- **Keep the thread alive**: lost and disqualified prospects get a check-in months later (Saad). Track past champions: when they change jobs, contact them at the new company in their first 30-90 days (Michael, Aitken; one agency reported about 30% of new revenue from this, by Michael's account).

### 8. Multi-threading

A champion is not enough (Fisher). People get promoted, laid off or moved; a new leader brings a new agenda; a director's top priority may not be the VP's, and the VP is protecting what their own boss cares about.

- **Start on the first call** (Chan): ask who else is affected and who else will weigh in.
- **Map the people with the `deal-review` stakeholder map** (`skills/deal-review/references/qualification-and-stakeholders.md`); this section is about reaching them.
- **Liking you is not the same as driving the decision.** Test a champion by asking what they have got done internally before, and whether they will introduce you to the next person. Someone who gives information but cannot or will not move the deal is a coach.
- **Single-thread warning signs:** "I'll handle it internally"; no other name ever comes up; nobody new joins after the second meeting; the champion cannot describe the approval path. Use natural milestones (security review, pilot kick-off, proposal walk-through) as reasons to bring new people in.
- **How many**: Buckley's estimate is 6-10 people involved in mid-market decisions and 20+ in enterprise.
- **A different message per person**, tied to what each is measured, promoted or fired on (Harini, Aitken). Identical messages get compared (Gardner).
- **Make the contact a real champion** who walks you to the decision maker (Saad); ask to speak with the next team directly.
- **Most long B2B cycles are the same pitch repeated up the chain**, each person championing you to the next; about 2 in 10 need genuinely different conversations per person (Hormozi's estimate). Script both.
- **Verify what your champion says** through other people, including a leader (Finch). An owner can hide the real agenda on purpose.
- **Go bottom-up for information, top-down for decisions** (Fisher): people below the decision line give you the internal language and priorities to use higher up.
- **Partners can be a thread** (Finch): if a platform vendor's rep is in the deal, send them updates and offer information they cannot get. Done well, they build your product into their proposal instead of discounting it away.
- **Get on site** (Murray): "I'll be in the area anyway" turns a video call into lunch with the champion and answers questions you would otherwise guess at.
- **Fewer handoffs** (Leese): passing a ready buyer between five people on your side stalls deals.

Full playbook, account map and message-per-role templates: `references/stalled-deals-and-multithreading.md`.

### 9. Contact fatigue and stop rules

Persistence wins live deals; pestering loses them. Judge contact across **all channels and all people at the account together**: silence on email is not a reason to call more.

**Stop now** (and record it so no one else on your team contacts them):
- An opt-out, "please stop", "remove me", or an unsubscribe on any channel: stop on every channel, at once (working-rules §8).
- An explicit no with a reason: send at most one gracious close (message library N or J), then stop.
- A complaint or angry reply: stop the sequence and answer it personally (`reply-handling`).

**Pause:**
- Out-of-office: pause until a day or two after the return date.
- **Anyone at the account replies:** pause every sequence to every person at that account until a human decides what happens next.
- **A meeting is booked:** send only confirmations and reminders until it happens.
- The buyer gave a decision date: do not chase before it.

**Slow down** when you see decay: opens fade, replies shorten, meetings get rescheduled twice. Offer to slow down rather than pushing harder.

**Recommended caps for a live deal** (our defaults, not research findings; change them to fit your market):

| Rule | Default |
|---|---|
| Unanswered touches per week, all channels combined | 2 (3 in the week straight after a no-show) |
| Call attempts | 1 a day at most; no more than 3 a week |
| Unanswered touches in a row before changing channel or reason | 3 |
| Unanswered touches before the close-out (section 5) | about 5, over 2-3 weeks |
| Strategic accounts and existing customers | Half the above, and coordinated with the account owner |
| Re-permission after 60-90 days of silence | One note asking whether to keep in touch; no reply means nurture only |

**Three exit notes** (wording in message library section O): stopping ("I'll stop here"), pausing ("I'll come back in [month]"), and slowing down ("I'll send something only when it's genuinely useful").

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Ending a call with "I'll follow up next week" | Book date, time, purpose and attendees before hanging up |
| "Just checking in" / "bumping this" | Proof, relevance, the original reason, a binary, or a time |
| Sending the proposal as an attachment and waiting | Book a live walk-through when you promise the proposal; deliver by tomorrow |
| Daily calls and long paragraphs after one missed meeting | Space it out; one short message with two times; leave an easy way back |
| Guilt-tripping a no-show or a ghost ("you were supposed to...") | "Looks like we got our wires crossed"; "did you end up solving [problem]?" |
| Inventing scarcity ("someone else wants that slot") | Use urgency only when it is real; otherwise use the cost of the unsolved problem |
| Keeping dead deals in the pipeline for months | Five touches, permission to close the file, move to nurture |
| One contact in the account | Map 6-10 (mid-market) or 20+ (enterprise); a message per role |
| Taking the champion's account of the deal at face value | Verify with a second person and with a leader |
| Accepting RFP requirements that contradict their stated priorities | Challenge them, or qualify out early (Murray) |
| Forcing SMB pace on an enterprise buyer | BAMFAM each step, but let them run their process; stay visible through the drift |
| Using the same follow-up cadence for cold lists and live deals | Cold: short and stop. Warm: longer, value in every touch |
| Sulking after a loss | Thank-you note, loss review, keep the relationship |
| Two reps sequencing the same account after someone replied | Any reply pauses every sequence at the account |
| Calling more because email went unanswered | Count all channels together; respect the caps |
| Treating an out-of-office as ghosting | Pause until they are back |
| Reviving a lost deal every month with "any update?" | Time the revival to the reason it stopped, with a new hook |
| Stringing along a prospect who is not a fit | Disqualify kindly, name a better option or the milestone that would make them a fit |
| A recap that claims things the buyer never said | Only what is in the notes; gaps go in your private list |

## Where the experts disagree

| Question | Positions | Default for B2B/SaaS, and why |
|---|---|---|
| Fixed cadence or always-book-next? | Saad rejects fixed "day 1, 3, 5" cadences: every touch is a booked call. Hormozi and Murray run scheduled ladders. | **Book the next step every time; use a ladder only when booking failed.** A booked meeting with a purpose beats any sequence. |
| How long to persist with a quiet deal? | Saad: five touches, then permission to close the file; also "call every two weeks for three months" for a near-signer. Elliott: most sales come after the fifth attempt. Martell: the fortune is in the follow-up. | **Close the active file after about five touches over 2-3 weeks, then move it to nurture, not to the bin.** Clear pipeline, door left open. Near-signers get slow phone persistence. |
| Content-free bumps or value in every touch? | Murray: one-line bumps on cold threads. Martell, Elliott, Saad, Harini: every warm touch carries value. | **Value in every touch for warm deals.** One-line bumps are for cold sequences only. |
| Humour (memes, GIFs, self-made videos) | Saad reports strong reactions in his market (Gulf and India, services, WhatsApp). | **Only with existing rapport and in an informal market.** In enterprise or regulated buyers, use a short personal video or a customer story. |
| Cancel unconfirmed meetings? | Hormozi cancels unconfirmed calls 12 hours before and rebooks; built for high-volume inbound. | **Do not cancel in B2B/SaaS.** Confirm, remind, and if they miss it, run no-show recovery. |
| Pull meetings forward ("could we do it right now?") | Hormozi: same-day calls show and close better. | Good for inbound SMB leads with a single decision maker; skip for multi-stakeholder deals. |
| Speed vs patience | Hormozi: speed everywhere. Finch: enterprise buyers take 9-18 months; do not push. | **Be fast in everything you control** (responses, proposals, answers); **be patient with their process.** |
| Join an RFP | Many reps join every one. Murray now disqualifies by default unless he can shape the requirements. | **Join only if you can influence the criteria or already have a champion**; otherwise qualify out early. |

## Quality checklist (run before handing over)

- [ ] The situation is named, and for stalled or ghosting deals, the likely cause is named.
- [ ] Every message has a day, a channel and a purpose; the sequence ends in a clear close-out or a move to nurture.
- [ ] No message says "just following up", "checking in" or "bumping this".
- [ ] Each message carries proof, relevance, the original reason, a binary, or two specific times.
- [ ] Messages use the buyer's own words from the last conversation.
- [ ] Nothing guilt-trips, attacks or invents scarcity; any urgency is real.
- [ ] Next steps are specific: date, time, purpose, attendees.
- [ ] For deals with more than one stakeholder, at least one new person is named with a message tailored to their role.
- [ ] Tone fits the market and deal size (no memes in enterprise; no SMB pace forced on enterprise).
- [ ] Every customer, result and number came from the user; nothing invented.
- [ ] Stop rules checked: no opt-out ignored, no contact during an out-of-office, no sequence running at an account where someone replied, caps respected across channels.
- [ ] Any deadline or scarcity mentioned is real and the user can confirm it.

## Reference files

- `references/message-library.md` - ready-to-adapt messages for every situation: recaps, agendas, confirmations, no-shows, ghosting, breakups, nurture, re-engagement, loss notes. Read when writing any follow-up.
- `references/message-library.md` sections L-O - dated proposal and post-demo ladders, disqualification messages by reason, and exit notes.
- `references/stalled-deals-and-multithreading.md` - stall diagnosis with fixes, case lessons from lost and won enterprise deals, multi-threading at every stage and messages per role. Read for stuck deals, enterprise accounts and multi-threading.

## Related playbooks

- `reply-handling` - when the prospect has replied (an objection, a referral, an angry note, an out-of-office) and the job is answering it.
- `deal-review` - when you need to know whether a stalled deal is real, or need the stakeholder map before multi-threading.
- `closing` - when the silence is about price, terms or the proposal itself; the signature ladder lives in its proposal template.
- `objection-handling` - when "let me think about it" or "send me info" is really an objection to work through.
- `cold-email` - for people who never engaged; their cadence and limits are different.

## Learned from

- Saad Khaja (saadsells) - decision calls, the five-touch ghosting system, nurture rules
- Alex Hormozi - BAMFAM ladder, confirmation and no-show sequences, value ladder, pipeline inspection
- Dan Martell, Andy Elliott, Erik Fisher, Scott Leese (expert videos)
- Connor Murray and Eric Finch (Tech Sales With Higher Levels) - agenda invites, enterprise loss reviews, co-selling, cold vs warm cadence
- Contact-fatigue caps, silence-by-stage reading and revival timing are written as general practice and labelled as our defaults
- Sell Better (Daily Sales Show): Leslie Venetz, Heath, Jonathan Gardner, Will Aitken, James Buckley, Harini, Michael, Marcus Chan, Charlotte Lloyd
