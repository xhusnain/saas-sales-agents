# AI-assisted research: workflows, prompts and verification

Read this when the user wants AI to research accounts, prepare discovery, or feed research into outreach at scale. The methods come from Connor Murray and Eric Finch (Tech Sales With Higher Levels) and Matt, Jed Mahrle and James Buckley (Sell Better). Their shared rule: AI amplifies a process that already works by hand, and scales a bad one just as fast.

## 1. Principles

- **Do it by hand first.** Having done the task manually is what lets you judge the output (Finch). Automate only what already works (Mahrle, Matt).
- **One assistant per repeated task** (Finch): a dedicated project or custom assistant for account research, another for outreach drafting, another for call prep. Use each only for its task.
- **Context is the whole game** (Matt): a two-sentence prompt returns the average of everything. Load the assistant once with what you sell, the ICP, competitors, differentiators and your output format, so every request uses it.
- **Give it your format** (Murray, Finch): use your company's own account-plan template as the instruction set, so the output drops straight into it.
- **Give it examples** (Finch): paste several of your best past outputs into the instructions.
- **Make it cite and quote** (Murray, Finch): every fact with a link; for filings, the exact passage.
- **Keep talking to the output** (Finch): "25% shorter", "two sentences per point", "three-sentence update for my manager".
- **Dictate context** (Matt, Mahrle): people type about 40 words a minute and speak about 100; typed prompts starve the model.
- **Check policy** before uploading transcripts, emails or customer data (Finch).
- **Neither extreme works** (Finch, Murray): no AI at all wastes hours; handing everything to autonomous agents is not there yet.

## 2. The research → outreach chain (Murray)

**Step 1: account research assistant.**
Inputs: your company, what you sell, the target account, optional triggers to look for (M&A, new executive, store closures).
Instruction: cite every source.
Output sections: strategic overview; business model; revenue and headcount estimates; detected triggers and events; sales implications tied to your product; recommended angle or hypothesis; executive summary.
Murray's claim: it gets "80–90% of the way" and replaces an hour of manual research. Cross-check against filings and past call transcripts, and build a point of view per persona yourself.

**Step 2: outreach assistant.** Paste the research in as "company context" into a drafting assistant already trained on your own outreach method and examples. It returns subject lines and several variants naming the account's stated priorities rather than generic persona priorities, plus follow-ups. Murray picks lines from different variants and combines them. An untrained chat gives a bland, bulleted template.

## 3. Prompt templates

Adapt the bracketed parts. These are original templates built on the experts' descriptions.

**Account research (deep research mode, web search on)**
```
I sell [product], which helps [persona] at [segment] solve [problems 1–3].
Research [account] and tell me:
1. Their stated priorities for this year, quoting the source (annual report, earnings call, executive interviews).
2. Recent events that could create a need for [problem area]: hiring, funding and its stated use, leadership changes, acquisitions, closures, new regulations.
3. Their likely tech stack relevant to [area], with how you know each item.
4. The people who probably own [problem area], with titles.
5. Two hypotheses linking an event to a problem we solve, each written as:
   "Because [event], [persona] is probably dealing with [problem], which will [consequence]."
Cite every claim with a link. Mark anything inferred as "inferred".
Output in this format: [paste your brief template].
```
(Finch's shortcut: write a lazy version of this, expand it with a prompt-improver, then run it in deep research in the background.)

**Interrogation follow-ups** (Finch): never accept the first answer.
- "How do you know they use [tool]? Which team, how much?"
- "Quote the exact passage from the annual report that supports this."
- "Find people at [account] in [city] who work with [tool]."
- "What would make this hypothesis wrong?"
- "What do I not know that I should?" (Finch's lesson from a lost deal: ask what you do not know, not only what you should ask.)

**Discovery prep** (Finch, Murray)
```
Using the research and all transcripts in this project, give me:
- three-sentence summary of where things stand,
- a 30-minute discovery outline (current state, problem, impact, desired state),
- for each likely priority, a funnel of 3–4 questions, and what to switch to if that priority turns out to be dead,
- likely objections and the proof to have ready,
- what we agreed to cover on [date].
```

**Executive brief** (Finch): "One-page executive briefing for the [CTO] so they understand the significance of the problem we are solving, using the account context."

**Competitive prep** (Murray): load all battlecards and competitor decks once, then ask, "This customer uses [competitor] and will worry about price; give me five questions that surface where [competitor] falls short, and how to answer the price objection." Ask for five and keep the two or three good ones.

**Win stories** (Murray): load all case studies once, then ask, "Top three examples of [competitor] replacements in [industry]," for when a buyer asks, "Do you have customers like us?"

## 4. Account projects for strategic accounts (Finch)

Keep one persistent project per strategic account. Upload every transcript and important email as it happens, even when you need nothing from it yet. Later you can ask:
- "I haven't spoken to them in a month; one paragraph on everything so far."
- "Three-sentence summary of the last call and how to prepare for tomorrow."
- "My sales engineer ran the last calls; catch me up."
- "Use all the context to draft the proposal."
- "What is the best next step?"

No rewatching recordings after a two-week break.

## 5. Calls as research

After every call, run the transcript through an assistant (Matt, Finch):
1. Pull everything relevant to your qualification framework into CRM-ready fields, and list what was missed ("It was a first call; tell me what I didn't learn").
2. Draft the follow-up email in your own template.
3. Self-coaching: "Act as a sales trainer; where can I improve for the next call?" Matt's own review showed he had not dug into pain or set trial criteria.
4. Across many calls: which industries and roles buy, recurring questions, patterns in losses.

Instruct it to flag gaps and low-confidence items so you know what to ask next time (Finch).

## 6. Verification rules before anything is used in outreach

- Every fact used in a message has a source you have opened yourself.
- Technographic claims are treated as "possibly" unless confirmed by the company's own materials (one employee's trial can create a false positive).
- Numbers (revenue, headcount) are labelled estimates unless from a filing.
- Remove anything that would reveal tracking or private data.
- Read the draft as the recipient: does it sound like automation? Daneshgar says hyper-personalised AI emails (school, sports team, podcast, award in one opener) now read as automation to him; Finch says he spots a templated AI email within two sentences.
- No tool yet produces a send-ready cold email every time (Mahrle, Matt); expect a human edit.
- Keep a style-guard assistant with your writing rules and run drafts through it (Buckley).
