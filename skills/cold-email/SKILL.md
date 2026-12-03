---
name: cold-email
description: Writes, rewrites and reviews B2B cold outreach - cold emails, LinkedIn connection notes and DMs, InMail, video and voice-note scripts, and multi-touch, multi-channel sequences. Covers subject lines, first lines, structure, length, personalisation by account tier, signal-based openers, calls to action (direct vs conversation-first), cadence, deliverability basics and handling email replies and objections. Has a review mode that scores a pasted draft against a checklist, lists the problems in order of impact and returns a rewrite. Use when the user says "write a cold email", "draft outreach to [persona]", "write a LinkedIn message", "build me a sequence/cadence", "review/tear down/fix my cold email", "why is nobody replying", "what should my follow-ups say", "how many touches", "subject line for", or pastes an outbound draft.
---

# Cold email and written outreach

This skill turns Claude into a disciplined outbound writer for B2B and SaaS. A cold message has one job: earn the next step (a reply or a meeting), not sell the product. It is read on a phone, in five seconds, by someone looking for a reason to delete it. The method below decides the goal first, builds relevance at the level the account deserves, says who you are, why them and what you want in one screen, ends on one clear ask, and then follows up quickly and briefly. It also runs as a reviewer: paste a draft and get a score, the problems ranked by impact, and a rewrite.

## How to use this skill

### Mode 1: write (email, DM or sequence)

1. **Collect inputs.** Ask only for what is missing, in one message:
   - Who: industry, company size, exact job title (one title, not "IT"), tier of the account (strategic / target / volume).
   - What you sell, stated as the problem it solves and the outcome for this persona; one or two customers or results you can name truthfully.
   - Why now: any signal (hiring, funding purpose, job change, site visit, download, stated initiative, competitor move). "None" is a valid answer.
   - Channel(s) available: email, phone, LinkedIn, text/WhatsApp (region matters).
   - Who is sending: rep, founder, or account team. A founder has a credibility advantage; write as one.
2. **Choose the goal**: start a conversation, or book a meeting (see "Pick the goal and size the ask").
3. **Choose the personalisation tier** (table below) and the matching skeleton from `references/email-skeletons.md`.
4. **Draft** email 1, then the follow-ups and other-channel touches from `references/sequence-library.md`. For LinkedIn, use `references/linkedin-and-dms.md`.
5. **Run the quality checklist** at the bottom on every message before handing it over.
6. **Output**: subject line options (2-3), the email, the follow-ups with send days, a one-line note on why this goal and tier, and what to test first.

### Mode 2: review a draft

Triggered when the user pastes outreach or asks "is this good / why no replies / tear this down".

1. Ask for context only if it changes the verdict: persona and title, the goal, and whether it is touch 1 or a follow-up. If not given, state your assumption and continue.
2. **Score** it with the 10-point rubric below (0, 1 or 2 per line, total out of 20).
3. **List the problems in order of impact**, using the impact order in the rubric. For each: what is wrong (quote the words), why it costs replies, the fix.
4. **Rewrite** it, keeping the sender's facts and claims; never invent customers, numbers or results. Mark any placeholder the user must fill as [like this].
5. Give a short "what to test next" line: one variable only.
6. If the problem is upstream (wrong persona, no offer, deliverability), say so plainly; better copy will not fix it.

Worked teardowns to model the tone and depth on: `references/review-examples.md`.

### Review rubric (score each 0 / 1 / 2)

Listed in order of impact. When ranking problems, a low score higher in this list outranks one lower down.

| # | Check | 2 = | 0 = |
|---|---|---|---|
| 1 | **Will it arrive and render?** | Plain text, no images or video in touch 1, merge fields correct, sent from a warmed secondary domain | Image or attachment in cold touch 1, broken "{first_name}", primary domain at volume |
| 2 | **Right person, one problem** | Written for one title in one segment; the problem is one this role owns | "Anyone in IT"; problem belongs to another role (oven-safe containers pitched to a marketing manager) |
| 3 | **Opening is about them, and specific** | A real observation, trigger or segment priority they will recognise | Fake personalisation ("fellow alum", "saw we both love dogs"), repeated news ("congrats on the raise"), or opens with the sender |
| 4 | **One clear ask, no passive language** | One direct, specific ask sized to the reader | "Worth a chat?", "if you're interested", "I'd love to", two asks, or no ask |
| 5 | **Value as their outcome** | What similar companies achieved or stopped suffering | Features, funding, "market leader", "AI-powered platform" |
| 6 | **Who / why / what in one screen** | Reader knows who you are, why them, what you want by the end of the screen | Has to scroll; the point arrives in paragraph three |
| 7 | **Length and format** | Under ~100 words (70-80 ideal) or 4-6 sentences; short paragraphs; plain words | Five paragraphs, acronyms, walls of text, bold and italics |
| 8 | **Believable proof** | Peer or larger look-alike, specific and modest claim | Logos from outside their world, "triple your revenue", self-awarded prizes |
| 9 | **Their language, honest tone** | Uses the buyer's words; "learn/understand" over "show"; clearly a sales message | Jargon from your own deck; "I saw you spent 17 minutes on our pricing page"; disguised as non-sales |
| 10 | **Subject and preview** | Short, specific, about them, coherent with the from-name; preview line earns the open | Clickbait, fake "Re:", generic "Quick question" with a generic body |

Score bands: 17-20 send it and test; 12-16 fix the top two problems first; under 12 rewrite from the skeleton.

## The method

### 1. Upstream before copy

Most "bad email" problems are targeting or offer problems.
- **Narrow until the email writes itself** (Finch). Industry, sub-sector, size band, one title, and if possible a skill or tech filter. Venetz's rule: at least five filters before any outreach, four firmographic and one single job title.
- **The offer is the product framed for one person with one problem** (Margaret). One product needs a different message per stakeholder: the budget holder, the hands-on team and IT each hear the outcome they are measured on.
- **Keep claims believable.** "Hit your KPIs in 3 months instead of 9" beats "double revenue" (Harini). Big claims lower the reader's belief that it will work.
- **"AI for X" and "flexible platform" pitches read as nice-to-have** (Finch). Lead with one purpose-built use case for one narrow segment, phrased as a problem already solved.
- **Deliverability comes before copy** (Margaret, Sell Better): never cold-send from the main company domain; use separate, warmed domains; up to 3 mailboxes per domain and up to 30 sends per mailbox per day; keep bounces under 3% (5% at most; around 7% means something is broken). Skipping warm-up burns the setup in 2-3 months.

### 2. Pick the goal and size the ask

Decide before writing: **start a conversation** or **book a meeting** (Finch). The email is not there to sell the product.

| Situation | Goal | Ask |
|---|---|---|
| Senior exec at a large company, cold, no signal | Conversation | A point-of-view question: "Does this match what you're seeing, or am I off base?" |
| Technical user, or someone who avoids salespeople | Conversation | A question about their work: "Anything in particular you're hoping to build?" |
| Inbound trial, download or webinar sign-up | Conversation first | A question that separates browsers from buyers before you spend 30 minutes |
| Mid-level contact, small-company CEO, strong relevance | Meeting | Direct and assumptive: "What does your availability look like later this week?" |
| High-intent first-party signal (pricing page, demo-link click) | Meeting | Time, framed as working out which problem matters most |
| Back-and-forth would take longer than a 15-minute call | Meeting | Two specific times |
| Strategic account, a colleague of theirs already spoke to you | Meeting | Reference the colleague, then ask for time |

Two rules apply to every ask, whatever its size:
- **No passive language** (Murray, his number-one fix). Cut "worth a chat?", "is this worth exploring?", "I was hoping to", "if you're interested", "if you're free", "I'd love to". A tentative ask does not require an answer, so it does not get one. A direct ask draws a yes, a no or an objection, and each can be worked.
- **One ask, and it must be clear this is a sales conversation** (Finch). Too-soft offers ("free audit", "looking for feedback") attract people who want free advice and leave when you sell.

Escalate the ask across touches as engagement appears (Venetz, Heath): question, then resource, then conversation, then meeting.

### 3. Personalisation by tier

Personalisation depth is a budget decision. Murray (segment templates, 100+ a day) and Fisher (every email relevant and personal) converge on tiering.

| Tier | Accounts | Research per contact | Relevance comes from | Opening line |
|---|---|---|---|---|
| **A: strategic** | A handful a week | Deep: 10-K, earnings call, posts, what colleagues inside told you | Their stated priorities, internal language, what the person values | "I spoke with [name/role] and understand [priority] is a big focus this year." (Murray: the strongest line available) |
| **B: triggered** | Accounts showing a signal | Minutes: read the actual article, job post or page | A trigger: signal + context + a hypothesis about a problem now | "Because you just [signal], [predicted problem] is likely." (Heath) |
| **C: segment** | The volume list | None per contact; hours per list | Priorities and outcomes the title in that industry owns | "I'm part of the [team] that supports [segment]..." (Murray) |

**Do the work up front by list** ("coil the spring", Murray): two days to a week building lists by title x industry, one template per list, then each morning change only name and company. He says 80-90% of email results come from that preparation, and it took him from 10 emails a day to 100 in an hour.

**Signal, trigger, hypothesis** (Heath, Venetz):
- A signal is an event (funding, hiring, a new exec, a download). A trigger is the signal plus the context that explains why now. "I noticed X, want to buy?" treats the signal as the message.
- Read the source. A funding article usually says what the money is for; connect to that, not to the round itself.
- Stack signals: two or more on one account beat any single one and write the message for you (Gardner).
- Be specific: "hiring two systems analysts while still on [legacy system]" beats "saw you're hiring" (Aitken).
- Match the ask to awareness: problem-aware, option-aware, vendor-aware (Venetz). A webinar registrant is not asking for a demo.
- Prioritise each day: your own site visitors on high-intent pages first, then third-party intent, then the rest (Gardner).

**Never be creepy, never fake it.**
- Do not reveal tracking: no "you spent 17 minutes on our site", no stating their renewal date (Michael, Aitken). Act on the knowledge without naming it, or hedge: "it looks like you might be using [tool]". Public facts (a job ad naming the tool) are fine.
- Fake familiarity ("fellow Eagle", "both dog dads", "congrats on the new role") is the opposite of personal when everyone sends it (Murray).
- AI first-line personalisation worked for about a month until everyone did it (Rudeegraap). What still works: one AI-written sentence linking this title's problem to your product, built from real data, inside a proven template.

### 4. Structure of email 1

All the frameworks in the notes share a shape: **about them, why it matters, one ask**. Pick by tier and goal; full templates in `references/email-skeletons.md`.

| Framework | Parts | Best for | Source |
|---|---|---|---|
| Who / why / what | Who I am (team, that I support you or your industry) -> priorities my team works on and outcomes -> direct ask for time | Tier C volume, account-team framing | Murray |
| Observation / value / CTA | Observation about them -> what similar companies achieved -> right-sized ask | Tier B, founders, senior readers | Finch |
| Signal -> problem -> solve -> CTA | The signal, the problem it implies, how you solve it, simple human ask | Tier B | Matt (Prospeo) |
| Why you, why now, why me | Why this person, why at this moment, why hear it from me | Tier B | Aitken |
| SMART | Show you know their world, map the facts, acknowledge the cracks, reveal the impact, take one small action | Tier A/B, problem-led | Heath |
| Narrow list + trigger -> hypothesis -> outcome value -> one ask, proof first | Social proof early to beat status-quo distrust | Tier B | Venetz |

**First line.** It decides the delete. Options, strongest first: an internal reference (Tier A); a first-hand observation (Finch bought the hotel's to-go food and photographed the packaging); a "because" line predicting a problem from a trigger (Heath); the segment priority itself (Tier C). Not: "I hope this finds you well", "My name is X and I'm a Y with 2 years' experience", "congrats".

**Value.** Phrase it as "we have helped several [similar companies] achieve [result] / stop [problem]", never "our feature does X" (Finch). Nothing about your funding, product category or market position. Named look-alike customers are the best proof; otherwise numbers from your own customers ("30 CPOs told us"); never self-awarded prizes (Venetz). Proof from outside their niche hurts (Finch).

**Words.** "I'd like to learn/understand more about..." gets more replies than "I'd like to show you...", which reads as "I'd like to sell you something" (Buckley, Gardner). Collect the buyer's own phrases from call transcripts and reuse them (Margaret). Sign off "Thanks in advance", not "Warmest regards" (Murray).

**Length and format.** Under 100 words, 70-80 ideal, plain words, readable on one phone screen without scrolling (Matt). Murray: 4-6 sentences in three short paragraphs. Finch: about three sentences. If you need more than that, send a short custom video instead, from touch 2 onward.

**Subject lines.** The notes give little data here; apply the same rules as the body. Short, specific, about them, plainly a work email, coherent with the from-name and address (Margaret). Examples from the notes: an observation ("[City] location using styrofoam", Finch); a pointer for a cross-channel touch ("The idea I mentioned on LinkedIn", Kelly/Buckley). Never fake "Re:" or "Fwd:". Generate 2-3 options and test one variable at a time.

**Match the angle to the buyer** (Margaret, Aitken): founders and sales or marketing leaders often respond to ego or fear of missing out; CTOs and analytical roles to ROI and numbers. Test one against the other per persona.

### 5. Follow-up and cadence

Most email meetings come from follow-ups, not the first send: 70-80% in Murray's experience, 80%+ in Finch's. Do not judge a template on first-send replies. Full sequences, with days and wording, in `references/sequence-library.md`.

Default cold cadence for B2B/SaaS:
- **Email 1 plus three follow-ups in 7-10 days**, every 24-48 hours (Murray: replies drop sharply when gaps pass 48 hours; weekly Monday bumps look automated). Calls on the days between emails.
- **Follow-ups are replies on the same thread**, so the first email sits underneath, and they point back to it. One or two lines each.
- **Then stop and move to a fresh list**; recycle the old list in 6-8 weeks (Higher Levels). Finch: if 2-4 touches get nothing, it is "pretty much a wash". Harini and Margaret: three or four cold touches, then sign off.
- **Never "just following up", "bumping this", "any thoughts?"** with nothing behind it. Each bump either restates the ask (Murray), restates the hypothesis (Venetz), or adds one piece of proof (Finch: case studies belong in emails 2-3, not 1).
- **Break the sequence on a buyer-initiated signal**: a click, forward, site visit, download or a calendar click without booking means step out of automation and do something specific (Venetz, Aitken).
- **Call on any reply**, including a negative one (Lloyd). A reply on one channel does not confine you to it.

### 6. Multi-channel

Email alone is not enough for accounts that matter. Use at least two channels, ideally three (Murray); almost nobody follows an email with a call. How the experts combine channels is in `references/sequence-library.md`; LinkedIn detail is in `references/linkedin-and-dms.md`. Key rules:
- Fill the email and phone buckets first; add LinkedIn after (Murray sees a third channel as try-hard at SDR level; Sell Better guests see it as essential). Use the channel where they respond.
- Images look like phishing in cold email; on LinkedIn almost nobody sends a photo or video, so it stands out (Finch).
- No video in a first cold email (spam risk); use it from email 2 (Kelly, Buckley).
- WhatsApp and text are normal and often the most responsive channel in Latin America and the Middle East (Lloyd; Saad sells over WhatsApp in the Gulf and India); use with care in North America and Europe (Lloyd). Check local consent rules before texting cold.

### 7. Replies and email objections

Three reply types (Murray): **hard no** (accept it, remove them), **yes** (book it now, send the invite), **objection** ("we have a solution", "no budget", "not a priority"): acknowledge it, then give one reason meeting still makes sense, and ask again. Keep an objection reply bank: a base answer per common objection, plus one line of context per prospect. Reply templates are in `references/email-skeletons.md`.

Read a new campaign in phases (Mahrle, Matt): first only bare negatives, then negatives with context ("wrong person" -> change the title; "we already use X" -> say you work alongside it), then positive replies. Zero replies usually means wrong person, wrong problem or weak offer.

### 8. Test by hand, then scale

- Hand-write 25-50 emails on the framework before automating (Finch). No replies: the email or targeting is the problem. Replies but no meetings: change the CTA or what you send next, and ask on the thread why not.
- Start with three very different emails; once one wins, change one element at a time (subject, then the middle sentence).
- Automate to ~200 of the same persona; if it keeps 80-90% of the manual result, go to 1,000 (Finch).
- Founders: manual outreach (50-100 direct messages a week, signed as the founder) until 5-10 meetings are booked, before buying tools (Finch). Sending a weak message to 10,000 instead of 100 fixes nothing.
- Run several narrow campaigns, keep the winners (Prospeo: 17 campaigns split by team size and role; 9% reply on the first 3,000, half of it interested; six kept and scaled - Matt's figures).
- Paste anything sent at scale by hand once and check merge fields (Matt, Mahrle).

### Benchmarks (each is the speaker's claim, not a law)

| Figure | Claimed by |
|---|---|
| Global cold-email reply rate 1.5-3% | Margaret (Woodpecker) |
| Cold-email reply rates as low as 1% | Leese |
| Bounce under 3%, 5% max, ~7% = broken | Margaret |
| 3 mailboxes per domain, 30 sends per mailbox per day | Margaret |
| 70-80% of email meetings come from follow-ups | Murray (own experience) |
| 80%+ of email meetings come from follow-ups | Finch |
| Replies drop sharply when follow-ups are more than 48 hours apart | Murray |
| 100+ emails a day including follow-ups in about an hour, once lists are built | Murray |
| ~10% of replies to a conversation-first sequence go on to close | Margaret |
| Recent job changers 63% more likely to respond in first 90 days | LinkedIn (via Rivero) |
| Finch's inbox: 50+ cold emails a day, ~1% worth a reply | Finch |
| Direct mail 5-9x email response | Rudeegraap (vendor-sourced; he sells it) |

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Selling the product in email 1 | Sell the next step only: a reply or a meeting |
| The enablement email: five paragraphs, use cases, big logos (Murray) | Three short paragraphs; one outcome line; one ask |
| The guru email: choppy lines, fake personal hook, "Worth a chat?" (Murray) | Plain professional who/why/what with a direct ask |
| Opening with yourself (years of experience, your company's story) | Open with their world; your credentials go in one clause at most |
| "Congrats on the raise" (everyone sends it) | Read what the money is for and connect to that, or wait six months until the money is spent and something is not working (Michael) |
| Value before understanding ("these exact challenges" = your challenges) | Name a problem any company like theirs has, in their terms |
| Vague, heavy CTA ("anything you'd like AI to do for you?") | A question answerable in one line, or two specific times |
| Proof from outside their niche | Peer or larger look-alike; geographic proof for local SMBs |
| Long cadences of 15-20 automated touches | 4 emails in ~8 days, calls between, then a fresh list |
| "Just following up" | Restate the ask or the hypothesis, or add one proof point |
| Identical email to five people at one account | Vary the message per contact; they get compared and binned (Gardner) |
| Automating before anything works | 25-50 by hand, then 200, then 1,000 |
| Switching approach every few days after a LinkedIn tip | Change one variable per test, on enough sends to read |
| Criticising their website or product in line one | Observation as a question: "Is [gap] deliberate, or something you're working on?" |

## Where the experts disagree

| Question | Positions | Default for B2B/SaaS, and why |
|---|---|---|
| Ask for a meeting on touch 1? | Murray, Gardner (high intent), Saad: yes, directly. Harini, Margaret, Heath, Venetz, Kelly: never on the first written touch; ask if your read is right. Finch: depends on reader | **Size the ask by seniority and signal** (table in section 2), but always one direct ask with no passive wording. Murray's evidence is volume SDR work into mid-level buyers; the conversation-first camp sells to seniors and technical buyers who will not book cold. |
| "Worth a chat?" / "am I off base?" | Murray bans interest-based CTAs. Finch uses point-of-view questions. | A point-of-view question is fine if it requires an answer and is specific ("Does [X] match what you're seeing?"). "Worth a chat?" is not: it asks for nothing. |
| Personalise every email vs templates by segment | Fisher: personalise; templated sequences fail. Murray: segment templates, deep research for a few. | **Tier it.** A = deep, B = trigger, C = segment. |
| Content in follow-ups | Murray: one-line bumps that only point back. Finch, Harini, Elliott: every touch adds value (case study, resource). | One-line bumps for cold sequences, with **one** proof touch (case study) as email 3. Content-heavy nurture is for engaged prospects (see the `follow-up` skill). |
| Sequence length | Murray: 4 emails in 7-8 days. Finch: 3-7 emails over 2-3 weeks. Lloyd: 4 calls, 4 emails, 4 LinkedIn, 4 other over 20-30 days. Elliott: past 5 attempts. | **Short for cold, long for warm.** Cold: ~4 emails plus calls in 7-10 days. Strategic Tier A accounts: Lloyd-style multi-channel over 3-4 weeks, every touch hand-made (Buckley: effort follows deal size). |
| LinkedIn as a third channel | Murray: can look try-hard at SDR level. Sell Better guests: essential, especially video. | Add LinkedIn for Tier A/B and for people active in the last 30 days; skip it for volume Tier C until email and phone are running. |
| Voice notes on first contact | Lloyd, Buckley: for. Anthony: against (no transcript, some dislike them). | Not on first contact; a 15-30 second native video does the same job. |
| Blank vs noted connection request | Buckley blank; Anthony with a note for unknown brands; Chelsea: depends on tool | Note if you are unknown to them; blank after a call, intro or past relationship. |
| Is cold email dying? | Several Sell Better guests and Leese: weak alone. Murray: fastest way for a new rep to ramp. | Email works as one channel of several, with fixed deliverability and narrow lists. |

## Quality checklist (run on every message before handing it over)

- [ ] Goal named: conversation or meeting. One ask, sized to the reader, no passive wording.
- [ ] Written for one title in one segment; the problem is one this role owns and is measured on.
- [ ] First line is about them and specific; no fake familiarity, no "congrats", no "hope this finds you well".
- [ ] Who / why / what all visible on one phone screen; under ~100 words.
- [ ] Value stated as outcomes for similar companies; no features, funding or "leading platform".
- [ ] Every claim, customer and number came from the user. Nothing invented. Placeholders marked [like this].
- [ ] Nothing reveals tracking data; nothing pretends not to be a sales message.
- [ ] No images, attachments or video in a cold touch 1; merge fields correct.
- [ ] Follow-ups are on-thread, 1-2 lines, 24-48 hours apart, and each restates the ask, the hypothesis or adds one proof point.
- [ ] Sequence stops after ~4 cold emails, with a clear close-out, and says what happens next (fresh list, recycle date).
- [ ] In review mode: score shown, problems ranked by the rubric's impact order, rewrite included, one thing to test next.

## Reference files

- `references/email-skeletons.md` - fill-in templates for every situation (volume, triggered, strategic, founder, inbound, re-intro, warm intro gone quiet) and email reply/objection templates. Read when drafting any message.
- `references/sequence-library.md` - multi-touch, multi-channel sequences with days, channels and wording. Read when the user asks for a cadence or follow-ups.
- `references/linkedin-and-dms.md` - LinkedIn profile, connection notes, DMs, video and voice notes, InMail, text/WhatsApp. Read for any non-email written channel.
- `references/review-examples.md` - worked teardowns with before/after. Read before reviewing a user's draft.

## Learned from

- Connor Murray (Tech Sales With Higher Levels; Oracle SDR and SDR manager)
- Eric Finch (Tech Sales With Higher Levels)
- Kris Rudeegraap (guest, Tech Sales With Higher Levels)
- Sell Better (Daily Sales Show): Leslie Venetz, Heath (Mixmax), Jonathan Gardner, Will Aitken, James Buckley, Jed Mahrle, Matt (Prospeo), Margaret (Woodpecker), Harini, Michael (Clay partner), Chelsea and Anthony (LinkedIn), Veronica Rivero, Charlotte Lloyd, Donald Kelly
- Erik Fisher, Scott Leese, Dan Martell, Andy Elliott (expert videos)
- Saad Khaja (saadsells) - written follow-ups and "email only books the meeting"
- Alex Hormozi - outbound channel order and SMS outreach
