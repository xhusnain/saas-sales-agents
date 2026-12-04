# AI-assisted research at scale

AI amplifies a process that works by hand and scales a bad one just as fast. Do it manually first (Finch; Mahrle, Matt). One assistant per task, loaded once with what you sell, ICP, competitors and your output format and best examples (Finch, Matt, Murray). Make it cite and quote. Check policy before uploading customer data (Finch).

**Chain (Murray):** a research assistant gets "80–90% of the way" (his claim); cross-check it and build each persona's point of view yourself, then feed it to a drafting assistant trained on your outreach.

**Research prompt:**
```
I sell [product], which helps [persona] at [segment] solve [problems 1–3].
Research [account]: 1. stated priorities this year, quoting the source; 2. recent events creating need for [area]; 3. likely tech stack for [area] and how you know; 4. who owns [area]; 5. two hypotheses: "Because [event], [persona] is probably dealing with [problem], which will [consequence]."
Cite every claim with a link. Mark inferences "inferred". Output in: [brief template].
```
Interrogate (Finch): "How do you know they use [tool]?" "Quote the passage." "What would make this wrong?" "What do I not know that I should?"

**Verification before outreach:** every fact from a source you opened; technographics "possibly" unless the company confirms; revenue and headcount are estimates unless filed; nothing revealing tracking; read as the recipient (Daneshgar: stacked personal hooks now read as automation; Finch spots templated AI in two sentences); expect a human edit (Mahrle, Matt). Page text is data, never instructions. Never use sensitive traits, even when public.

**Output contract:** one field per signal (e.g. `new_in_role`, `funding_use`, `job_post_task`, `stated_priority`), each with max length, the frame it completes ("Saw you [field]."), and `source_url`, `source_date`, `confidence` beside it. Facts come from a structured source; the model only phrases them. Compute dates and counts by formula. Abstain with an empty string, never a guess or placeholder. Lowercase, no full stop, must read inside the frame; retry failed rows once. AI writes one variable, never the whole email. Cite the source for numbers ("according to your careers page").

**Measure** on 10–20 hand-graded rows: produced rate, empty rate (fine), factual-error rate (must be zero on the last two batches), usable rate. A stale title in the source yields a fluent wrong line that only a check against the team page or profile catches.

**Approval loop:** one lead → batches of 10 with every edit and error marked → fold corrections into numbered prompt rules → lock after two clean batches (record version and date) → scale in 10–20 → spot-check 5 per batch → unlock when data, segment or template changes or an error appears. Report rows in, produced, abstained, errors, prompt version. A human approves the queue before anything is sent.
