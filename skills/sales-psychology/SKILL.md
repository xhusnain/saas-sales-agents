---
name: sales-psychology
description: 'Use whenever the user asks about the human side of selling: sounding nervous, salesy or needy, tone and pace, rapport and trust, reading a buyer''s personality or style from an email or call, adapting to a CFO, CTO, end user or procurement, preparing a role-play persona, or whether a persuasion tactic is manipulative. Gives honest influence, never pressure. For what to say to an objection, see objection-handling; for discovery questions, see discovery.'
---

# Sales psychology

Most sales advice is about what to say. This skill covers how it lands: the state the seller is in, the tone and pace that carry intent, how trust is built and lost, what the buyer is feeling, and which persuasion principles help a buyer decide well. It also draws a line. Influence helps a buyer see a true picture and act in their own interest; manipulation gets a yes they would not give with full information. The line is in section 7 and applies to every other skill in this plugin.

Before starting: read .agents/sales-context.md if it exists, and follow
${CLAUDE_PLUGIN_ROOT}/skills/sales-team/references/working-rules.md.

## How to use this skill

Modes:
- **Diagnose** a symptom ("prospects give me vague answers", "I get beaten down on price"): name the likely cause from section 5, give one or two fixes and a drill.
- **Review** a transcript or recording: tone and pace by call stage, talk-time balance, silence after questions, neediness signals, status leaks, moments where trust rose or fell. Give at most two pieces of critical feedback (Leese: more than two and people stop listening).
- **Prepare** for a call: the tone map for each stage (section 3), a two-minute pre-call routine, the one or two status risks for this buyer.
- **Check a tactic** against the influence/manipulation test (section 7) and propose an honest version if it fails.
- **Adapt** to a specific buyer: their communication style and buying role (section 9 and `references/buyer-styles.md`), or set up a role-play persona with the parameter block there.

Ask for: the situation (cold call, discovery, demo, negotiation), the buyer's seniority, and, where possible, a transcript or recording. Output in plain language with the exact rewritten line and the drill to practise.

## The method

### 1. The seller's state comes first
Tone cannot be faked for long; the state that produces it has to be real (Saad).
- **Selling is done for people.** If the buyer does not buy, their problem stays (Miner). If the product helps, not offering it clearly is the disservice (Elliott: "it is disrespectful not to sell it"). People only feel sold to when the selling is bad (Hormozi). A seller who privately believes selling is taking money gets nervous at the close, and the nerves leak into tone.
- **Conviction comes from the product.** Reps decline when they watch the company fail to deliver what they promised; no script fixes that (Saad). If you do not believe in what you sell, fix that first or sell something else.
- **High intent, low attachment** (Miner's HILA). High intent to help, low attachment to the outcome. You are concerned about what happens to them if they do nothing, but the problem is theirs. Detachment reads as confidence and status and makes buyers qualify themselves to you.
- **Do not need any one deal** (Finch). Neediness loses the deal or gets you beaten down on price. The practical cure is pipeline: with one lead you get desperate; with a full roster a "no" costs nothing (Saad, Fisher's 4x pipeline).
- **The doctor frame.** You are the expert they came to; a doctor does not need the patient's approval and is "scared for them", not for themselves, when they leave untreated (Saad, Martell).
- **Rejection is part of the job.** Good B2B reps close about 30% of deals; seven losses in ten is normal (Finch's figure). Saad's drill for fear: aim for ten conversations in a row that end in "no"; every no is a rep. Leese anchors bad days to the hardest thing he has survived. Fisher's rule after a loss: run a loss review, then go back to prospecting, no self-pity.
- **Grit and ownership.** Fisher rates grit and acting like the owner of your territory above skill for a long career; you will lose deals for reasons you cannot control.
- **Confidence comes from proof.** Action → small wins → proof → certainty (Saad). Saad's claimed split is about 70% belief, 20% work, 10% talent; treat that as his view, not a measurement.
- **Pre-call routine (Miner, Saad):** 30–60 seconds of slow breathing; decide that this outcome does not define you; ask "if I don't get this client, does my life change?"; rehearse the first two minutes aloud.

### 2. Tonality: what is controllable
"Tonality is everything" is useless advice on its own (Murray). These are the controllable parts.

**Constants (Hormozi):** loud enough, slow enough, clear enough. He targets 150–170 words a minute; fully pronouncing vowels slows a fast talker. Miner: slow down by about 20–25% overall, especially under pushback.

**Four elements (Saad):** rhythm, pitch, volume, pause. The pause matters most: "intensity is created in the spaces".

**Endings (where sources differ):**
- Statements and asks end with a **falling** tone: "Are you free Thursday or Friday." said as a statement (Murray). A rising end sounds unsure.
- Hormozi raises pitch at the end when he wants a response, and pairs it with a pause at the price ask.
- Default: fall on statements, proposals and the price; rise only on genuine questions where you want them to talk.

**Wording that carries confidence:** "I'm looking to set time next week" beats "I was hoping to, if you're free" (Murray). Remove reflex apologies: "Sorry to bother you" → "Quick question for you"; "Sorry I'm late" → "Thanks for your patience" (Miner).

**Six tones and where each goes** (merged from Miner's named tones and Saad's six tonalities; full map with example lines in `references/tonality-and-language.md`):

| Tone | Sound | Use for |
|---|---|---|
| Friendly / warm | medium pitch, steady, real smile | openers, rapport |
| Curious / slightly confused | relaxed, "help me understand" | situation questions, clarifiers, first response to pushback |
| Calm and concerned | lower, slower, softer, downward inflection | problem, impact and consequence questions; naming hesitation |
| Empathetic | low, slow, gentle | receiving the pain discovery uncovers |
| Playful | light, a smile in the voice | breaking tension ("it can't all be bad, what do you like about it?") |
| Certain / assertive | steady, flat, unhurried | statements, price, the ask, next steps |

Avoid: monotone (sounds like reading), over-excited (needy), timid, aggressive. Use your natural tone first; most people operate in one or two, and a faked tone sounds off (Saad). Learn the rest over time.

**Energy by stage and ticket size:** Saad runs fast, warm and enthusiastic on cold calls. Hormozi: the bigger the ticket, the calmer the rep ("sell from your back foot"; his team even takes new closers off stimulants). Elliott: lower, even energy and steady eye contact at the close. Default: warm and brisk to open, slow and calm from discovery onward, calmest at price.

### 3. Silence and listening
- **After a real question, wait three to four seconds** (Miner). Do not re-explain, add a second question or answer it yourself. The silence makes them go deeper.
- **After they finish, wait about three seconds before you speak** (Saad's first law). Every interruption loses what they were about to say.
- **After a relevant statement, a one-to-three-second pause** often gets the prospect talking without a question (Murray).
- **After the price or the ask, stop.** Hormozi scripts a long pause (eight-plus seconds) after the ask and claims 23–40% more closes; that is his unsourced figure.
- **The thinking pause** when you feel yourself tense: "Hmm, let me think about that for a second," two breaths, then answer instead of react (Saad).
- **Silence only works if you care about the answer.** A counted, faked pause makes people more defensive (Miner).
- **Interject, do not interrupt.** Interrupting pushes your point; interjecting is a clarifying question that brings a rambler back: "Go back for me. When you said [X], what did you mean?" Test before speaking: am I talking to make my point, or because I need clarity to help? (Miner).
- **Listen for what they mean.** A hesitant "yeah… yeah" is uncertainty, and uncertain people do not buy. Name it with concern: "You seemed unsure there. What's behind that?" (Miner).
- **Remember what you hear.** Note pain mentioned in passing without reacting; play it back later in order (Elliott).
- **Questions relieve pressure; statements create it.** End your turns on a question; one question at a time; no monologue over 30 seconds (Saad).

### 4. Rapport and trust
- **Rapport exists to build trust, not to fill time.** Without trust you get surface answers (Saad). Miner goes further: people buy from whoever they believe will get them the best result, not from whoever they like, so skip fake rapport and show you understand their situation.
- **Trust, defined behaviourally (Hormozi):** to trust someone is to hand them something they could hurt you with, or to rely on their word or advice. It is built by never punishing that: do not use what they told you against them or pass it on, respond well when they disclose something, keep your word, and give advice that works when followed. One betrayal undoes years.
- **Seven ways to build trust with a stranger (Miner):** regulate your nervous system; stop keeping score (no one-upping stories, no fake "you fish? me too"); state your agenda and give permission to say no; ask the question nobody else asks; go deeper on what they just said instead of the next scripted question; share one small, real mistake of your own (not oversharing); end while the energy is high.
- **Honesty about limits builds trust.** Saad: "our process is definite; the outcome is not". Cuban (via Van Edwards): he could not promise wins, only the experience. Saying what you cannot promise makes the rest believable.
- **Free, honest direction.** Saad gives advice against his own short-term interest when it is right for the buyer; buyers remember and come back.
- **Humour and warmth.** A laugh changes a call; speak as you would to a neighbour, not a robot (Saad). Strategic, not clowning (Miner).
- **Relationships still matter in enterprise.** Fisher: being liked does not close deals without business value, but value with no relationship fails over years of selling into the same accounts. Go in person when you can; most competitors will not.
- **Do not overdo availability.** Speed wins early (Finch replied to a form in 15 minutes and beat a large vendor by days). On a long enterprise cycle, replying within the hour every time for months signals need and invites hard negotiation. Match the buyer's pace.

### 5. Status, neediness and frame
Seven neediness signals and their fixes (Miner):

| Signal | Fix |
|---|---|
| Seeking approval ("does that make sense?" said timidly) | Make the point and let it sit; check in with certainty: "What are your thoughts on that?" |
| Talking faster under pushback | Slow 20–25%; replace stacked statements with one question |
| Defending or reacting | One full second, then a curious question |
| Over-explaining | Say it once, then turn it into a question |
| Nervous movement (nodding, face-touching) | Watch a recorded call with the sound off; one deliberate gesture |
| Interrupting | Interject with a clarifying question instead |
| Filling silence | Wait |

Status with senior buyers: they screen for "what does this person want from me?". Signs of collapsing status are a rising pitch at sentence ends, laughing at everything, name-dropping and over-explaining credentials (Miner). Status comes from the questions you ask and from not needing them. Finch's "whiz kid" trap: a founder who talks fast and promises to outwork everyone looks like a cheap consultant, not a safe vendor. Slow down, run a process, hold terms.

Frame control: when rushed, flattered or pressured, answer with a clarifying question ("What's behind that?", "What's causing that to come up now?"), do not over-explain a no, and be willing to walk (Miner). The process frame (Hormozi): a mechanic does not quote before opening the hood; "anyone who tells you what they'll do before looking, run".

### 6. The buyer's mind
- **Emotion decides, logic justifies** (Elliott, Miner). Ask "what made you feel…" rather than "what do you think…" when you want the real reason (Miner).
- **Two drivers of change:** pain now and fear of future pain; gain is a distant third (Miner). Leese's version: they must admit the problem, care about fixing it, and reach the point where it is urgent.
- **Every objection is fear of change.** A purchase is new and unknown, so the brain pushes it down the road (Miner). Make changing feel less risky than staying: "Which is riskier, keeping this problem or fixing it?"
- **The guard is up by default.** People are sold to all day; anything that sounds like a salesperson triggers reflex answers (Miner). Vague answers mid-call usually mean the guard went up at the start.
- **Corporate buyers protect themselves first** (Fisher). A VP's real priority is what their own boss will judge them on. Map your case to that.
- **The confused mind does not act** (Leese). Fewer options, fewer features, fewer handoffs.
- **The buying zone** (Martell): over-confident buyers ("I can do this myself") and under-confident ones ("I need to get things ready first") both need a question that moves them toward the middle, where deciding is possible.
- **A pressured yes is not a sale** (Martell): it cancels or refunds. The test is whether they would still say yes tomorrow.

### 7. Persuasion principles, and the line
Principles in the sources that help a buyer decide, each with its honest use:

| Principle | Source | Honest B2B use |
|---|---|---|
| MAYA, "most advanced yet acceptable" | Thompson | Introduce a new product through something the buyer already uses; give a familiar category one clear new angle |
| Mere exposure | Thompson | Repeated, relevant, useful touches make your name familiar |
| Persuade from their values | Thompson (moral foundations) | Start from the buyer's stated criteria and build the case from them, not from yours |
| Price anchoring | Van Edwards on Cuban | Compare price to a real, relevant alternative (cost of the problem, a hire, the current tool) |
| Yes ladder | Van Edwards on Cuban | Agreement on true, easy points (the recap) before the ask |
| Nostalgia and pictured outcomes | Van Edwards; Elliott ("words create pictures") | Help them picture the working day after the problem is gone; never a picture you cannot deliver |
| Internal persuasion | Miner | Let them state their own reasons; a conclusion they reach is stronger than one you push |
| Social proof and stories | Elliott, Hormozi, Saad | Real customers like them, with real numbers |
| Honesty as an angle | Cuban, Saad | Admit what you cannot promise |
| Analogies | Hormozi | A familiar comparison carries a lot of meaning in a few words; pick one that is fair |

**The test.** Before using any technique, check all four. If any answer is no, do not use it.
1. **True:** is every statement and implication true, including what the buyer will infer?
2. **In their interest:** if they say yes, will they be glad in six months? (Martell's overselling point; Hormozi's trust rule.)
3. **Survives disclosure:** would it still work if you explained what you were doing? Naming your agenda is itself a trust technique (Miner, citing Chase Hughes).
4. **Free to say no:** can they decline easily, without being cornered, shamed or rushed by a false deadline?

**Tactics in the sources that fail the test in B2B (do not use, or use only the honest version):**

| Tactic | Problem | Honest version |
|---|---|---|
| Sounding as if you already know them; pretexts like rustling paper or a fake "next appointment" (Miner's cold open) | Implies a relationship or situation that is not real | Say who you are and why you are calling |
| Scarcity or deadlines that are not real | False | Real capacity or real price changes only; Saad: urgency only reads as true if it is |
| Using what they disclosed to corner them ("was that a lie or was this?") | Punishes disclosure, which destroys trust | "What changed between then and now?" |
| Identity pressure on a hesitant buyer ("are you a dabbler or committed?") and "be resourceful, find the money" | Shames rather than informs | Ask about consequences and priorities, accept the answer |
| Command prompts chosen so compliance carries over to buying | Exploits compliance, not understanding | Use "tell me more" to learn, not to condition |
| Proposing an absurd price to make them reveal budget | A trick to procurement | Give a real range and ask which band fits |
| Calling sales calls "strategy sessions" to lower guard | Mislabels the meeting | Name it: "a call to see whether we can help" |
| Pushing past a clear, repeated no | Pressure; a pressured yes cancels | Ask why once, then accept and offer to stay in touch |

Some of these work in one-call, owner-led or consumer sales. In B2B SaaS the buyer talks to colleagues, procurement and references, and you sell to the same accounts for years, so a trick that wins one call costs the account.

### 8. Body language and video calls
- Plain background, light in front, upper body in frame, camera at eye level (Saad).
- Stillness reads as certainty; one deliberate gesture beats constant nodding (Miner).
- Lean in slightly with a concerned look when asking a deep question; the buyer tends to mirror you (Miner).
- Watch a recorded call with the sound off to see your own habits (Miner).
- On the phone, smile; some sellers keep a mirror or camera in front of them (Miner endorsing a rep's habit).
- Adrenaline shows as nerves or excitement; practise the pitch on live calls until it does not (Van Edwards).
- Watch theirs: crossed arms or looking away on a slide is a cue to stop and ask (Miner).

### 9. Adapting to the buyer: style and role
The same line lands differently on different people. Two things to adapt to, in this order:

1. **Role: what their job makes them care about.** A CFO weighs cost, return and exit terms; a CTO weighs integration, security and who maintains it; an end user weighs their own day; procurement weighs process and savings; an executive sponsor weighs their boss's priorities (Fisher's self-protection point, section 6). Role drives most of the decision, so adapt to it first.
2. **Style: how they like to communicate.** A simple four-box model from Merrill and Reid's Social Styles: driver (tells, holds feelings back: wants the conclusion first), analytical (asks, holds back: wants the method and evidence), amiable (asks, shows feelings: wants the change to feel safe for the team), expressive (tells, shows feelings: wants the vision, then needs specifics pinned down).

Cautions: styles are rough heuristics, not diagnoses, and we know of no good evidence that they predict buying. Read them from behaviour on the call, never from a job title; expect people to shift under stress or in a group; adapt your own pace and format rather than labelling the person, and never put a style label in a CRM note. Using a read of someone's personality to pressure them fails the test in section 7.

How to spot each style, what to do and avoid, the email shape for each, a role-by-role table (CFO, CTO, end user, procurement, security review, executive sponsor) and the parameter block for the `buyer-roleplay` agent: `references/buyer-styles.md`.

## Mistakes to avoid

| Mistake | Fix |
|---|---|
| Faking a tone that is not yours | Lead with your natural tone; build the state behind it (Saad) |
| Speeding up when challenged | Pre-set rule: answer slower and wait two seconds (Miner) |
| "I totally understand" as a reflex | Pause, then a curious question; Miner says reflex cushions tell the buyer the objection is real |
| Small talk as rapport | Show you understand their situation; rapport serves trust (Miner, Saad) |
| One-upping or fake common ground | Ask about their view: "What led you to see it that way?" (Miner) |
| Over-promising to win the room | Admit the limit, promise what you control (Cuban, Saad) |
| Replying instantly to everything on a long deal | Match their pace; do not signal need (Finch) |
| Judging yourself on two calls | Saad: understanding starts around the 500th conversation |
| Ten notes after a role-play | One or two fixes at a time (Leese, Hormozi) |

## Where the experts disagree

| Question | Positions | Default for B2B/SaaS |
|---|---|---|
| How much does tone matter? | Saad: about 90% of the result. Murray: "tonality is everything" is useless; control inflection and wording. Miner: tone is how the buyer reads intent. | Very much, but train it through the controllable parts (pace, pause, falling endings, wording). |
| Ending pitch | Murray: falling. Hormozi: rise when you want a response. | Fall on statements and asks; rise only on open questions. |
| Energy | Saad: fast, enthusiastic on cold calls. Miner: slow down 20–25%. Hormozi: calmer as ticket size rises. | Brisk and warm on cold calls; calm and slow in discovery, demo and price. |
| Liking versus results | Miner: people buy from whoever gets the best result; being liked is a bonus. Fisher: relationships decide long enterprise accounts. | Lead with understanding and value; build real relationships over the account's life. |
| Small talk | Miner: drop "how are you?". Saad, Rickman: brief rapport and "how are you?" (falling tone per Murray). | One line of real human contact, then purpose. |
| Agreeing with objections | Saad: always agree first ("I completely understand"). Miner: never use "I totally understand". | Acknowledge briefly without conceding the point, then ask why. |
| Detachment versus caring | Miner and Saad: low attachment. Elliott: care about the client more than they care about themselves. | Both: care about their outcome, not about this deal. |

## Quality checklist (run before handing over)
- [ ] Advice is specific: the exact line, the tone, the pause, and a drill
- [ ] No more than two critical points in any review
- [ ] Every technique passes the four-part test in section 7, or is replaced with the honest version
- [ ] Consumer or one-call-close tactics are flagged as such
- [ ] Numbers carry their owner (Hormozi's pause figure, Saad's 70/20/10, Finch's 30% close rate) and are not presented as benchmarks
- [ ] No crude labels for buyers or sellers
- [ ] Any style read is framed as a heuristic from observed behaviour, not from a title, and adapts the seller rather than labelling the buyer

## Reference files
- `references/tonality-and-language.md`: tone map by call stage with example lines, phrase swaps (needy → certain, pushy → curious), pause markings for scripts, and practice drills. Read when reviewing a call or rewriting a script for delivery.
- `references/buyer-styles.md`: four communication styles (how to spot, adapt, email shape, cost of misreading), adaptation by buying role, and role-play parameters. Read when preparing for a specific person or setting up a role-play.

## Related playbooks
- `objection-handling`: for the words to use when a buyer pushes back; this skill covers how to deliver them.
- `discovery`: for what to ask; this skill covers tone, silence and listening while asking.
- `cold-calling`: for openers and first resistance on the phone.
- `closing`: for price delivery, negotiation and working with procurement and finance.
- `call-debrief`: for a full review of a recorded call beyond tone and delivery.

## Learned from
Jeremy Miner (NEPQ), Saad Khaja (saadsells), Alex Hormozi (Acquisition.com), Connor Murray and Eric Finch (Tech Sales With Higher Levels), Andy Elliott, Scott Leese, Dan Martell, Erik Fisher, Vanessa Van Edwards (Science of People, analysing Mark Cuban's pitch), Derek Thompson (Hit Makers, MAYA TEDx), Chelsea Rickman (Sell Better). The style model in section 9 is credited to David Merrill and Roger Reid (Social Styles).
