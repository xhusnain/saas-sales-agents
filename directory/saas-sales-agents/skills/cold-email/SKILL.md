---
name: cold-email
description: 'Use whenever the user writes, rewrites or judges outbound messages to prospects: cold emails, subject lines, first lines, LinkedIn connection notes and DMs, video scripts, multi-touch sequences, replies to inbound demo requests, or messages to a specific title or seniority. Review mode scores a pasted draft and rewrites it. Use it even for a quick ''make this shorter''. For sending setup, spam or LinkedIn limits, see email-deliverability; for answering replies, see reply-handling.'
---

# Cold email and written outreach

A cold message earns the next step (a reply or meeting), not a sale. It is read on a phone in five seconds by someone looking for a reason to delete it. Decide the goal, build relevance by tier, say who / why / what in one screen, one clear ask, brief fast follow-ups.

Before starting: read .agents/sales-context.md if it exists, and follow `${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md`.

**Headline number: positive replies ÷ emails sent** (positive = interested, asks to meet, or refers you to the right person). Opens are unreliable since privacy proxies; total replies count opt-outs as success. Opt-out and complaint rates are the guardrails.

## Mode 1: write

1. **Inputs** (ask what sales-context lacks, in one message): industry, size, one title, tier; problem and outcome for this persona, 1-2 true results; why now ("none" is valid); channels; sender (a founder writes as one).
2. **Goal**: conversation or meeting (section 2). 3. **Tier** (section 3) and skeleton in `references/templates.md`.
4. **Draft** email 1, follow-ups and other channels (`references/templates.md`; LinkedIn in `references/linkedin-and-dms.md`).
5. **Run the lint checklist and quality checklist**; fix or justify every finding.
6. **Output**: 2-3 subjects, the email, follow-ups with send days, one line on why this goal and tier, what to test first.

## Mode 2: review

1. Ask context only if it changes the verdict; else state your assumption. 2. Score (0/1/2 per row, /20). 3. Problems in impact order: quoted words, why it costs replies, fix.
4. Rewrite keeping the sender's facts; never invent customers, numbers or results; placeholders as [like this].
5. One "test next" line, one variable. 6. Upstream problem (persona, offer, deliverability)? Say so; "nobody replies", spam or bounces go to `email-deliverability` first.
7. Quote any AI tell found. Worked example: `references/templates.md`.

### Rubric (impact order: a low score higher up outranks one lower down)

| # | Check | 2 = | 0 = |
|---|---|---|---|
| 1 | Arrives and renders | Plain text, merge fields right, warmed secondary domain | Attachment in touch 1, broken "{first_name}" |
| 2 | Right person, one problem | One title, one segment, a problem this role owns | "Anyone in IT"; another role's problem |
| 3 | Opening about them | Real observation, trigger or segment priority | Fake familiarity, "congrats on the raise", opens with sender |
| 4 | One clear ask | One direct ask sized to the reader | "Worth a chat?", "if you're interested", "I'd love to", two asks, none |
| 5 | Value as outcome | What similar companies achieved / stopped suffering | Features, funding, "AI-powered platform" |
| 6 | Who / why / what in one screen | All clear before scrolling | Point arrives in paragraph three |
| 7 | Length, format | Under ~100 words (70-80 ideal), short paragraphs | Walls of text, acronyms, bold |
| 8 | Believable proof | Peer or larger look-alike, modest and specific | Out-of-world logos, "triple revenue", self-awarded prizes |
| 9 | Their language, honest | Buyer's words, "learn" over "show", clearly sales | Jargon, revealed tracking, disguised, 2+ AI tells |
| 10 | Subject, preview | Short, specific, about them, fits from-name | Clickbait, fake "Re:", generic "Quick question" |

Bands: 17-20 send and test; 12-16 fix the top two; under 12 rewrite from a skeleton.

### AI-tell check

Flag **patterns**, not words ("help", "leverage" are fine in a normal sentence). Two or more tells scores 0 on row 9; none in the first line.

- **Set-up and twist**: "This isn't about X. It's about Y." / "Not just X, but Y." -> say Y.
- **Self-answered question**: "The result? Fewer no-shows." -> a plain sentence.
- **Colon or dash reveal**: "Here's the thing:", "The truth is -" -> start with the point.
- **Triplets, rhythmic negation**: "smarter, faster, more connected"; "No contracts. No setup. No headaches." -> keep the one that matters.
- **Stock openers**: "I hope this finds you well", "I wanted to reach out", "I'll be honest", "in today's fast-paced world" -> open with their world.
- **Inflated stakes**: "game-changer", "unlock your potential", "next level", "revolutionise", "cutting-edge" -> name the change and its size.
- **Mirror flattery**: "Your impressive journey", "blown away by your post" -> a specific observation or nothing.
- **Symmetry, typography**: equal paragraphs, all fragments, no contractions; long dashes, curly quotes, bold, emoji -> type it as to one colleague.

### Lint checklist (apply line by line; a heading, "Subject:" line or `---` starts a new touch; ignore sign-offs)

| Check | Flag when |
|---|---|
| Length | Touch 1 over 100 words; follow-up over 60 |
| Asks | Touch 1 with no question/ask; any touch with 2+ (self-answered questions count) |
| Passive ask | "worth a (quick) chat/call", "if you're interested/open/free", "I'd love to", "I was hoping to", "is this worth exploring", "would it make sense to", "would you be open to" |
| Links | Any link in cold touch 1 (error: move it later); 2+ links in any touch |
| Subject | "Re:"/"Fwd:" on touch 1 (error, deceptive); over ~50 characters (aim under 40); "!" or shouting capitals |
| Spam phrases | act now, limited time, 100% free, risk-free, click here, buy now, guarantee(d), no obligation, urgent, winner, make money, last chance, free gift |
| Formatting | 4+ letter capitalised words that aren't common acronyms; 2+ "!"; emoji; bold; repeated currency symbols; long dashes |
| Merge fields | Raw `{first_name}`, `{{x}}`, `%FIELD%`, `[[x]]` (error: confirm each resolves, with a fallback); any [placeholder] left must be filled truthfully |
| False stop | "if I don't hear back", "I'll take that as a no", "this is my last email" while touches remain (error) |
| Self-focus | 25+ words and I/we/our/us exceeds you/your by more than one (opt-out line excluded) |
| Opt-out | Cold email touch without "Reply 'no thanks' and I won't email again" or similar (error) |
| Sequence | More than 6 email touches |

## The method

### 1. Upstream before copy

- **Narrow until the email writes itself** (Finch); Venetz: at least five filters, four firmographic plus one job title.
- **Offer = the product framed for one person with one problem** (Margaret); budget holder, users and IT each hear their own outcome.
- **Believable claims**: "hit your KPIs in 3 months instead of 9" beats "double revenue" (Harini). "AI for X" reads as nice-to-have; lead with one use case, phrased as a problem already solved (Finch).
- **Deliverability first** (Margaret, Sell Better): never the main domain; warmed secondary domains, up to 3 mailboxes each, 30 sends per mailbox per day; bounces under 3% (5% max, ~7% = broken); no warm-up burns it in 2-3 months. Setup: `email-deliverability`.

### 2. Goal and ask

| Situation | Goal | Ask |
|---|---|---|
| Senior exec, large co, cold, no signal | Conversation | "Does this match what you're seeing, or am I off base?" |
| Technical user / avoids sales | Conversation | "Anything in particular you're hoping to build?" |
| Trial, download, webinar sign-up | Conversation first | A question separating browsers from buyers |
| Mid-level, small-co CEO, strong relevance | Meeting | "What does your availability look like later this week?" |
| High-intent first-party signal | Meeting | Time to work out which problem matters most |
| Back-and-forth longer than a 15-minute call | Meeting | Two specific times |
| Colleague of theirs already spoke to you | Meeting | Reference them, ask for time |

**No passive language** (Murray's number-one fix): a tentative ask needs no answer, so gets none; a direct ask draws yes, no or an objection, each workable. **One ask, plainly sales** (Finch): "free audit" or "feedback" offers attract people who leave when you sell. Escalate as engagement appears: question, resource, conversation, meeting (Venetz, Heath).

### 3. Personalisation by tier

| Tier | Research | Relevance from | Opening line |
|---|---|---|---|
| A strategic (a handful a week) | Deep: 10-K, earnings call, posts, insiders | Stated priorities, internal language | "I spoke with [name/role] and understand [priority] is a big focus this year." (Murray: strongest available) |
| B triggered | Minutes: read the actual source | Signal + context + hypothesis | "Because you just [signal], [predicted problem] is likely." (Heath) |
| C segment (volume) | Hours per list, none per contact | Priorities the title owns in that industry | "I'm part of the [team] that supports [segment]..." (Murray) |

- **Coil the spring** (Murray): build lists by title x industry, one template per list, then change only name and company; he credits 80-90% of results to it (10 emails a day became 100 in an hour).
- **Trigger = signal + why now** (Heath, Venetz). Read the source (what the funding is for). Stack 2+ signals (Gardner). Be specific: "hiring two systems analysts while still on [legacy system]" (Aitken). Match the ask to awareness: problem-, option-, vendor-aware (Venetz).
- **Never creepy, never fake**: never reveal tracking or their renewal date (Michael, Aitken); act on it or hedge ("it looks like you might be using [tool]"). Fake familiarity ("fellow Eagle") is the opposite of personal (Murray). AI first lines worked a month until everyone used them (Rudeegraap); one AI sentence linking this title's problem to your product, from real data, in a proven template still works.

### 4. Email 1

Shape: **about them, why it matters, one ask**. Frameworks: who/why/what (Murray, Tier C); observation/value/CTA (Finch, Tier B, seniors); signal -> problem -> solve -> CTA (Matt, Prospeo); why you, why now, why me (Aitken); SMART: Show their world, Map facts, Acknowledge cracks, Reveal impact, Take one small action (Heath); trigger -> hypothesis -> outcome, proof early (Venetz).

- **First line**, strongest first: internal reference; first-hand observation (Finch photographed a hotel's to-go packaging); "because" line; segment priority. Never "hope this finds you well", "My name is X with 2 years' experience", "congrats".
- **Value**: "we've helped several [similar companies] achieve [result]", never features (Finch). Named look-alikes best, else your customers' numbers; never self-awarded prizes (Venetz); out-of-niche proof hurts (Finch).
- **Words**: "learn/understand" beats "show you" (Buckley, Gardner); reuse buyers' phrases (Margaret); "Thanks in advance" (Murray).
- **Length**: under 100 words, 70-80 ideal, one phone screen (Matt); 4-6 sentences in three short paragraphs (Murray); ~3 sentences (Finch). More to say? A short custom video from touch 2.
- **Subject**: short, specific, about them, plainly work, fits the from-name (Margaret), e.g. "[City] location using styrofoam" (Finch). Never fake "Re:".

**By seniority** (general practice, consistent with Margaret and Murray):

| Band | Length | Talk about / avoid | Ask |
|---|---|---|---|
| C-level, founder of 200+ | 2-3 sentences | Revenue, risk, board priority, peer outcome / features | Point-of-view question, or pass-down "Who owns [problem] on your side?" |
| VP / head | 3-4 | Team metric reported upward, cost, peer result / product detail | Short call, or question about their plan |
| Manager | 3-4 | Daily pain, looking good to the boss / ROI talk | Direct ask plus two forwardable lines |
| Individual contributor | Short | Work gets easier, concrete example / mandates | Question or resource, no pushy meeting |
| Small-co founder (<50) | 3-4 | Growth constraint in numbers / corporate talk | Direct ask with times |

Pass-down replies become referrals ("[Name] suggested I contact you", only if true). Founders and sales/marketing leaders answer to ambition or fear of missing out, CTOs to ROI (Margaret, Aitken).

### 5. Follow-up and cadence

Most email meetings come from follow-ups (70-80% Murray; 80%+ Finch); never judge a template on first sends.
- **Email 1 + three follow-ups in 7-10 days**, 24-48 hours apart (Murray: replies drop sharply past 48 hours; weekly Monday bumps look automated); calls between. On-thread, 1-2 lines.
- **Then stop; fresh list; recycle in 6-8 weeks** (Higher Levels). Finch: nothing after 2-4 touches is "pretty much a wash".
- **No "just following up"**: restate the ask (Murray), the hypothesis (Venetz), or add one proof point (case studies in emails 2-3, Finch).
- **Break the sequence on a buyer signal** and act personally (Venetz, Aitken). **Call on any reply**, even objecting (Lloyd), never after an opt-out or angry reply. **Any reply stops every channel**; next step is human (`reply-handling`).

### 6. Multi-channel

Two channels minimum, ideally three (Murray); almost nobody follows an email with a call. Email and phone first, then LinkedIn for Tier A/B and recent posters. Images look like phishing in email but stand out on LinkedIn (Finch). No video in cold email 1 (Kelly, Buckley). WhatsApp/text: see `references/linkedin-and-dms.md`.

### 7. Replies

Murray: **hard no** (accept, remove), **yes** (book now), **objection** (acknowledge, one reason to meet, ask again); lines in `references/templates.md`, batches to `reply-handling`. Read a new campaign in phases (Mahrle, Matt): bare negatives, negatives with context ("wrong person" -> change title), then positives.

### 8. Test by hand, then scale

Count each person's first reply only; exclude out-of-office and bounces. Example: 1,000 sends x 5% replies x 10% positive = 5; 1,000 x 1% x 70% = 7, so the second wins. A winner that raises opt-outs or complaints is not one. Set pass/fail before launch; read after the full sequence.
- Hand-write 25-50 first (Finch). No replies: email or targeting; replies, no meetings: change the CTA.
- Three very different emails, then one element at a time (subject, then middle sentence).
- Automate to ~200 of one persona; at 80-90% of the manual result go to 1,000 (Finch). Founders: 50-100 hand-written DMs a week until 5-10 meetings before buying tools (Finch).
- Many narrow campaigns, keep winners (Matt, Prospeo: 17 by team size and role, six kept). Paste one by hand to check merge fields.

### 9. Inbound (speed to lead)

Saad calls every inbound enquiry within five minutes. Harvard Business Review 2011 (Oldroyd, McElheran, Elkington, US firms): trying to reach a web lead within an hour made qualifying it ~7x as likely (old data; keep the direction). Priority: hand-raisers, trial users at a usage moment, high-intent visitors, downloads/webinars, social engagers. Shape: line 1 names what they did; line 2 two times plus a booking link; optional line 3 what the call covers; no pitch. By state: form started -> offer help; form done, no meeting -> 2-3 times within 48 hours; booked -> confirm, agenda, one question (`follow-up`); missed call -> text with times; webinar attended -> what brought them; registered only -> recording and one question; download -> conversation-first question. Unclear leads go to a named owner with a fallback.

### Benchmarks (speaker's claim, not law)

Cold reply rate 1.5-3% (Margaret, Woodpecker), as low as 1% (Leese); job changers 63% more likely to respond in first 90 days (LinkedIn via Rivero); direct mail 5-9x email (Rudeegraap, who sells it); positive replies ÷ sends ~1% good, 2%+ great (one agency's playbook, rough).

### Where experts disagree (defaults)

Meeting ask on touch 1 (Murray, Gardner, Saad yes; Harini, Margaret, Heath, Venetz, Kelly never): size by seniority and signal, always one direct ask. Personalise all (Fisher) vs segment templates (Murray): tier it. One-line bumps (Murray) vs value every touch (Finch, Harini, Elliott): bumps plus one case-study email 3. Cold ~4 emails in 7-10 days; Tier A multi-channel over 3-4 weeks (Buckley: effort follows deal size). No voice notes on first contact; native video instead. Cold email works as one channel of several.

## Quality checklist

- [ ] Goal named; one ask sized to the reader; no passive wording.
- [ ] One title, one segment, a problem this role owns; first line about them, specific, no fake familiarity.
- [ ] Who / why / what on one phone screen, under ~100 words; value as peer outcomes.
- [ ] Every claim, customer and number from the user; placeholders [like this]; nothing reveals tracking or hides that it is sales.
- [ ] Compliance: plain opt-out line plus sender's real name, company and postal address; region's rules checked; no "I'll stop if I don't hear back" while steps remain. Sources in `email-deliverability` (not legal advice).
- [ ] Passes AI-tell check and lint checklist; no images, attachments or video in touch 1.
- [ ] Follow-ups on-thread, 1-2 lines, 24-48 hours apart, each adds ask, hypothesis or proof; stop after ~4 with a close-out and say what's next.
- [ ] Review mode: score, problems in rubric order, rewrite, one test.

## Reference files

- `references/templates.md` - skeletons by tier and situation, reply lines, sequences with days, cadence rules, one full worked review.
- `references/linkedin-and-dms.md` - profile, connection notes, DMs, video, voice, InMail, text/WhatsApp, account-safety limits.

## Related playbooks

`email-deliverability` (before the first campaign; replies near zero, bounces, spam) · `reply-handling` (once replies arrive) · `prospect-research` (real triggers, Tier A research) · `follow-up` (after a meeting is booked or a deal goes quiet) · `offer-and-icp` (list or offer is the problem).

## Learned from

- Connor Murray (Tech Sales With Higher Levels; Oracle SDR and SDR manager); Eric Finch (Tech Sales With Higher Levels); Kris Rudeegraap (guest, Higher Levels)
- Sell Better (Daily Sales Show): Leslie Venetz, Heath (Mixmax), Jonathan Gardner, Will Aitken, James Buckley, Jed Mahrle, Matt (Prospeo), Margaret (Woodpecker), Harini, Michael (Clay partner), Chelsea and Anthony (LinkedIn), Veronica Rivero, Charlotte Lloyd, Donald Kelly
- Erik Fisher, Scott Leese, Dan Martell, Andy Elliott (expert videos)
- Saad Khaja (saadsells) - written follow-ups and "email only books the meeting"
- Alex Hormozi - outbound channel order and SMS outreach

Sources checked 2026-12-03: Oldroyd, McElheran, Elkington, "The Short Life of Online Sales Leads", Harvard Business Review, March 2011 (https://hbr.org/2011/03/the-short-life-of-online-sales-leads; record at https://scholarsarchive.byu.edu/facpub/9711). Opt-out law is sourced in `email-deliverability`.
