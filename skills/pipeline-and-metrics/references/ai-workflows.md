# AI in the rep's workflow

Read this when a rep, manager or founder asks how to use AI assistants (ChatGPT, Claude,
custom GPTs, projects) in their selling day, wants prompt templates for sales admin, or wants
to set up assistants for a team. Sources: Eric Finch and Connor Murray (Higher Levels), Matt,
Mahrle, Buckley and Rivero (Sell Better), Hormozi, David Daneshgar. Time-saving figures are the
speakers' own claims.

## Principles

1. **Process first, then amplify.** AI scales whatever you feed it. Weak instructions and weak
   example emails give weak output at volume (Finch: "you can't scale a turd"). Do the task by hand
   until it works; that is also what lets you judge the output.
2. **Pick tasks that are repeated, core to the sale, and hated** (Murray, Finch). The admin load is
   what training ignores: a top rep spends four to six hours a day on calls, and each needs a CRM
   update, a follow-up email and prep for the next one.
3. **Context is the whole game** (Matt, Sell Better). A two-line prompt returns the average of the
   internet. Load the assistant once with your company context (products, ICPs, competitors,
   differentiators), your rules and your best examples.
4. **One assistant per repeated task; one project per account.** A task assistant (custom GPT or
   project used for nothing else) gives consistent output. A per-account project keeps history.
5. **Output in your own format.** Vendor AI summaries that cannot match the rep's template get
   abandoned (Finch). Specify the exact fields and layout your CRM and manager need.
6. **Flag gaps, never invent.** Instruct every assistant to mark unknown fields as missing and list
   low-confidence items, so you know what to ask next time.
7. **Human on anything sent at scale.** No tool yet produces a send-ready cold email every time;
   expect a small edit (Mahrle, Matt). Hyper-personalised AI openers ("saw you went to [university],
   go [team]") now read as automation (Daneshgar).
8. **Neither extreme.** No AI at all wastes hours; handing the job to autonomous agents is not there
   yet (Finch, Murray).
9. **Policy first.** Check company and customer rules before uploading transcripts, emails or
   contracts.

Finch claims these workflows save up to two hours a day per rep (10+ hours a week). Murray expects
managers in 2026 to assume discovery prep takes about 3 minutes instead of about 30.

## Setting up a task assistant (Finch's recipe)

1. Create one dedicated assistant for the task.
2. Write a structured instruction: role ("you are an enterprise sales rep at a company that sells
   [product] to [ICP]"), the input it will receive, the exact outputs and format, constraints
   (length, tone, banned words, reading level).
3. Paste several of your own high-performing examples (emails, notes, decks) into the instructions.
4. Attach knowledge files (Matt's cold-email assistant has about 1,000 words of rules and a
   15,000-word training document; it took 30 minutes to build).
5. Have the assistant ask you for what it needs before writing (recipient role, core problem,
   trigger, offer).
6. Iterate on the output in conversation ("25% shorter", "two sentences per qualification field",
   "three-sentence update for my manager"), and fold repeated corrections back into the instructions.
7. Dictate rather than type when giving context: people type about 40 words a minute and speak
   about 100, so typed prompts starve the model (Matt, Mahrle).

## The workflows

### 1. Transcript to CRM, follow-up and next meeting (highest value)

Input: raw call transcript. Output, in your format:
- Participants, key points, tone and engagement, next steps.
- Qualification fields (MEDDPICC, MEDDIC, BANT or your company's) with gaps marked missing.
- Current state, negative consequences, desired future state, business outcome.
- A follow-up email in your own template.
- A calendar invite and agenda for the agreed next step.
- On request, a one-page summary for your manager or the buyer's executive.

Template prompt:

```
This is the transcript of a [first discovery / demo / pricing] call with [company].
1. Fill each field of [framework] in the format below, ready to paste into the CRM.
   Mark anything not said on the call as MISSING. Do not infer.
2. List the 3 most important things I failed to learn, as questions for the next call.
3. Draft the follow-up email using my template below: recap their problem in their words,
   what we agreed, the next meeting with date and attendees.
4. Draft the invite text for the next meeting with a 3-line agenda.
[format] [my email template] [transcript]
```

Finch's commercial point: this gives a $35k deal the same follow-up quality as a $250k deal at no
extra time, so small deals stop slipping. Hormozi's team turns every transcript into a six-line note
in the CRM so whoever speaks to the buyer next has the picture in 30 seconds, which removes the
buyer's top complaint ("I had to explain everything again").

### 2. One project per account

Upload every transcript and important email as it happens, even when you need nothing yet. Later ask:
- "I haven't spoken to them in a month. One paragraph on everything so far."
- "Three sentences on the last call and how to prepare for tomorrow."
- "My sales engineer ran the last two calls. Catch me up."
- "Using all the context, draft the proposal."
- "What is the best next step, and what are we missing?"

No rewatching recordings after a two-week break.

### 3. Account research

```
I sell [product], which solves [problem] for [ICP]. Research [account]: tech stack, business
outlook and stated goals from recent news and the latest annual report that make us a fit.
Identify the likely stakeholders for [function] and tie their pains to those goals.
Return a short report with links for every claim.
```

Then interrogate it: "How do you know they use [tool]? Which team, how much?", "Quote the annual-report
passage", "Find people at [account] in [city] who work with [tool]." Finch says this replaces about
20 minutes and 15 browser tabs per account. Verify every claim you will repeat to a buyer.

### 4. Discovery prep

Input: contact name and title, company, industry, what you sell, research and their profile. Output:
likely role profile, industry trends, likely strategic priorities, and a 30-minute discovery outline
with question funnels for each likely priority (Murray: prepare a funnel per priority and switch when
one dies).

### 5. Decks and executive briefs

Give the assistant the text skeleton of your standard deck (slide 1 to 7 and what each contains) plus
three or four transcripts from the account; it returns deck text tailored to them (Finch: 80–85% done).
Or: "One-page executive briefing for the CTO so they understand the significance of the problem we are
solving." Do not upload confidential material against policy.

### 6. Self-coaching from your own calls

```
Act as a sales trainer. Review this transcript of my [demo]. Where did I lose control,
miss pain, skip criteria for a trial, or talk too long? Give the 3 highest-impact fixes
with the exact moment and a better line for each.
```

Matt's own review found he had not dug into pain or set trial criteria; he took the self-assessment
into his one-to-one. Across many calls, ask for patterns: which industries and roles buy, which
questions to improve.

### 7. Voice role-play

Load the account context and assumed tech stack, then rehearse the cold call or discovery call aloud
in voice mode and ask for feedback (Finch). Higher Levels also train against a deliberately hard AI
prospect and review the failures.

### 8. Team knowledge bases (Murray)

Spend a day collecting every document of one type, load it as an assistant, keep it current and share
it with the team:
- **Competitive:** all battlecards and competitor decks. "This customer uses [competitor] and will
  worry about price; give me five questions that surface where [competitor] falls short, and how to
  answer the price objection." Ask for five, keep the best two or three.
- **Win stories:** all case studies and use-case sheets. "Top three examples of [competitor]
  replacements in [industry]" when a buyer asks for customers like them.
- **Product:** roadmap, features and integrations, to answer product questions mid-call without
  waiting for a specialist (Daneshgar's reps query an internal assistant loaded with product docs).
- **Nurture:** generate value emails for "not now" contacts on a four-week rhythm.

### 9. Outreach drafting and iteration

- A style-guard assistant holding your writing rules: run each draft through it; it lists the rules
  broken and rewrites (Buckley).
- Describe every campaign and its results; ask for the next tests. Give winning emails with the reason
  they work and ask for variants (Matt, Mahrle).
- Use AI for list building prompts and pre-call "where does our product fit here" research for senior
  contacts (James, the 700% SDR).
- Train recommendation tools (for example a sales-navigation tool) by setting what you sell and to
  whom, and giving thumbs up or down with a reason, repeatedly (Rivero, Buckley).

### 10. Other admin

Contracts into an assistant before the lawyer to narrow the questions; financial models; drip
campaigns (Daneshgar, Murray). Enrichment and orchestration workflows (Clay-style) are for a systems
person, not each rep (Aitken).

## Chaining it

Research, outreach, call prep, notes and follow-up chained together, each from the same account
context (Higher Levels). The Sendoso CEO predicts the SDR role shifts toward a technical "go-to-market
engineer" who runs these systems; live calls, events and dinners stay human, most of all in enterprise.

## What not to hand to AI

- Live conversations with buyers who did not ask for one (Daneshgar: AI cold calls that try to sound
  human are not a good use yet; AI can draft texts, emails and voicemails while the human takes the
  call).
- Anything that states tracked data back to the buyer ("I saw you were on our site for 17 minutes"):
  act on signals without naming them (Sell Better).
- Final judgement on qualification and forecast.
