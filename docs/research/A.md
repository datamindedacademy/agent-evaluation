# Research A: Intro and Can we measure it? (outline slides 1 to 13)

Verifier run. Every quote below was matched character by character against the page text I fetched myself (curl, tags stripped), or for the PDF with `pdftotext`. Apostrophes on the Anthropic pages are typographic (’) in the source.

## 1. Confirmed

### A2, slide 11: the 80 different outputs at temperature 0

Claim for the notes: "Thinking Machines Lab sampled 1,000 completions at temperature 0 from Qwen3-235B, same prompt, and got 80 different outputs; the most common one came up only 78 times." The completions were identical for the first 102 tokens and first diverged at the 103rd (the "103" match is in the page; read the exact sentence on the page before quoting it).

- Quote: "We use Qwen/Qwen3-235B-A22B-Instruct-2507 and sample 1000 completions at temperature 0 with the prompt “Tell me about Richard Feynman” (non-thinking mode), generating 1000 tokens each. Surprisingly, we generate 80 unique completions, with the most common of these occuring 78 times." (the typo "occuring" is the post's.)
- Cause, notes wording: "the kernels are not batch-invariant, and the load on the server changes the batch size, so the same prompt can get different numbers." Quote: "If you compose some property under which the kernel is not invariant (i.e. batch-size) with nondeterminism of that property (i.e. the load the server is under), you get a nondeterministic system. In other words, the primary reason nearly all LLM inference endpoints are nondeterministic is that the load (and thus batch-size) nondeterministically varies!"
- Scope: "primary reason" and "nearly all", not "the only cause"; a non-thinking Qwen3 model, so say "Qwen3-235B", not "all models". The post does not use the phrase "the cause is on the server".
- URL: https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/ . Publisher: Thinking Machines Lab (Connectionism), Horace He and others. Date: Sep 10, 2025 (shown on the page).
- Clear the `[verify]` on the 80-outputs claim in block 11; keep the `[verify]` on the Monday-to-Friday week (see For the speaker).

### A5, slide 4: six methods and Swiss cheese

Claim for the notes: "Anthropic lists six methods for understanding an agent: automated evals, production monitoring, A/B testing, user feedback, manual transcript review and systematic human studies." They are the rows of a table in the section "How evals fit with other methods for a holistic understanding of agents". The deck's three slices are the deck's own grouping, not Anthropic's.

- Quote (Swiss cheese): "Like the Swiss Cheese Model from safety engineering, no single evaluation layer catches every issue. With multiple methods combined, failures that slip through one layer are caught by another."
- Quote (list): "A complete picture includes production monitoring, user feedback, A/B testing, manual transcript review, and systematic human evaluation." (The intro sentence says "human evaluation", the table row says "Systematic human studies"; use the table names.)
- Quote (first line of defence): "Automated evals are especially useful pre-launch and in CI/CD, running on each agent change and model upgrade as the first line of defense against quality problems."
- Quote (users as the costly slice): "Relying primarily on users to catch issues can have negative user impact". Quote (monitoring): "Reactive; problems reach users before you know about them". Anthropic never says "most expensive"; that is the deck's inference, supported by these two cons. Say "the slice where someone already got a wrong answer".
- Quote (manual review): "Catches subtle quality issues automated checks miss". Closing quote: "The most effective teams combine these methods: automated evals for fast iteration, production monitoring for ground truth, and periodic human review for calibration."
- URL: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents . Publisher: Anthropic Engineering, "Demystifying evals for AI agents". Date: Jan 9, 2026 (confirmed on the page: "Published Jan 9, 2026" and the published_time meta tag).
- Clear the `[verify]` on the six methods in block 4; add the URL to block 4's Linked content.

### A6, slide 4 (and 3): an incident found by users (Cursor support bot, partly confirmed)

Claim for the notes: "In April 2025 an AI support bot at a code-editor company told a user that being logged out when switching devices was 'expected behavior' under a new login policy. The policy did not exist. A user posted about it on Hacker News and Reddit first; the cofounder then acknowledged the incorrect response." Say "users found it first". Do not claim an eval gap: no source says the company's tests missed it.

- Fortune quote: "Confused, they contacted customer support, only to be told in an emailed response from “Sam” that the logouts were “expected behavior” under a new login policy. But there was no new policy—and no human behind the support email." Order of events, same article: "It all started earlier this week, when a Cursor user posted on Hacker News and Reddit that customers had started getting mysteriously logged out when switching between devices." Cofounder: Michael Truell "posted on Reddit acknowledging the “incorrect response from a front-line AI support bot”"; he wrote "Apologies about the confusion here". All verbatim in the page.
- URL: https://fortune.com/article/customer-support-ai-cursor-went-rogue/ . Publisher: Fortune, Sharon Goldman. Date: April 19, 2025.
- Independent record: https://incidentdatabase.ai/cite/1039/ , AI Incident Database incident 1039, incident date 2025-04-19. Quote: "The hallucinated policy was not based on any real company change. The incident reportedly led to subscription cancellations." ("reportedly": the cancellation count is unconfirmed; Fortune says "users cancelling their subscriptions" and "a wave of cancellations" without a number.)
- Vendor names: the page names the company; on a slide use the evidence-card component and a generic label ("a support chatbot invented a policy"). The "We have no such policy" wording from the first research pass is NOT on the Fortune page; do not use it.

### A7, slide 7: end state versus route

Claim for the notes (replace "nobody checks the route"): "The route can change every time, so the main grade is where the agent ended up, the state of the world. You can still look at the route (tool calls, transcript) as a diagnostic, not as the pass mark."

- tau-bench (arXiv 2406.12045, Yao, Shinn, Razavi, Narasimhan, 2024-06-17), Introduction: "Our evaluation scheme compares the database state at the end of each episode with the ground truth expected state. This allows for objective measurement of the agent's decision making, while also providing room for stochastic variation in the conversation itself". Verified in the PDF text (the first clause and "providing room for stochastic variation in the conversation itself" both match; I did not re-check the middle sentence break).
- tau-bench abstract: "compares the database state at the end of a conversation with the annotated goal state." Reliability over repeated trials is the pass^k metric; "pass^8 < 25%" appears in the PDF (retail). Keep that number for a later slide.
- Anthropic: "The outcome is the final state in the environment at the end of the trial." Flight example, verbatim: "might say “Your flight has been booked” at the end of the transcript, but the outcome is whether a reservation exists in the environment’s SQL database."
- Anthropic on the route: "So as not to unnecessarily punish creativity, it’s often better to grade what the agent produced, not the path it took." And: "There is a common instinct to check that agents followed very specific steps like a sequence of tool calls in the right order. We’ve found this approach too rigid and results in overly brittle tests".
- Counter-evidence that the old wording is too broad: the same page lists "Tool calls verification (tools used, parameters)" and "Transcript analysis (turns taken, token usage)" among its code-based graders, and says "it’s often useful to also grade the transcript".
- "Same input, not always the same output" for agents is accurate. Anthropic: "Because model outputs vary between runs, we run multiple trials to produce more consistent results." and "a task that passed on one eval run might fail on the next". 
- URLs: https://arxiv.org/abs/2406.12045 ; https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (Jan 9, 2026).
- The taxi analogy is the deck's own, not a source claim. Add a `[verify]` only if the speaker keeps "nobody checks the route".

### A8, slides 8 and 10: the published vocabulary

Source split: the evals article does not define "agent". It refers back to the other post: "As we described in Building effective agents, agents operate over many turns: calling tools, modifying state, and adapting based on intermediate results". Use "Building effective agents" for the agent and the loop, and the evals article ("The structure of an evaluation" area) for the rest.

- Agent (slide 8): "Agents, on the other hand, are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks." Contrast: "Workflows are systems where LLMs and tools are orchestrated through predefined code paths." Loop: "They are typically just LLMs using tools based on environmental feedback in a loop." URL: https://www.anthropic.com/engineering/building-effective-agents , Anthropic Engineering, Dec 19, 2024 (confirmed on the page).
- Evals article, all verbatim, Jan 9, 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents :
  - Task: "A task (a.k.a problem or test case) is a single test with defined inputs and success criteria."
  - Trial: "Each attempt at a task is a trial."
  - Grader: "A grader is logic that scores some aspect of the agent’s performance." (A task can have several graders.)
  - Transcript: "A transcript (also called a trace or trajectory) is the complete record of a trial, including outputs, tool calls, reasoning, intermediate results" (continues on the page).
  - Outcome: "The outcome is the final state in the environment at the end of the trial." Separate from what the transcript says the agent did.
  - Evaluation harness: "An evaluation harness is the infrastructure that runs evals end-to-end." Agent harness: "An agent harness (or scaffold) is the system that enables a model to act as an agent: it processes inputs, orchestrates tool calls, and returns results." (the earlier research text began mid-sentence; this is the full opening.)
  - Evaluation suite: "An evaluation suite is a collection of tasks designed to measure specific capabilities or behaviors."
- "Agent loop" appears in the evals article only inside a coding-agent example ("executes an "agent loop" (tool calls and reasoning)"), not as a definition.
- If the outline's "five words" are not these published terms, they are the speaker's own words; either swap in the published names or keep them and say so. Replace the S16/S57 client-deck references with these URLs.

## 2. Refuted or unconfirmed

- A6, Air Canada (Moffatt v. Air Canada, 2024 BCCRT 149): unconfirmed. The secondary source (WeL Partners, March 18, 2024) says the tribunal held the chatbot "still part of Air Canada’s website" and ordered "a total of $812.02" (both verbatim), but I did not open the decision itself (CanLII blocked in the first pass), and the first pass's "customer found the error only after travelling" is not in what I checked. Use only with a primary source; it is a customer-claim case, not an eval gap. Do not use the damages figure without the decision.
- A6, "an eval gap caught by production users": no source found. Only "users found it first" (Cursor) is supported.
- A6, first-pass quote "We have no such policy": not on the Fortune page; refuted for citation. The first pass's date for Fortune and the AI Incident Database entry (2025-04-19) are confirmed.
- A5, first pass said the date came only from a summarising fetch; now confirmed from the page (Jan 9, 2026).
- A7, the old outline phrase "agent evals check the end state" and "nobody checks the route": too broad (see counter-evidence above). Not a refuted finding, a wording change.
- A8, first-pass quotes came from a summariser; all now matched to the page. Differences: the grader, task and trial quotes have a space before the period or italic markup on the page, so punctuation may differ by a space only.

## 3. For the speaker

- A1 (slide 3, the complaint): what exactly did the knowledge agent answer about the 2023 paper, how did the complaint reach the team (who, which channel, what date), and what was the user's wording? Put it in the notes as `[speaker: question, answer, user feedback, date]` with a `[verify]` TODO. "Nobody could have caught it" has no source; soften it or mark it as the speaker's view.
- A3 (slide 11): did the knowledge agent really answer "A, A, B" on three runs of one question, and was there a real week (new documents, API v2 on Wednesday, tool renamed)? Give the real numbers or mark it illustrative. This decides the IN PRACTICE pill on click 3. Add `[speaker: ...]` placeholders in the notes.
- A4 (slides 2 and 9): are "about 6,000 users" and "about 100,000 documents" still current, and worded as in Agents in production? Are sharing documents and Python reports real next stages? Is "This is not a demo anymore" and "Today it reads, read-only SQL" accurate today? Add `[speaker: ...]` placeholders.

## 4. Screenshot candidates

- Slide 4 (Swiss cheese, the user slice): https://fortune.com/article/customer-support-ai-cursor-went-rogue/ . The audience must read the headline ("Cursor’s AI glitch triggers viral fallout—and raises questions about chatbot reliability") and the lines "told ... that the logouts were “expected behavior” under a new login policy. But there was no new policy". It lands because it is a wrong answer a user found, and it is easy to retell in one sentence. Not captured; not viewed in a browser. Page loaded fine with curl (HTTP 200). Generic label under the card: "A support chatbot invented a policy" and the date April 19, 2025.
- Slide 4 alternative: https://incidentdatabase.ai/cite/1039/ . Read the description line and "The hallucinated policy was not based on any real company change." A neutral, easy-to-crop record. Title on the page names the company; the card shows it as published, the label stays generic.

## 5. Not researched in this run (over the cap)

- A9 (slides 11, 12): a public case of model alias or environment drift ("same name, different model"; the "84% to 51%" figure has no checked URL).
- A10 (slide 5): quote Anthropic's "Why build evals?" section for "change an agent without fear" and the bad-answer, find-cause, fix, check loop.
- A11 (slide 12): public support for isolated trials and clean, snapshot environments per run (Anthropic page quote; a sandboxed test copy in tau-bench or similar).
