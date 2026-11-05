# Agent evaluation

**Module:** Agent evaluation, 2h theory (the hands-on lab, where participants build a benchmark and debug an agent through its traces, is a separate deck). Level: intermediate. Participants have done Agentic AI Foundations, where they took a harness apart and used a proxy to see what it sends to the model. This module comes before Agents in production, which reuses the same three agents.

**Timing:** Intro 6 · Why agents are hard to evaluate 19 · Meet the agents 2 · Designing the test set 28 · Break 10 · The typical mistakes, in traces 20 · Judging: code, LLM or human 22 · What's underneath, and the tools 10 · Wrap-up 3 = 120 min.

**The story.** Atlas, a real talk-to-your-data agent the speaker built, is live for about 6,000 researchers. A researcher says an answer "misses the 2023 paper". Now the team has to answer three questions: is it really broken, why, and once we change it, is the new version better or worse? Before any answer, the deck shows why this is hard for any agent: an agent is a loop of a model and tools inside an environment, every part of that picture moves, and to measure it at all you hold still what you can, repeat what you can't and record everything. Then it builds what you need to answer them, and the Atlas improvement loop (Atlas S74) closes it: pick an unhappy answer, find the reason in the trace, build the fix, check for regressions. Atlas is the main character. Atlas only reads, so two borrowed agents show what Atlas can't, introduced together on "Three agents, three places to look" and each given one block when it's needed, with a grey "EXAMPLE · REFUND AGENT" or "EXAMPLE · ANALYST AGENT" pill in the place of the Atlas pill:
- **Atlas** (reads; a research agent): a talk-to-your-data agent for a research organisation. About 6,000 users and 100,000 documents, and counting. Its evaluation story is real (Atlas S50–S74).
- **Refund agent** (acts; a conversational agent): works for a customer support team. It reads customer messages, looks up orders and pays refunds through a payments API. Its outcome is the state of the database, not what it says it did. Its block is in Judging.
- **Analyst agent** (runs code; a coding agent): writes and runs Python on company data. It's graded by running its code in a clean environment. Its block is in What's underneath, and the tools.

One real case from outside Atlas, not a fourth agent: the **Dataminded coding benchmark**, from Niels Claeys' article on whether small self-hosted models can match Sonnet 5 for coding. It is told in one piece: six slides with a grey "DATAMINDED · CODING BENCHMARK" pill at the end of Designing the test set, just before the break, as the section's worked example. In order: the question and the setup as a diagram, why a public leaderboard isn't enough, a Harbor explainer, how the benchmark was built, what it said, and why a score belongs to the model and its harness.

**Who explains what.** Each term is explained once, in the section that owns it, and used freely after:
- Why agents are hard to evaluate: the system picture (input, agent, environment, outcome); task, trial, grader, transcript, outcome; what moves (the agent's randomness, the environment); compounding errors; hold still, repeat, record (previewed here; repeat is done in Judging, hold still and record in What's underneath).
- Intro: Atlas, what it is and the complaint.
- Meet the agents: Atlas, the refund agent and the analyst agent as three fillings of the same picture.
- Designing the test set: the task map (a test set is a handful of dots; you don't know where your users are), public benchmarks vs your own, reading traces to find failure types, the answer key (reference solution), should and shouldn't cases, capability vs regression suites, saturation, and (in the coding benchmark) the harness as part of the score.
- The typical mistakes, in traces: trace and span, the three mistakes (poor context, lost in long tasks, wrong tool), detectors.
- Judging: code, LLM and human graders, grading the outcome vs the path, trusting a judge, pass@k vs pass^k, comparing two versions.
- What's underneath, and the tools: pinning the agent, snapshotting the data, a clean environment per trial, the run manifest, Phoenix, DeepEval, Harbor.

**Voice.** Explain it the way Feynman would: plain words, an everyday comparison for every new idea, one idea per slide, a concrete Atlas example wherever there is one. Titles follow the style of the Atlas talk: short, spoken, sometimes with a wink ("You can't be perfect, but you can get Swiss cheese"). A joke now and then, never two slides in a row. Less text on the slide; the speaker carries the explanation.

**Build rule.** Things appear when the speaker talks about them, and not before. The first click state shows the title and only what the first sentence of the notes talks about. Never show the full picture and then highlight parts of it. The one exception is a diagram the audience has already seen built: it may return in grey as context, and only the new elements appear on top of it. What is done may be dimmed once something new appears.

**Sources.** "Atlas SNN" refers to slide NN of the AI Roadshow 2026 (KBC) deck. The local copy and extraction are in `source-material/` (git-ignored). `source-material/demystifying-evals.md` extracts Anthropic's [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), the main outside source. The online research with links is in `source-material/gap-research.md`. `source-material/small-llms-agentic-coding.md` is the text of Niels Claeys' [Can small LLMs match Sonnet 5 for coding?](https://medium.com/datamindedbe/can-small-llms-match-claude-sonnet-for-agentic-coding-406f20b6cd5b) (its charts are images, so only the numbers in its text are used). Where a Visual says "Atlas SNN", the diagram is rebuilt in the house style (see `patterns.md`), copying its labels and numbers exactly. Slides carry no source footer (no `source:` in the frontmatter): sources live in each block's Linked content only.

**Markers.** The whole outline is a first draft. `[verify]` marks a fact not yet confirmed from a trusted source.

---

## 1. Cover

- **Section**: Intro
- **Type**: Cover
- **Title**: Agent evaluation
- **Narrative**: Welcome. For the next two hours we take one real agent and one real complaint, and learn what to do with them.
- **Visual**: Cover layout. Subtitle "Did it do the job, and how do you make it better?". `date: AI Academy`.
- **Linked content**: none

## 2. Meet Atlas

- **Section**: Intro
- **Title**: Meet Atlas, 6,000 readers and no marking day
- **Narrative**: First, the agent this whole module hangs on. A research organisation had a problem you may recognise: what they know is buried, and the answer to "who works on EUV?" exists somewhere, in a deck nobody remembers. So we built an agent you can talk to about all of it, and named it Atlas, after the titan who holds up the world. Some weeks it felt the other way round. [click] The researchers want to find relevant information, easily. [click] About 6,000 of them use it, and it searches around 100,000 documents, and counting. This is not a demo anymore. Nobody has time to read every answer, like a teacher with 6,000 essays and no marking day. [click] So two things matter: did it do the job, and how do we make it better? That's what the next two hours are about. One note on the little label in the corner: violet means what we did in Atlas, grey means something borrowed, and no label means the idea applies to any agent, including yours.
- **Visual**: Pill: Atlas. Adapted from Atlas S4, researchers half only. Before the first click only the title shows. Click 1: a person with a magnifying glass and a stack of documents, label "Researchers", line "Find relevant information, easily". Click 2: next to it, "6,000 users" and "100,000+ documents and counting", real figures only. Click 3: under both, one large line in violet, "Did it do the job? How do we make it better?".
- **Linked content**: Atlas S1, S4
- **TODO**: Speaker confirms the user and document numbers are still current ("about 6,000" and "about 100,000"), as in the sister module.

## 3. It misses the 2023 paper

- **Section**: Intro
- **Title**: "It misses the 2023 paper"
- **Narrative**: Now one answer it gave, and this really happened. A researcher asks Atlas to compare the HfO₂ ALD recipes in the lab's 2023 to 2025 papers. [click] It answers with one recipe, from a 2024 paper, and says no others exist. It sounds sure of itself. [click] The researcher co-wrote the 2023 paper, so she knows better. Her feedback: "Misses the 2023 paper". Nobody on the engineering team could have spotted that. We don't know the lab's papers. [click] So now the team has three questions. Is it really broken, or was she unlucky? [click] If it's broken, why? [click] And once we change something, is the new version better or worse? This module is how you answer those three.
- **Visual**: Pill: Atlas. Before the first click only the title shows. Click 1: a chat bubble from the agent: "One recipe, from a 2024 paper. No others exist." Click 2: a speech bubble from a person icon, labelled "Researcher", with the red cross and "Misses the 2023 paper". Click 3: the first question appears under the bubbles: "Is it really broken?". Click 4: "Why?". Click 5: "Is the new version better or worse?". Rebuilds the content of Atlas S62 and S68 (question and verdict) as a chat, not the slides themselves. The pill convention is spoken only, no click.
- **Linked content**: Atlas S61, S62, S68

## 4. The questions

- **Section**: Intro
- **Title**: The questions for today
- **Narrative**: To answer those three questions we need five things, and they are the five sections of today. First: why is this so hard? [click] Then: what do we test it on? [click] After the break: how does it fail, and where do we see it? [click] Then: who decides an answer is right, and is the new version really better? [click] And last: what keeps the world still, so the result is repeatable, and which tools do the work for you? Let's start with the first: why is this so hard?
- **Visual**: A numbered table with column headers "Question" and "Where". Before the first click the title, the headers and row 1 show, row 1 in violet (it hands over to the next section): "Why is this so hard?" to "Why agents are hard to evaluate". One row per click, in section order: "What do we test it on?" to "Designing the test set" · "How does it fail, and where do we see it?" to "The typical mistakes, in traces" · "Who decides it's right? Is the new version better?" to "Judging: code, LLM or human" · "What keeps it repeatable, and what tools help?" to "What's underneath, and the tools". Keep the Break out of the table.
- **Linked content**: Atlas S74 (the loop that closes the module)

## 5. Why agents are hard to evaluate

- **Section**: Why agents are hard to evaluate
- **Type**: Section divider
- **Title**: Why is this so hard to test?
- **Narrative**: Row one. Before we answer anything, one uncomfortable thing: an agent is harder to test than anything you've tested before. Let me show you why.
- **Visual**: Section divider layout. Section name "Why agents are hard to evaluate", no subtitle (like the other dividers).
- **Linked content**: Atlas S50

## 6. Three different animals

- **Section**: Why agents are hard to evaluate
- **Title**: Not a unit test, not an ML eval
- **Narrative**: You already test software, and some of you have evaluated ML models. Surely this is the same thing? It isn't. Three differences. [click] A unit test is a vending machine. Press B4, chips come out, every time. Same input, same output, one expected value. [click] A classic ML eval is the same deal at scale: a fixed set of examples, one label each, one prediction each. Run it twice, same score. [click] An agent is a taxi ride. Nobody checks the route, they check where you got dropped off, and you may take a different route each time. So the "label" isn't a value, it's what the world looks like at the end, and the route varies because the agent decides each step itself. That's why the tools you know don't fit. So let's draw what an agent actually is.
- **Visual**: Title only before the first click. A small table with three row labels on the left, shown with the first column: "Same input, same output?" · "What's the label?". Column 1 "UNIT TEST" (vending machine icon): "Yes" · "One expected value". Click 2: column 2 "ML EVAL" (no icon): "Yes" · "One label per example". Click 3: column 3 "AGENT EVAL" (taxi icon, violet): "Not always" · "The end state of the world". Earlier columns dim when the next appears.
- **Linked content**: [τ-bench, Yao et al.](https://arxiv.org/abs/2406.12045) (compares the database at the end of a conversation with a goal state); [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## 7. The same picture

- **Section**: Why agents are hard to evaluate
- **Title**: Every agent is the same picture
- **Narrative**: Let's draw one, with the researcher's question as the example. [click] Something comes in. Here, her question. For other agents it's a customer's message, or a whole conversation. [click] The agent: a model with instructions and tools, going round a loop. Think, call a tool, look at the result, think again. For her question, Atlas went round it a few times: search, query, answer. [click] The tools reach into an environment. For Atlas, the lab's documents and some data. For other agents, a database, an API, a folder of files. [click] And something comes out: an answer, plus whatever the tools changed in the world. For Atlas, only the answer. [click] Every agent you'll build is this picture; only what's inside the boxes changes. And look at what it is: not a function, but a system that keeps moving. In some boxes you hold the controls, in others you don't, and which is which depends on your use case. To say anything true about it, you have to measure it, and make that measurement repeatable. The problems that make this hard live in the boxes, not in the kind of agent.
- **Visual**: No pill (the picture is general; the grey example lines are Atlas). Before the first click only the title shows. Four boxes left to right, one per click, plain labels in `dg-cap`, each with one small grey example line underneath. Click 1: "INPUT", example "Compare the HfO₂ recipes, 2023–2025". Click 2: "AGENT" with a loop arrow on it and the sub-label "model + instructions + tools", example "search · query · answer". Click 3: "ENVIRONMENT" with a two-way arrow to AGENT, example "the lab's documents, data". Click 4: "OUTCOME" with an arrow from the agent, sub-label "what changed + the answer", example "an answer". Click 5: the grey example lines dim, and two violet lines underneath: "Any agent: same boxes, different contents" and "A moving system: measure it, make it repeatable". This picture is the deck's system picture: it returns on the next slides (five words, what moves, hold still). Keep box names and positions identical wherever it returns.
- **Linked content**: [Anthropic, Demystifying evals for AI agents, "The structure of an evaluation"](https://www.anthropic.com/research/demystifying-evals-for-ai-agents); Atlas S16, S57 (tools)

## 8. Five words

- **Section**: Why agents are hard to evaluate
- **Title**: Five words we'll use all day
- **Narrative**: Five words for the rest of the day, and each one is a piece of this picture. [click] A task is one test: an input plus what success looks like. Compare the HfO₂ recipes in the lab's 2023 to 2025 papers, and success means the answer includes the 2023 paper, the one the researcher said was missing. [click] A trial is one run of the whole picture on that task. Agents vary, so you run the same task several times, and each run is a trial. [click] A transcript is the full record of a trial: every message, every tool call, every result. For Atlas: the calls to `search_source` and `query_source`, what came back, and the answer. You'll also hear it called a trace; we'll open one after the break. [click] The outcome is what's left in the environment at the end. An agent that pays refunds can end its transcript with "Done, I've refunded you 40 euros"; the outcome is whether the payments table has that refund, or not. What the agent says is in the transcript; what it left behind is the outcome. Atlas only reads, so for Atlas the answer is all there is to check. [click] A grader checks the transcript or the outcome against what success looks like. Here a simple check: is the 2023 paper among the sources in the answer? A task can have several graders, one per thing you care about.
- **Visual**: No pill (general; the examples are spoken, the task card is Atlas). The system picture small and grey at the top as context from the start. One word lands on it per click, label in `dg-cap`, short text under it. Click 1: "TASK" on INPUT, card "Compare the HfO₂ ALD recipes, 2023–2025" and "Success: the 2023 paper is in the answer". Click 2: "TRIAL" as a bracket around the whole picture, with "×3" ("TRIAL 1, 2, 3"). Click 3: "TRANSCRIPT" on the loop, three lines `search_source` · `query_source` · answer. Click 4: "OUTCOME" on the OUTCOME box, "what's left at the end", with a small grey example "payments: refund row?" and a tick and a cross. Click 5: "GRADER" under the picture, a tick box "2023 paper cited?".
- **Linked content**: [Anthropic, Demystifying evals for AI agents, "The structure of an evaluation"](https://www.anthropic.com/research/demystifying-evals-for-ai-agents); Atlas S57 (tool names)

## 9. Same question, three runs

- **Section**: Why agents are hard to evaluate
- **Title**: Same question, three runs, two answers
- **Narrative**: Now the problems, and they live in the boxes. The first box that moves is the agent itself. [click] We asked Atlas the same question three times. Answers A, A, B. Same input, different trajectory, sometimes a different answer. You'd like to switch this off. Set temperature to zero, surely? [click] Not even that. Thinking Machines sampled one prompt 1,000 times at temperature zero from an open model, Qwen3-235B, and got 80 different outputs. The cause is on the server: the numbers change a little depending on how busy it is. That was their own server, but my reading is that on a hosted API you can't fix it either. So you don't try to remove it. You repeat the run, and treat one run as one sample.
- **Visual**: No pill (general lesson; the A, A, B example is Atlas S53). Before the first click only the title shows. Click 1: rebuild of Atlas S53: one prompt box on the left, three arrows to three answer boxes "A", "A", "B" (the B in violet). Click 2: under it, a small label "temperature = 0" with "Qwen3-235B, 1,000 runs" and "80 different outputs".
- **Linked content**: Atlas S53; [Thinking Machines, Defeating Nondeterminism in LLM Inference](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)

## 10. The world moves

- **Section**: Why agents are hard to evaluate
- **Title**: Even the world moves
- **Narrative**: The second box that moves is the environment. [click] In one week of Atlas in production: new documents on Monday, an API v2 on Wednesday, a tool renamed on Friday. We changed nothing in the agent, and the results moved. So whatever you measure today is a photo of a moving target. [click] And the third box that moves is the input. Nobody hands you the list of questions users will ask, and the people asking change too. Hold that thought: we come back to it with a map, when we pick what to test.
- **Visual**: Pill: Atlas. Rebuild of Atlas S54. A small grey copy of the system picture in the corner with the ENVIRONMENT box in violet, from the start. Before the first click only the title and the small picture. Click 1: a Monday to Friday strip with "new docs" on Monday, "API v2" on Wednesday, "tool renamed" on Friday, caption "Results drift without a code change". Click 2: the strip dims, the INPUT box of the small picture turns violet too, caption "And the questions change".
- **Linked content**: Atlas S54

## 11. 95% is not 95%

- **Section**: Why agents are hard to evaluate
- **Title**: 95% per step is not 95%
- **Narrative**: And the loop itself turns small errors into big ones. It's just arithmetic: an agent isn't one decision, it's a chain of trips round the loop. [click] Say each step is right 95% of the time, which sounds great. [click] Chain ten steps, and assuming the errors are independent, 0.95 to the power ten is about 60%. [click] So a small error somewhere early gets carried along and shows up as a wrong answer at the end, with nothing near the end looking odd. That's why a bad answer on its own doesn't tell you where it broke. You need the path, the transcript, to see which step went wrong.
- **Visual**: Before the first click only the title. Click 1: one box labelled "95% per step". Click 2: ten boxes in a row, "step 1" to "step 10", and under them "95% × 95% × … ≈ 60%" with "end to end". Click 3: one early box is marked in violet with an arrow along the remaining boxes to the final "wrong answer", caption "Somewhere early. Where?". Rebuild of Atlas S55 (labels and numbers as in the original, without its "grade the trajectory" line).
- **Linked content**: Atlas S55

## 12. Tests are what let you change it

- **Section**: Why agents are hard to evaluate
- **Title**: Tests are what let you change it
- **Narrative**: So it varies, it moves, and it compounds. It's tempting to skip testing, ship it, and let the users tell you. Here's where that ends. [click] Someone reports a problem, you fix it, and something that used to work quietly breaks. Nobody notices. [click] Until the day users say "it got worse". And nobody can check, because nobody measured what "better" was. The researcher's complaint is a small version of this. [click] Tests are the way out, and they do more than catch breakage: evaluation is how you make the agent better. Think of a recipe you want to tweak. You can only tell whether the extra salt helped if you taste the same dish the same way. Atlas will keep changing: a new tool, new kinds of documents, a new model. So you change one thing and run the same tests. Then two questions: did it get better where I aimed, and does everything that worked still work? If both answers are yes, you ship. If either is no, you find out before the users do. [click] Without that, every feature is a leap of faith, and the team slows down because everyone is afraid to touch anything. How to build those tests is the rest of the module.
- **Visual**: Pill: Atlas. Merges the old "You can't fix what you don't know is broken" slide. Before the first click only the title shows. Click 1: top, small, a loop of two boxes with arrows, "Fix one thing" and "Break another", in grey. Click 2: a user speech bubble leaving the loop, "It got worse", and next to it in coral "Nobody can check". Click 3: the top row dims; below it a flow "Change one thing" → "Run the same tests", which splits into two questions with green checks, "Better where I aimed?" and "Nothing else broke?", both joining a node "both yes?" → "Ship", plus a coral dashed branch back to the start, "no: fix it first". Click 4: in violet, "No tests, no safe change".
- **Linked content**: Atlas S50; [Anthropic, Demystifying evals for AI agents, "Why build evals?"](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents); forward to "Two suites: a hill and a gate"

## 13. Hold still what you can

- **Section**: Why agents are hard to evaluate
- **Title**: Hold still what you can, repeat what you can't
- **Narrative**: So we measure. But how do you measure something that keeps moving? Say you change the prompt on Monday, and on Tuesday the score is up. Was it your change, the new documents, or luck? Every experiment has this problem, and the answer is old: change one thing, keep the rest still, repeat, and write it down. So go box by box and ask: can I hold this still? [click] The agent, yes. It's code: pin it to a commit and an exact model version. [click] The environment depends on your use case. Atlas can freeze a copy of its documents. An agent that pays refunds shouldn't pay real ones in a test, so it gets a clean copy of the payments system. And real users you can't freeze at all, but you can simulate one: another model playing the customer. [click] What you can't hold still, like the model's randomness or a live API you don't own, you repeat and count. The more it moves, the more runs. [click] And record everything: the transcript of every run, and what it ran on, so afterwards you can tell what changed. [click] Skip any of these and a number means nothing: you can't tell a fix from luck, or from a change in the world. This is a preview: repeating gets done properly in Judging, holding still and recording in the section after.
- **Visual**: No pill. The system picture in grey as context from the start (same boxes and positions as "Every agent is the same picture"), with the line "Can I hold it still?". Labels land on it, one per click, navy for what is held still: Click 1: on AGENT, "PIN · commit + model version". Click 2: on ENVIRONMENT, three short labels "SNAPSHOT", "CLEAN COPY", "SIMULATED CUSTOMER". Click 3: on the loop arrow, violet "REPEAT · and count". Click 4: under the picture, "RECORD · transcript + what it ran on". Click 5: one violet line at the bottom: "Otherwise you can't tell a fix from luck".
- **Linked content**: [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (isolated trials, simulated users); Atlas S70, S71 (snapshot, previewed); Atlas S53 (repeat)
- **TODO**: Owned later: pinning and snapshots in "The agent is code. The sources are data.", clean rooms in "Clean room for every trial", the simulated customer in "To test a conversation, you need a customer", repeats in "One run is not a result". Keep the words on this slide the same as there.

## 14. Swiss cheese

- **Section**: Why agents are hard to evaluate
- **Title**: You can't be perfect, but you can get Swiss cheese
- **Narrative**: That's how you measure. One honest note: no single method catches every problem. Think of slices of Swiss cheese: each one has holes, but you stack them so a problem has to slip through all the holes at once. [click] The first slice is automated evals: tests that run the agent and grade what it did, fast and repeatable, on every change. They only catch what someone thought to test. This is the slice this module builds, and with 6,000 users and no marking day, it has to run without us. [click] The second is a person reading, step by step, what the agent did. Slow, doesn't scale, but they notice the odd thing nobody wrote a test for. [click] The third is real life: production monitoring, A/B tests, and what users tell you. The 2023 paper came through this slice: a user told us. It works, but it's the most expensive place to catch a problem, because a user already got the wrong answer. Anthropic lists six methods: automated evals, production monitoring, A/B testing, user feedback, manual transcript review and systematic human studies. Pick the ones that cover each other's holes. And every problem that gets through to the last slice should become a test in the first. That's what we'll do with this complaint.
- **Visual**: Cheese slices drawn as three offset rounded rectangles with holes, in the house style (rebuild of Atlas S56, not the image). Before the first click only the title shows. Click 1: slice one, label "AUTOMATED EVALS" with the line "What this module builds". Click 2: slice two, label "MANUAL REVIEW" with the line "Notices what no test asked about". Click 3: slice three, label "PRODUCTION MONITORING · A/B · USER FEEDBACK" with the line "Real use, at scale". A red arrow passes through the holes of all three at the end of click 3.
- **Linked content**: Atlas S56, S61; [Anthropic, "How evals fit with other methods"](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

## 15. Three agents, three places to look

- **Section**: Meet the agents
- **Title**: Three agents, three places to look
- **Narrative**: Atlas only reads, so it can't show us everything. We borrowed two more agents, and together with Atlas they carry the examples for the rest of the day. All three are drawn the same way; look at what changes between them. [click] Atlas reads. Its tools search the documents, query the data in SQL and fetch a whole document, and I'm simplifying, the real list is longer. Think of a librarian: she fetches what you ask for, but she can't rewrite the books. All there is to check is the answer, and it can fail quietly: it can leave something out, like the 2023 paper. You check: did it find everything, and is it backed by the sources? [click] The refund agent works for a customer support team. It looks up the order, like Atlas, and then it pays the refund through a payments API. It's a cashier who can open the till. And it can say "I've refunded your order" and be wrong, or polite, or both. Did the right refund get paid, and nothing else? That's the outcome from the five words: you check the database, not the words. [click] The analyst agent writes and runs Python on company data. Its first tool just loads the data, like Atlas; the new part is the code it writes and runs. It's the contractor who brings their own tools: its code is a tool it wrote itself. You don't read the code and guess. You run it in a clean environment, with fresh data, and check the result. If it's code, let the computer decide. [click] Same question for all three: how do you know it did the job? Same problems, too: they move, they vary, they compound. Only where you look at the end changes. The refund agent comes back in Judging, the analyst agent near the end.
- **Visual**: No pill (all three agents on one slide; the tiles name them). Before the first click only the title shows. Three columns, one per click, in the order reads, acts, runs code. Each column: the agent tile (Atlas `i-ph-books-bold` "READS", Refund agent `i-ph-receipt-bold` "ACTS", Analyst agent `i-ph-terminal-window-bold` "RUNS CODE"), then the agent's own small drawing, all three in the same grammar (navy boxes and arrows, a row of input, AGENT, output, and one box under the AGENT), with the one place to look at the end ringed in violet. Atlas: QUESTION to AGENT to ANSWER "+ sources" (ringed), and DOCUMENTS "read only" under the AGENT with a one-way arrow up labelled "reads". Refund agent (the ring sits on the database, not the reply): CUSTOMER "chat" with a two-way arrow to AGENT, AGENT to REPLY "refunded!" (grey, not to be trusted), and an arrow down labelled "writes" to PAYMENTS DB "the refund row" (ringed). Analyst agent: REQUEST to AGENT to RESULT "checked by re-running" (ringed), and under the AGENT a dashed SANDBOX container holding a dark "its own code, runs on the data" tile, with a two-way arrow labelled "runs". Under each drawing two lines: "TOOLS" (under Atlas "Search · Query · Fetch (simplified)", under the analyst "Load data · Run Python (writes its own tool)") and "LOOK AT:" with "the answer: all found, backed by sources" / "the database, not the words" / "run its code, check the result". Click 4: one violet line under all three: "How do you know it did the job? Same question, different place to look."
- **Linked content**: Atlas S16, S57; [Anthropic, "Research agents", "Conversational agents" and "Coding agents" in Demystifying evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents); [τ-bench, arXiv:2406.12045](https://arxiv.org/abs/2406.12045) (database state at the end of the conversation)

## 16. Designing the test set

- **Section**: Designing the test set
- **Type**: Section divider
- **Title**: Designing the test set
- **Narrative**: We have the picture and the words. Now the practical part, and the first question: what do we test it on? If we want to measure an agent, we need something to measure it on. [click] What goes in the test set, where does it come from, and how do we know a task is any good?
- **Visual**: Section divider layout. Before the first click only the title shows. Click 1: subtitle "What goes in it, where it comes from, how to tell a good task".
- **Linked content**: none

## 17. A handful of dots

- **Section**: Designing the test set
- **Title**: Your test set is a handful of dots
- **Narrative**: Let's draw every question Atlas's users could ask on one map. Left to right: how much the answer needs, one lookup or many sources combined. Top to bottom: what it's about, papers, slide decks or people. For your own agent, pick the two things that best tell its questions apart. [click] Each dot is one question. They aren't spread evenly. There are crowded places, questions people ask all day, like "find a paper", and empty stretches in between. And nobody hands you this map: you draw it from what users actually ask. [click] You can't test every dot. A test set is a handful of dots you pick, and each dot is a task: a question plus what counts as right. [click] Your score only tells you about the patches your dots cover. It's an election poll: a thousand people tell you about a whole country, if you asked the right thousand. Ask only your colleagues and you learn about your colleagues. [click] So the question for this section is: which dots?
- **Visual**: Pill: Atlas. The task map, one shared component (`TaskMap`). Before the first click only the empty axes show: x axis "HOW MUCH THE ANSWER NEEDS", from "one lookup" to "many sources combined"; y axis "WHAT IT'S ABOUT", three bands "Papers", "Slide decks", "People". Click 1: 100 grey dots appear, crowded in four places, each with a small grey label: "find a paper" (papers, left), "compare across papers" (papers, right), "summarise a project" (decks, middle), "who works on …?" (people, left), the rest scattered. Click 2: eight dots spread over the map turn violet, legend on the right "YOUR TEST SET · each dot a task: a question + what's right". Click 3: a soft violet patch around each violet dot, legend "what your score covers". Click 4: violet "Which dots?". Small grey caption "illustrative". The same map returns on the next slide, and as a bare thumbnail on "Read 50 transcripts" and "Twenty tasks today".
- **Linked content**: [Anthropic, Demystifying evals for AI agents, roadmap step 1](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## 18. Where your users are

- **Section**: Designing the test set
- **Title**: You don't know where your users are
- **Narrative**: Here's the uncomfortable part: you pick the dots, but you don't know where your users are. [click] The tests you write yourself land on the left: one lookup, a question you can imagine and an answer you already know. [click] The users ask what they need, and in Atlas a lot of what matters to users sits on the right: compare conditions across papers. The sessions with researchers brought tasks like that, and only they knew what a right answer was. Our researcher's question, the 2023 paper, lives right here, far from the tests you'd have written. [click] Notice the gap. The tests you'd write sit where you already know the answer, and the users ask somewhere else. That's why the most important thing in this section is also the hardest: what your users want isn't written in any spec. You have to go and find it.
- **Visual**: Pill: Atlas. The map from the last slide, grey, with its cluster labels, from the start. Click 1: eight dots on the left ("find a paper", "who works on …?") turn violet with their patches, legend "TESTS YOU'D WRITE · where you know the answer". Click 2: a navy ellipse around "compare across papers", legend "WHAT MATTERS TO USERS", and a coral ring on one dot of it with the label "the 2023-paper question ↓". Click 3: violet line "Not in any spec. Go and find it." Small grey caption "illustrative".
- **Linked content**: Atlas S63
- **TODO**: Where the dots sit is illustrative, not a measurement of Atlas's questions or test set; say so if asked.

## 19. Where tasks come from

- **Section**: Designing the test set
- **Title**: Real users write better tests than you do
- **Narrative**: Where do the tasks come from? Four places, and each is a way to find where your users are on the map. [click] First, user sessions. When Atlas went to researchers, each session gave us two things: the tasks they actually wanted, and their verdict on every answer. That verdict is the right answer, from someone who knows it, and we could never write it ourselves. That's the third slice of the cheese, real use, feeding the first. [click] Second, production transcripts: everything real users already asked, whether or not they complained. [click] Third, what you already check by hand before a release, plus bug reports and support failures. Someone was annoyed enough to write those down, so they're tasks waiting to happen. [click] Fourth, when real questions come without answers, we generate them. Three slides from now.
- **Visual**: Pill: Atlas. A vertical list of four rows appearing one per click, each a short label, no bars. Click 1: "User sessions" with the sub-label "comes with a verdict" and a mini-card echoing Atlas S63: "✗ Not happy: Misses the 2023 paper". Click 2: "Production transcripts". Click 3: "What you check by hand, bug reports, support failures". Click 4: "Synthetic generation". Before the first click only the title shows.
- **Linked content**: Atlas S63, Atlas S58, [Anthropic, roadmap step 1](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

## 20. Read the transcripts

- **Section**: Designing the test set
- **Title**: Read 50 transcripts before you write 50 tasks
- **Narrative**: But which failures should become tasks? Don't guess, read. [click] Take 30 to 100 transcripts, open them one by one, and for each write down only the first thing that went wrong, in your own words. The first, because one early mistake causes the later ones. It's what a doctor does with a pile of patient notes: nobody starts with a theory, they read the notes. [click] Next, group the notes that mean the same thing and name each group, in symptoms a user would complain about. The method has a name: open coding, then axial coding. Open coding is the free notes, axial coding is the grouping. [click] Then count. [click] The biggest groups are your first tasks: on the map, they are the places where users get hurt most. This is the most useful hour you'll spend on an eval, and nobody can do it for you, because only you know what counts as wrong. It's the second slice of the cheese, a person reading, and what they find becomes tasks in the first. Stop when new transcripts stop showing new kinds of failure. The counts are made up, to show the shape. And these are symptoms. The next section names the causes behind these.
- **Visual**: Before the first click only the title shows. Click 1: a stack of transcript cards (i-ph-file-text-bold) labelled "50 transcripts", the top card with a handwritten-style note "first failure: ...". Click 2: the notes move into 4 named boxes: "Missed a key paper", "Wrong time range", "Cited the wrong section", "Answered from outside the sources". Click 3: a count appears on each box as a bar chart sorted high to low, labelled "EXAMPLE, made-up numbers". Click 4: the top two bars get a violet arrow to a box "Your first tasks", next to a small grey thumbnail of the task map with its crowded places lit violet. Small caption under the title after click 2: "open coding, then axial coding".
- **Linked content**: [Hamel Husain, Evals FAQ (annotate 30, review 100, stop at saturation)](https://hamel.dev/blog/posts/evals-faq/)
- **TODO**: Counts are invented. Atlas S63 and S68 have none; replace with real numbers if the speaker has them. Group names are symptoms only, so they don't pre-empt the next section's three causes.

## 21. Start small, start early

- **Section**: Designing the test set
- **Title**: Twenty tasks today beat two hundred next quarter
- **Narrative**: How many dots do you need to start? Fewer than you think. The most common mistake is waiting: people think a test set means hundreds of tasks, so they never start. [click] Say you wait until you have 200 tasks. That takes a quarter. Meanwhile you keep changing the agent every week, a new instruction, a new tool, and every one of those changes goes out unchecked. You are changing it blind. [click] Now start today with 20 tasks from real failures. Anthropic suggests 20 to 50 as a good start. From week one, every change gets checked. It's like a house move: you don't need a perfect inventory, you need the first ten boxes labelled. [click] And pick the failures by how much the user was hurt, so the first boxes are the ones that matter.
- **Visual**: Before the first click only the title shows. Two timelines of twelve weeks, no big number and no task-map thumbnail. Click 1: the top line "WAIT FOR 200 TASKS", twelve coral crossed circles (one per week), "every change goes out unchecked" and "a quarter later: test set ready". Click 2: the line below "START WITH 20", twelve green ticked circles, "every change checked, from week one". Click 3: violet line "Pick the ones that hurt users most". Small grey caption "weeks, left to right" and "week 1" / "week 12" labels at the ends of each lane, all appearing with their lane.
- **Linked content**: [Anthropic, Demystifying evals for AI agents, roadmap steps 0 and 1](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

## 22. No answers? Write the question from the answer

- **Section**: Designing the test set
- **Title**: No answers? Write the question from the answer
- **Narrative**: There's a cheap place to start: test the tools before the whole agent. [click] In Atlas the agent searches through a tool called search_source, so we benchmark that on its own, no agent in the loop. A question goes in, the top chunks come out, and we need to know which chunk was right. [click] The catch: real questions come with no answers. A researcher types "mos2 mobility after anneal?" and nobody wrote down the right chunk. [click] So we flip it. Take a chunk of a real paper, ask an LLM to write a question it answers. Real questions set the style, the chunk is the answer, and the chunk's id is the answer key. It's a pub quiz: you start from the fact, then write the question. [click] Now each question knows its chunk, so we score retrieval exactly. The right chunk came back second, so the score is one over two: 0.5, reciprocal rank. We keep scoring light here; judging answers in general comes later.
- **Visual**: Pill: Atlas. Rebuild of Atlas S57–S59 in one growing diagram. Before the first click only the title shows. Click 1: "Question" to "search_source" to "top-k chunks" to "expected = ?". Click 2: a real question in grey, "mos2 mobility after anneal?", with a red "?" over expected. Click 3: a chunk "publications#412" with an arrow to a generated question "Which anneal temperature maximised MoS₂ mobility?" and "expected = publications#412". Click 4: top-5 row "#398, #412, #413, #57, #1203" with #412 highlighted at rank 2 and the line "reciprocal rank = 0.5".
- **Linked content**: Atlas S57, S58, S59

## 23. If two experts disagree, the task is broken

- **Section**: Designing the test set
- **Title**: If two experts disagree, the task is broken
- **Narrative**: You saw that users aren't one crowd. Here is what that does to a single task. A task is only useful if everyone agrees what passing means. Remember this one. [click] The same answer got a tick from a process engineer, who just needed today's recipe, and a cross from a materials scientist, who wanted a comparison across papers. They weren't disagreeing about the answer, they were answering different questions. The task didn't say which. So the test is: give the task to two experts, separately. If they reach the same verdict, it's clear. If not, fix the task, not the agent. It's an exam question two teachers would mark differently. [click] And if an agent scores 0% over many trials, check the task first. Anthropic found Terminal-Bench tasks that needed a file path the task never gave, so the agent failed through no fault of its own. A broken task looks exactly like a weak agent.
- **Visual**: Pill: Atlas. Before the first click only the title shows. Click 1: rebuild of Atlas S65: one answer card, two reviewer cards, "Process engineer ✓ good: I just need the recipe we run today" and "Materials scientist ✗ not good: Misses the 2023 paper", with the line "Same verdict, on their own?" and a red cross. Click 2: a chart of 0 out of 10 trials in red with the caption "0% over many trials = check the task first".
- **Linked content**: Atlas S65, [Anthropic, roadmap step 2 (Terminal-Bench file path)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

## 24. Rewrite the vague question

- **Section**: Designing the test set
- **Title**: "Is this answer right?" needs an answer key
- **Narrative**: So how do we fix a vague task? Take the researcher's question: compare the HfO₂ recipes in our 2023 to 2025 papers. There was no single chunk to point at, so the benchmark couldn't score it. [click] Keep the question as it is. [click] Add what a correct answer must contain: the set of papers it has to find, say the 2023 and the 2024 one, written down by the researcher who co-wrote the 2023 paper. It's the marking scheme a teacher writes before grading. And it is also a reference solution: an answer we know passes, which proves the task can be solved. [click] Now the check is plain: did the answer cover every paper in the set? Two experts will agree, and a code check can do it.
- **Visual**: Pill: Atlas. Before the first click only the title shows. Click 1: a card "Compare the HfO₂ ALD recipes in our 2023–2025 papers" with "expected = ?" in grey. Click 2: the "?" is replaced by a set of two paper chips "2023 paper", "2024 paper", labelled "Reference solution". Click 3: a small checklist under it: "Cites every paper in the set" with a tick.
- **Linked content**: Atlas S61, S62, [Anthropic, roadmap step 2 (reference solutions)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- **TODO**: Speaker to confirm the paper set shown ("2023 paper", "2024 paper") matches the real answer key. S62 says only that the researcher co-wrote the 2023 paper and the agent cited a single 2024 paper.

## 25. Test the "should" and the "shouldn't"

- **Section**: Designing the test set
- **Title**: Also test when it should stay out of it
- **Narrative**: A test set made only of "do the thing" tasks has a trap. An agent that always searches the web would score perfectly. So some of your dots should be questions where the right move is to stay out of it. Test both sides. [click] Cases where the behaviour should happen: the answer needs fresh information, so it must search. [click] And cases where it should not: a question the agent can answer by itself, so searching is waste. It's a smoke alarm: one that never rings is useless, and so is one that rings when you make toast. [click] Atlas has a task type like that: questions outside our sources. Our view is that the right behaviour is to say so, not to invent an answer, so we want that task in the set on purpose.
- **Visual**: Before the first click only the title shows. Click 1: a left column "SHOULD" with a card "Needs fresh info" and a tick next to an icon "web search: yes". Click 2: a right column "SHOULD NOT" with a card "Agent already knows" and a tick next to "web search: no". Click 3: a separate card below both columns, tagged Atlas: "Outside our sources" with "says so, no invented answer" (the team's view). Pill: none (a general lesson with an Atlas example).
- **Linked content**: [Anthropic, roadmap step 3 (balanced problem sets)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), Atlas S63 ("outside our sources" task)

## 26. Two suites: a hill and a gate

- **Section**: Designing the test set
- **Title**: One suite to climb, one to keep green
- **Narrative**: Not all tasks play the same role, so keep two suites. [click] The capability suite is a hill to climb. It holds hard tasks the agent mostly fails today, so it starts low and gives you something to improve. [click] The regression suite is a gate. First the word: a regression is something that used to work and now doesn't, because of a change you made somewhere else. Fix a squeaky door and the window stops closing. Say we fix how Atlas compares papers and a plain "find a paper" question starts failing: that is a regression. So the gate holds tasks the agent already does well, it should sit near 100%, and any drop means something broke. [click] A task that passes reliably graduates to the gate. In Atlas, "Misses the 2023 paper" starts on the hill. After the compare-papers fix, it joins the 41 questions researchers were happy with, which are the regression suite, re-run on every change. Keep that number, 41: it comes back. [click] And if the whole hill turns green, the suite is saturated: it can't tell you anything new, and you need harder tasks. A climbing wall you can already top has nothing left to teach.
- **Visual**: Pill: Atlas. Before the first click only the title shows. Click 1: a left box "CAPABILITY" with a bar at about 20% and the caption "a hill to climb". Click 2: a right box "REGRESSION" with a green bar near 100% and the caption "a gate that stays green", and right under the two boxes a strip defining the word: "REGRESSION · find a paper ✓ → after the compare fix → find a paper ✗", with "illustrative". Click 3: below, an arrow from the left to the right labelled "graduates", with a chip "Misses the 2023 paper" that ends next to the box "41 questions users were happy with" tagged Atlas. Click 4: the left bar rises to 100% and turns green with the label "saturated: write harder tasks".
- **Linked content**: Atlas S72, Atlas S74, [Anthropic, capability vs regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

## 27. More than pass or fail

- **Section**: Designing the test set
- **Title**: Same score, three times the bill
- **Narrative**: One last thing to record for every task: pass or fail is not the whole story. [click] Two versions both pass 40 of 50 tasks. Same score. Which one is better? The score can't tell you. It's like two cars that both reach the destination: arriving is not enough, you also want to know about the fuel and the hours. [click] So next to the verdict, record what the run cost: how many turns it took, how many tokens, what it cost in money, how long it took. Now the picture changes: version B used three times as much of everything. Same score, three times the bill, and you'd only see it because you wrote it down. [click] Atlas already does part of this: the retrieval benchmark logs total cost per run (the field is total_cost_usd) next to the scores, and a single Atlas run can be priced and timed too: nine cents, one minute ten. [click] Before the break, let's see all of this on one real benchmark, start to finish.
- **Visual**: Pill: Atlas. Before the first click only the title shows. Click 1: two rows, "Version A · 40/50 ✓" and "Version B · 40/50 ✓", with the line "Same score. Which one is better?" and caption "illustrative". Click 2: four columns TURNS, TOKENS, COST, TIME appear on the rows as bars, A short (navy, about a third), B full (coral) with a "3×" label on its cost bar; violet line "Next to pass or fail, record what the run cost". Click 3: "cost per run, logged next to the scores in the Atlas benchmark" (Atlas S60) and a chip "one run: $0.09 · 1m10s" (Atlas S67). Click 4: the line "Next: one real benchmark, start to finish".
- **Linked content**: Atlas S60, Atlas S67, [Anthropic, what to track besides success](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- **TODO**: S67's spans (slides search, people, diagram render) look like a different Atlas skill than the research agent, so the chip says "one run", not a research run. The speaker confirms it is an Atlas run.

## 28. The question and the setup

- **Section**: Designing the test set
- **Title**: Could a small model take over the routine work?
- **Narrative**: Before the break, everything in this section on one real case: a question we had at Dataminded, and the setup we used to answer it. Coding assistants get more expensive every few months, but many of the jobs we hand them are routine: a Terraform module, a script that processes files, documentation. Could a smaller model, about 30 billion parameters, hosted by us, take over those jobs and leave the frontier model for the hard ones? [click] The model under test. Two kinds: small models we host ourselves, Gemma4 31B and Qwen3.5 122B, which is big on paper but a mixture of experts that uses only 10 billion parameters at a time, and frontier models as the yardstick, an older GPT-5 and Sonnet 5. [click] But you never test a model alone. It works inside a harness, the same word from Foundations: a coding agent, opencode, plus some tools. Model plus harness is the thing that gets a score. [click] Each task gives the agent an instruction and some existing code. [click] When the agent says it is done, hidden tests check the result, and the score is the share of tasks that pass. This is the picture to keep in your head for the next slides: same setup, different tasks. First, the shortcut everyone tries.
- **Visual**: Grey pill "DATAMINDED · CODING BENCHMARK". The question in a grey card from the start: "Can a ~30B model we host do our routine coding, so the frontier model only gets the hard problems?". Then a left-to-right diagram. Click 1: a navy box "MODEL UNDER TEST: Gemma4 31B, Qwen3.5 122B …" with "Self-hosted small models (Qwen3.5: 10B active)" and a grey line "Yardstick: frontier models (older GPT-5, Sonnet 5)". Click 2: a grey group box "HARNESS" around the model, "coding agent: opencode · tools". Click 3: a box "TASK: instruction + existing code" with an arrow into the harness. Click 4: an arrow to "HIDDEN TESTS: pass or fail" and on to "SCORE: % passed".
- **Linked content**: [Niels Claeys, Can small LLMs match Sonnet 5 for coding?](https://medium.com/datamindedbe/can-small-llms-match-claude-sonnet-for-agentic-coding-406f20b6cd5b) (local copy: `source-material/small-llms-agentic-coding.md`); [opencode](https://opencode.ai/)
- **TODO**: Built from the article's text only (which models, opencode as the agent, hidden tests). The article does not say which agent ran LiveCodeBench, so the diagram describes the setup generally, as the custom benchmark ran it.

## 29. Can't I just use a public benchmark?

- **Section**: Designing the test set
- **Title**: A leaderboard measures someone else's job
- **Narrative**: Can't I just use a public benchmark? A public benchmark is a handful of dots too, on someone else's map. At Dataminded we tried exactly that, with the setup you just saw. [click] We started with LiveCodeBench: 82 coding problems published after February 2025, newer than the training data, so they are unlikely to be memorised. Gemma4 31B came within 10 points of an older GPT-5. Promising. But in daily use it kept writing broken code and making things up. [click] So what does that benchmark measure? Algorithm puzzles, solved from scratch. Our work is changing an existing codebase that leans on Terraform providers and libraries. Aider's Polyglot starts from a stub of existing code, which is closer, but the interface is still fixed for you. So we needed tasks from our own work, built the way this section showed, and a tool to run them.
- **Visual**: Grey pill "DATAMINDED · CODING BENCHMARK" in the place of the Atlas pill. Before the first click only the title shows. Click 1: a card "LIVECODEBENCH" with "82 problems, after Feb 2025" and "Gemma4 31B: within 10 points of an older GPT-5", and beside it a coral note "In daily use: broken code, made-up things". Click 2: two short lines under the card, "Measures: puzzles from scratch" and "Our work: change existing code, use libraries", with a mismatch mark between them, and a small grey line "Polyglot: closer, still a fixed interface". The comparison and the shortlist line moved to the new slide "Same models, a different ranking".
- **Linked content**: [Niels Claeys, Can small LLMs match Sonnet 5 for coding?](https://medium.com/datamindedbe/can-small-llms-match-claude-sonnet-for-agentic-coding-406f20b6cd5b) (local copy: `source-material/small-llms-agentic-coding.md`); [LiveCodeBench](https://livecodebench.github.io/); [Aider Polyglot benchmark](https://github.com/Aider-AI/polyglot-benchmark)
- **TODO**: The result charts in the article are images, so only the numbers in its text are used (82 problems, within 10 points). The setup (question, models, harness, tests) is on the new slide before this one.

## 30. Meet Harbor: did it finish the job?

- **Section**: Designing the test set
- **Title**: Meet Harbor: did it finish the job?
- **Narrative**: The tool we ran them on is Harbor, so a proper introduction first: it runs the setup you saw, the task, the agent, the hidden tests and the score. Harbor is an open-source framework for running agents on tasks and checking whether they finished the job. It comes from the creators of Terminal-Bench and is the official harness for Terminal-Bench 2.0. It's like a driving test centre: the same route, the same car for every candidate, an examiner with a checklist the candidate never sees, and a score sheet at the end. [click] First, the task. A task is a folder: an instruction for the agent, the environment it works in, hidden tests, and a reference solution. Whoever writes the task decides what done means. [click] Second, a fresh container. For each task Harbor starts a clean, isolated environment, a fresh, throwaway room per task, and lets the agent work in it. Docker by default, or cloud sandboxes if you want many at once. [click] Third, the verifier. When the agent stops, Harbor runs the hidden tests in that container. They check the end state, not what the agent said it did. [click] Fourth, the reward. The verifier writes a score, and Harbor collects the scores of all tasks and trials, in parallel if you want. Because a run is one command, you can repeat it whenever something changes. [click] So use Harbor for agents that act: code, files, commands, where the result is a state you can check. It doesn't judge what the agent wrote, only the end state; we'll meet two more tools later in this module.
- **Visual**: Grey pill "DATAMINDED · CODING BENCHMARK". Top row from the start: the Harbor logo, the line "Runs an agent on tasks in containers and checks the end state.", and a small grey line "Open source (Apache-2.0) · harbor-framework, from the creators of Terminal-Bench". Label "HOW IT WORKS" and four boxes joined by arrows, one per click: "TASK: a folder (instruction, environment, hidden tests)", "CONTAINER: fresh and isolated (the agent works here)", "VERIFIER: hidden tests (check the end state)", "REWARD: a score per task (collected over all runs)". Click 5: centred violet line "Use it to: grade agents that act, on tasks you can re-run". Title accent on the tool name: "Meet Harbor: did it finish the job?" with "Harbor" in violet.
- **Linked content**: [Harbor on GitHub](https://github.com/harbor-framework/harbor) (Apache-2.0; "from the creators of Terminal-Bench"; official harness for Terminal-Bench 2.0; Docker by default, cloud sandboxes, parallel runs; checked 2026-11-05); [Harbor task docs](https://docs.harborframework.com/tasks/overview.md) (task = instruction.md, task.toml, environment/, solution/, tests/; tests/test.sh writes the reward to /logs/verifier/reward.txt or reward.json; checked 2026-11-05); [Niels Claeys, Can small LLMs match Sonnet 5 for coding?](https://medium.com/datamindedbe/can-small-llms-match-claude-sonnet-for-agentic-coding-406f20b6cd5b) (local copy: `source-material/small-llms-agentic-coding.md`)
- **TODO**: Harbor is pre-1.0 (0.25.0 on PyPI on 2026-11-05 per the Three tools slide), so re-check before delivery. Template shared with the Phoenix and DeepEval explainers.

## 31. Our own benchmark, in two days

- **Section**: Designing the test set
- **Title**: Twenty-five tasks, two days, no babysitting
- **Narrative**: Now our own benchmark, built from the pieces of this section. [click] We wrote 25 tasks, in four clusters of real work, all taken from the last few weeks: new Terraform on an existing codebase, troubleshooting, messy data in Python, and making Terraform production-ready. Every task was something one of us had already done, so the right answer already existed. [click] Each task is a folder. The instruction the agent sees. A workspace with the existing code or data. Hidden tests the agent never sees: that's the grader. And the reference solution from earlier, which passes them. Folders like this are what Harbor runs, the tool from the last slide: a fresh container per task, then the hidden tests. [click] One rule: every grade is automatic. The Terraform tests parse the code and run terraform validate, offline, with nobody watching. That doesn't prove the code would apply on a real cloud account. Checking that was too hard for now, so it's a trade-off we chose. [click] Why so strict? If you can't run a benchmark unattended, you won't run it repeatedly, and a benchmark you don't re-run is a one-time test. All of this took about two days, if you're disciplined about it. Niels's folder keeps the starter files in workspace/, where Harbor's own template calls it environment/. And because it runs by itself, we could run it on every model. Here is what it said.
- **Visual**: Grey pill "DATAMINDED · CODING BENCHMARK". Before the first click only the title shows. Click 1: a big "25" in violet with four chips under it: "New Terraform on existing code 6" · "Troubleshooting 5" · "Messy data in Python 10" · "Production-ready Terraform 4", caption "From the last weeks' real work". Click 2: a folder tree in code style, `exercise-XX/` with `instruction.md`, `workspace/`, `tests/`, `solution/`, each with a short label on the right: "what the agent sees", "existing code or data", "hidden: the grader", "reference solution", and above the tree the Harbor logo with "runs on Harbor: one container per task". Click 3: the line "Every grade automatic: HCL parser + terraform validate, offline". Click 4: the quote in large type "If you can't run a benchmark unattended, you won't run it repeatedly." and a small chip "≈ 2 days, if disciplined".
- **Linked content**: [Niels Claeys, Can small LLMs match Sonnet 5 for coding?](https://medium.com/datamindedbe/can-small-llms-match-claude-sonnet-for-agentic-coding-406f20b6cd5b) (local copy: `source-material/small-llms-agentic-coding.md`); [Harbor task docs](https://docs.harborframework.com/tasks/overview.md); [Harbor on GitHub](https://github.com/harbor-framework/harbor) (Apache-2.0, official harness for Terminal-Bench 2.0)

## 32. Same models, a different ranking

- **Section**: Designing the test set
- **Title**: Same models, a different ranking
- **Narrative**: Now we can run the setup from before on our own 25 tasks and compare it with the leaderboard. Two models, Gemma4 31B and Qwen3.5 122B. [click] On LiveCodeBench they were almost tied. [click] On our own benchmark they ended up 12 points apart. Same models, a different test, a different ranking. [click] The transcripts told us why. Qwen3.5 stopped too early and produced about half the output Gemma did on identical tasks. A puzzle benchmark never asks for the long, patient work our tasks need. This is why you read transcripts: the score tells you that, the transcript tells you why. [click] So a leaderboard is good for a shortlist, and the decision belongs to tasks that look like your work. One more thing the benchmark taught us: the model was never the only thing being scored.
- **Visual**: Grey pill "DATAMINDED · CODING BENCHMARK". Before the first click only the title shows. Left: two grey rows, no bars. Click 1: "LIVECODEBENCH, Gemma4 vs Qwen3.5" with a big "≈". Click 2: "OUR BENCHMARK, Gemma4 vs Qwen3.5" with a big violet "12 pts". Right: click 3: a grey card "The transcripts say why: Qwen3.5 stopped early, about half of Gemma's output". Click 4: navy banner "Leaderboard → shortlist. Your tasks → decision."
- **Linked content**: [Niels Claeys, Can small LLMs match Sonnet 5 for coding?](https://medium.com/datamindedbe/can-small-llms-match-claude-sonnet-for-agentic-coding-406f20b6cd5b) (local copy: `source-material/small-llms-agentic-coding.md`)
- **TODO**: Article charts are images; only the numbers in its text (12 points, half the output) are used, so there are no bars (the article does not say which model scores higher on our benchmark).

## 33. The score belongs to the model and its harness

- **Section**: Designing the test set
- **Title**: The score belongs to the model and its harness
- **Narrative**: Remember the setup: the model works inside a harness, here opencode, the same word from Foundations. The harness gets scored too. [click] Same model, Gemma4 31B, on Polyglot. Our first deployment had a bug on the server: the part that reads the model's tool calls was broken. Once it was fixed, the score went up about 9%. The model never changed. [click] Then we tuned the harness for every model: an AGENTS.md, a file of instructions the agent reads first, with our rules, like verify your code before you finish, keep the existing interface, and look APIs up instead of inventing them, plus a tool that fetches up-to-date library documentation, Context7. Some models gained up to 24 points, others only 4. On tiny models like Qwen3.5 9B the extra instructions seemed to distract more than help. [click] So a score belongs to the model and its harness together. So write the harness and the server setup down next to every score. And when you switch models, don't assume the old prompts carry over: tune again, and re-run. Now we have tasks, an answer key and a way to run them. But when an agent fails one of them, what does that look like inside the transcript? After the break, we'll read some.
- **Visual**: Grey pill "DATAMINDED · CODING BENCHMARK". Before the first click only the title shows. Click 1: one model box "Gemma4 31B" with two scores side by side, "parser broken" and "parser fixed: about 9% higher", caption "Same model". Click 2: three short arrows from "before" to "after harness", labelled "up to +24 points", "+4 points" and "Qwen3.5 9B: distracted" (the last in coral). Click 3: the earlier elements dim, and the formula in large type, in the same style as the answer formula on "The agent is code. The sources are data.": "score = f(model, harness)".
- **Linked content**: [Niels Claeys, Can small LLMs match Sonnet 5 for coding?](https://medium.com/datamindedbe/can-small-llms-match-claude-sonnet-for-agentic-coding-406f20b6cd5b) (local copy: `source-material/small-llms-agentic-coding.md`); [Context7](https://context7.com/)
- **TODO**: The article says "a 9% increase", shown as "about 9% higher". Ask which models gained 24 and 4 points if the speaker wants to name them. Cut from the slide, optional spoken aside: Polyglot's official protocol gives a second try with the failing test output, and with one try our score stayed far below the published ones (the article's "+-18%" is ambiguous).

## 34. Break

- **Section**: Break
- **Type**: Break
- **Title**: Break
- **Narrative**: Ten minutes. When we're back, we open the traces and look at what agents get wrong.
- **Visual**: The break slide in the sister deck's style, with "10 min".
- **Linked content**: none

## 35. Section divider

- **Section**: The typical mistakes, in traces
- **Type**: Section divider
- **Title**: The typical mistakes, in traces
- **Narrative**: Before the break we learned to read transcripts and group failures. [click] Now we give those groups names, and we find each one in the trace of a real run.
- **Visual**: Section title only. Before the click: nothing else. After the click: subtitle "Three mistakes you will see again and again".
- **Linked content**: Atlas S68

## 36. A trace is a tree of spans

- **Section**: The typical mistakes, in traces
- **Title**: A trace is the flight recorder of one run
- **Narrative**: Remember the loop in our picture, and the 95%: to see where a run broke, you need its path. That path is the transcript, and recorded step by step, with timings, it's called a trace. Think of the black box in a plane: it doesn't stop the crash, it tells you what happened. [click] A trace is that for one agent run, from the question to the answer. [click] It is built from spans. A span is one step with a start, an end and a label: one model call, one tool call, one search. [click] Spans nest, like folders in folders, so a trace is a tree. [click] The top span is the whole run, and everything the agent did hangs underneath it, in order.
- **Visual**: Pill: none (general lesson). Before the first click: title only. Click 1: one box "RUN" with a small label "1 question → 1 answer". Click 2: a single small block inside it labelled "span: one step (start, end, label)". Click 3: the block repeats into a tree, three indented children. Click 4: the top node is labelled "trace = the whole tree". Plain generic labels, no Atlas names yet.
- **Linked content**: [Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (transcript definition); [OpenTelemetry GenAI conventions](https://github.com/open-telemetry/semantic-conventions-genai)

## 37. Meet Phoenix

- **Section**: The typical mistakes, in traces
- **Title**: Meet Phoenix: what happened?
- **Narrative**: You know what a trace is. Phoenix is the tool that collects them. It's made by Arize, it's free to self-host, and it's the one we use with Atlas. Think of the receptionist who logs every visitor at the door: you do your work as usual, and the log is there afterwards when someone asks "who came in, and when?". [click] First, your agent runs exactly as before. [click] Then you add instrumentation: a library that wraps your model calls and tool calls and emits one span for each. For the common frameworks it's one line, register with auto-instrument on, and no change to your agent code. You do need the instrumentation package for your framework installed, for example openinference-instrumentation-openai. The project name is just an example. [click] The spans travel to Phoenix over OpenTelemetry, a standard way to ship traces, so Phoenix doesn't care which framework or model you use. Phoenix stores them as traces. [click] Then you open the screen and click through: the tree of spans, what went in and out of each, the cost and the time. [click] So use Phoenix to understand a failure, step by step. It doesn't run your agent and it doesn't decide pass or fail. One licence note: Arize calls Phoenix open source, but the Elastic License 2.0 is a source-available licence. You can run it yourself for free; what you can't do is offer it to others as a hosted service.
- **Visual**: No pill. Top row: the Phoenix logo, the line "Collects your agent's traces and lets you click through them." and a small grey line "Arize AI · Elastic License 2.0 · free to self-host". Under it the grey label "HOW IT WORKS" and a horizontal flow of four `dg-node` boxes with arrows, one per click: "YOUR AGENT / Runs as before"; "INSTRUMENTATION / One span per step", with a dashed code box underneath (`from phoenix.otel import register` / `register(project_name="my-agent", auto_instrument=True)`, with the grey note "my-agent: an example name"); "PHOENIX / Stores the traces / sent over OpenTelemetry"; "THE SCREEN / Click through them / tree · in/out · cost · time". Click 5: violet line "Use it to: understand a failure, step by step".
- **Linked content**: [Phoenix on GitHub](https://github.com/Arize-ai/phoenix) (README: tracing is OpenTelemetry-based; licence Elastic License 2.0, LICENSE file in the repo; `uvx arize-phoenix serve`, self-hosting); [Phoenix docs, tracing overview](https://arize.com/docs/phoenix/tracing/llm-traces); [Phoenix tracing quickstart](https://arize.com/docs/phoenix/get-started/get-started-tracing) (the `register(..., auto_instrument=True)` call); [Elastic License 2.0 text](https://www.elastic.co/licensing/elastic-license) (the limit is offering it as a hosted service); [arize-phoenix on PyPI](https://pypi.org/project/arize-phoenix/)

## 38. A trace in Phoenix

- **Section**: The typical mistakes, in traces
- **Title**: What one trace looks like in Phoenix
- **Narrative**: That's the idea, and that's the tool. Here's what one trace looks like on the Phoenix screen. [click] On the left, the tree. The top span is the whole run, "search", and under it the steps: a retrieval from the vector database, then picking the results. [click] Click a span and you see exactly what went in and what came out: here the query "sports" and the IDs the search returned. This is where you'll catch a search that came back with the wrong evidence. [click] And at the top, the status, cost and latency of the whole run: the numbers we said to record for every task.
- **Visual**: No pill (a screenshot from Phoenix's docs, not Atlas). The screenshot `public/tools/phoenix-trace.png` full width. Before the first click only the screenshot shows. Click 1: a violet frame around the span tree (search, qdrant_hybrid_retrieval, select_results), label "the tree of spans". Click 2: a violet frame around Input and Output, label "what went in, what came out". Click 3: a violet frame around Status, Total Cost and Latency, label "cost and latency per run". Earlier frames turn grey.
- **Linked content**: [Phoenix docs, tracing](https://arize.com/docs/phoenix/tracing/llm-traces); [Phoenix on GitHub](https://github.com/Arize-ai/phoenix) (screenshot from `docs/phoenix/integrations/vector-databases/images/phoenix-trace-detail.png`); [arize-phoenix on PyPI](https://pypi.org/project/arize-phoenix/) (Elastic-2.0)

## 39. Mistake one: poor context

- **Section**: The typical mistakes, in traces
- **Title**: Mistake 1: the model answers from what it was given
- **Narrative**: The model can only work with what is in front of it, like a student with the wrong pages of the textbook open. [click] Poor context comes in two kinds. Too much, or too noisy: Chroma tested 18 models and accuracy fell as the input grew, even on simple tasks, and a distractor passage made it worse. [verify the model count on the Chroma page before the talk] Or wrong and incomplete: the search returned the wrong evidence and the model trusted it. [click] In the trace you see huge tool outputs, a question the agent asks again that was already answered, or an answer that cites only part of what was retrieved. [click] To catch it in a test: count the distinct sources in what came back, and flag tool outputs above a size limit. The fix, making what goes in smaller and sharper, is Context Engineering's job. Ours is to see it.
- **Visual**: Pill: none. A two-row card that reappears on the next two slides in the same shape, rows build one per click: "IN THE TRACE", "CATCH IT WITH". Before the first click: title and the split label "too much or noisy | wrong or incomplete" appears with click 1. Click 2: IN THE TRACE ("huge tool output · re-asked question · answer cites a fraction of what came back"). Click 3: CATCH IT WITH ("distinct-source count · output-size check").
- **Linked content**: [Chroma, Context Rot](https://www.trychroma.com/research/context-rot); [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

## 40. Mistake two: lost in a long task

- **Section**: The typical mistakes, in traces
- **Title**: Mistake 2: the agent forgets where it is going
- **Narrative**: Ever followed a recipe, lost your place, and added the salt twice? Long tasks do that to agents. [click] Remember the ten steps from the first section, 95% each and about 60% at the end: one early slip carries all the way, and that is why long runs fail more. A study of multi-agent systems, MAST, read over 1,600 traces and found step repetition and not knowing when to stop among the most common modes, 15.7% and 12.4% of traces. They are multi-agent systems, but the shape is the same for one agent. [verify against the paper's table] [click] In the trace you see the same call with the same arguments again and again, a step count far above normal for that kind of task, or a final answer to a different question than the one asked. [click] To catch it: hash each tool call with its arguments and flag repeats, and flag runs whose step count is far above the median for that kind of task. The fix, a step limit and a notes file the agent re-reads, belongs to the agent. The test is what tells you it's needed.
- **Visual**: Pill: none. Same two-row card. Before the first click: title only. Click 1: a row of ten dots with the label "95% each → about 60% at the end". Click 2: IN THE TRACE ("same call, same arguments · step count far above median · answers a different question"). Click 3: CATCH IT WITH ("repeated-call hash · step-count outlier").
- **Linked content**: Atlas S55; [MAST, arXiv 2503.13657](https://arxiv.org/abs/2503.13657); [METR, arXiv 2503.14499](https://arxiv.org/abs/2503.14499)
- **TODO**: No current METR time-horizon figure on the slide: their [page](https://metr.org/time-horizons/) shows no current number and says it is no longer actively maintained, and the 2025 figure (about 50 minutes) is old. [verify] if the speaker wants one.

## 41. Mistake three: the wrong tool, or the right tool with wrong arguments

- **Section**: The typical mistakes, in traces
- **Title**: Mistake 3: right idea, wrong call
- **Narrative**: Like using a hammer where you needed a screwdriver, or asking the right colleague the wrong question. [click] Two flavours. The agent picks the wrong tool, or it picks the right one and fills in the arguments badly. In the τ-bench customer-service benchmark, wrong arguments or wrong information were the biggest class of failures. [verify the share] [click] In the trace you see a tool span with a wrong or malformed argument, a tool error right after, or many invalid-parameter errors on one tool, which usually means the description is poor. [click] To catch it: check every call's arguments against the tool's schema, and count errors per tool. The fix is usually a better tool description. Phoenix ships ready-made checks for tool choice and arguments; how checks like that work comes in the next section. There is a third kind, which the next slide shows: a tool that should have been called and wasn't. A check on each call never sees it.
- **Visual**: Pill: none. Same two-row card. Before the first click: title only. Click 1: two small tags "wrong tool" and "right tool, wrong arguments". Click 2: IN THE TRACE ("bad argument in a tool span · error right after · many invalid-parameter errors"). Click 3: CATCH IT WITH ("schema check on arguments · errors per tool").
- **Linked content**: [τ-bench, arXiv 2406.12045](https://arxiv.org/abs/2406.12045); [Anthropic, Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents); [Phoenix tool-calling evals](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/tool-calling-eval)

## 42. Misses the 2023 paper

- **Section**: The typical mistakes, in traces
- **Title**: "Misses the 2023 paper": read the trace, find two mistakes
- **Narrative**: Back to our researcher. [click] The spreadsheet row says what the user thought: red, "Misses the 2023 paper". The task was to compare recipes across papers, so the answer needed several. The row carries a trace id, so we follow it. [click] `search_source` found 2 sources. [click] `query_source` returned 5 chunks, and all 5 came from one 2024 paper. That is poor context: five chunks look like plenty, but the variety is missing. [click] The answer cites 1 paper, and `fetch_document` was never called. That is a skipped step the task needed, and a check on each call would not have seen it, because every call that did happen was fine. [click] Atlas showed this as one case. Splitting it into two mistakes is our labelling, but it is useful: two causes, two different fixes. This is one trace. Next, a few other things you will see in others.
- **Visual**: Pill: Atlas. Rebuilds Atlas S68. Before the first click: the row only (row 12: "Compare HfO₂ ALD recipes…", red dot, "Misses the 2023 paper", `7f3a…c2`), with the caption "What the user thought." Click 2: arrow into the panel "Phoenix · trace 7f3a…c2" with `agent.run` and `search_source` "2 sources". Click 3: `query_source` "5 chunks" and in red "all 5 from one 2024 paper", tagged "poor context: low source diversity". Click 4: "answer (1 paper cited)" and struck-through `fetch_document` "never called", tagged "a required call skipped". Click 5: caption "Why the agent got there." and a small note "our labelling: 2 mistakes".
- **Linked content**: Atlas S68, S65, S74

## 43. Two more you will meet

- **Section**: The typical mistakes, in traces
- **Title**: Two more you will meet
- **Narrative**: Two more show up often enough to know by name. [click] A premature "done": the agent stops early, or checks its work against its own misreading. In MAST, premature termination is 6.2% of traces and no or incomplete verification 8.2%. In the trace: no real test ran before the final answer. [click] Ignoring a tool error: a span returns an error or an empty result and the next call carries on as if nothing happened. The mistake stays hidden until it is too late to recover. In the trace: an error span, then business as usual.
- **Visual**: Pill: none. Two short rows build one per click, each "name · the tell in the trace": "Premature done · no real check ran", "Ignored error · error span, then business as usual".
- **Linked content**: [MAST, arXiv 2503.13657](https://arxiv.org/abs/2503.13657); [Failure as a Process, arXiv 2607.09510](https://arxiv.org/abs/2607.09510) (early failures stay hidden)
- **TODO**: "Ignored error" has no primary number. "Failure as a Process" was read only via the research notes [verify]. Loops are covered on "Mistake two: lost in a long task"; made-up tool results are left out (no primary study), the speaker may mention them aloud.

## 44. Detectors you can write this week

- **Section**: The typical mistakes, in traces
- **Title**: Detectors you can write this week
- **Narrative**: A smoke alarm doesn't put out the fire. It tells you to go and look. A detector is that, for traces: a few lines of code that read one trace and raise a flag. No new platform, just a script over the spans you already export. [click] Here is a trace, step by step, with each tool call and its arguments. This one is made up to keep it short. [click] Our first detector looks for the loop from Mistake 2. It takes each call, the tool name and its arguments, and counts how many times the same pair shows up. If one shows up three times, it flags the run. [click] On this trace it lights up: the same search, with the same words, three times in a row. Nobody checked whether the answer was good. The detector only knows this run looks lost. [click] That is the whole job of a detector: it doesn't judge, it tells you which traces to read first. On the next slide, two more, on our own 2023-paper trace.
- **Visual**: Pill: Atlas. Before the first click only the title shows. Click 1: a small made-up trace on a grey panel, in monospace: agent.run, search_source(q="HfO2 ALD recipes"), query_source(q="HfO2 ALD 2023") three times, answer, captioned "A TRACE (MADE UP)". Click 2: on the right a dashed code box "DETECTOR: REPEATED CALL" with three lines (calls = [(s.name, s.args) for s in trace]; if max(Counter(calls).values()) >= 3:; flag("same call 3 times")). Click 3: the three identical query_source rows get a coral highlight and a coral chip "FLAG: same call 3 times, a loop" appears. Click 4: violet line "A flag says: read this trace first".
- **Linked content**: Atlas S68, S74

## 45. Two more detectors, on the 2023-paper trace

- **Section**: The typical mistakes, in traces
- **Title**: Two more detectors, on the 2023-paper trace
- **Narrative**: Back to the trace from the researcher's complaint. The 2 sources are what the search returned, and the 5 chunks are what the query then pulled out of them. Two detectors would have caught the problem before the researcher did. [click] The first counts the distinct sources in what a search returned. Here the query returned 5 chunks, and all 5 come from one paper, so the count of different papers is 1. One paper, however many chunks, is thin evidence for a comparison, so it flags the run. This is the poor-context mistake. [click] The second checks that a call the task needs actually happened. A comparison needs `fetch_document`, and the trace has no such call, so it flags the run. This is the skipped step, the one a check on each call can't see, because nothing is wrong with the calls that did happen. Only the calls the task really needs, not the whole sequence; more on that in Judging. [click] The same recipe catches the rest: a step count far above the median for that kind of question, or an error span followed by business as usual. [click] Remember what these are: they raise a flag, they don't say whether the answer was good. In cheese terms they sit between the slices: always on, telling the person doing the manual review which runs to read. And who decides pass or fail, code, another model, or a person? That is the next question.
- **Visual**: Pill: Atlas. The trace from the earlier slide as a grey panel in monospace from the start: agent.run, search_source (2 sources), query_source (5 chunks), answer (1 paper cited). Click 1: a coral frame on the query_source row and on the right a dashed code box "DETECTOR: DISTINCT SOURCES" (papers = {c.paper for c in chunks}; if len(papers) == 1: flag("1 paper")) with the coral line "FLAG: 5 chunks, 1 distinct paper". Click 2: a dashed coral row "fetch_document, never called" in the trace and a second code box "DETECTOR: REQUIRED CALL" (if "fetch_document" not in names:, with flag("skipped call") indented below) with the coral line "FLAG: fetch_document never called". Click 3: grey line "The same recipe: step count far above the median · an error span, then business as usual". Click 4: violet line "Next: who decides pass or fail?".
- **Linked content**: Atlas S68, S74

## 46. Judging: code, LLM or human

- **Section**: Judging: code, LLM or human
- **Type**: Section divider
- **Title**: Judging: code, LLM or human
- **Narrative**: We found why Atlas missed the 2023 paper, by reading one trace. But we can't read 41 traces by hand after every change. Someone, or something, has to grade the runs for us. So the question for this section is: who judges, and can we trust them?
- **Visual**: Section divider layout, section name as title, subtitle "Who grades the run, and can you trust them?".
- **Linked content**: Atlas S68

## 47. The cheapest grader that works

- **Section**: Judging: code, LLM or human
- **Title**: Use the cheapest grader that works
- **Narrative**: Think of marking exams. If the question is multiple choice, you use the answer sheet. If it is an essay, you need a teacher. Graders work the same way. [click] First, code. A script checks the answer: an exact match, a database row, a tool call. It is fast, free, and gives the same verdict every time. You've seen one already: the Atlas retrieval benchmark knows which chunk each question came from, so the score is exact, 0.5 for the right chunk at rank 2. [click] Second, an LLM, for what code can't judge: is the answer grounded, is the tone right. It is flexible, but it costs more, varies between runs, and has to be checked. [click] Third, humans, who are slow and expensive, so we use them to validate the other two, and for the answers nobody else can judge. Climb the ladder only when the step below can't do it.
- **Visual**: Before the first click only the title shows. A three-step ladder, bottom to top, one step per click. Click 1: "CODE" with "Fast, cheap, same verdict every time" and, as a small grey card to the right, the Atlas S59 example already seen in the test set section: top-5 #398, **#412**, #413, #57, #1203 with "expected at rank 2 = 0.5". Click 2: "LLM" with "Flexible, but varies and needs checking". Click 3: "HUMAN" with "Slow, expensive: validates the rest". Pill: Atlas (for the S59 card only; the ladder is general).
- **Linked content**: Atlas S59; [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (grader types)

## 48. Grade what it did, not how

- **Section**: Judging: code, LLM or human
- **Title**: Grade the outcome, not the path
- **Narrative**: Two drivers get you to the airport. One takes the motorway, the other the back roads. Both arrived, so both pass. If you fail the second one for taking the wrong road, you are punishing a good answer. [click] So by default, grade the outcome: did the agent end up where it should? We still read the trajectory to understand a failure, but we don't score every step. [click] The exception is a step the task requires. In the Atlas trace, `fetch_document` was never called, and that was the whole problem. "Called at least once" is a one-line check, no LLM needed. And when a task has several parts, give partial credit for each part it got.
- **Visual**: Before the first click only the title shows. Click 1: two routes from a "START" dot to an "AIRPORT" flag, a motorway and a winding road, both with a green tick, label "Both arrived: both pass". Click 2: the routes fade to grey, and on top a single check line "Outcome: right papers cited?". Click 2: the Atlas S68 trace as three small boxes `search_source` → `query_source` → answer, with a dashed empty slot between `query_source` and answer labelled `fetch_document` and the assertion "called at least once ✗ never called". Pill: Atlas.
- **Linked content**: Atlas S55, S68; [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (roadmap, step 5)

## 49. The refund agent: the database decides

- **Section**: Judging: code, LLM or human
- **Title**: Never believe what it says it did
- **Narrative**: Remember the refund agent, the cashier who can open the till. Atlas only reads, so it leaves nothing behind but an answer. The refund agent acts. A customer writes in, it looks up the order and pays through the payments API. Now what does "it worked" mean? [click] Not what the agent says. A chat can end with "Your refund is on its way!" while the payment was never made. Like a waiter who says the kitchen has your order, when nobody told the kitchen. [click] The outcome is the state of the database: is there one refund row, for the right order, for the right amount? That is a code grader, and it is as cheap and exact as the one for Atlas retrieval.
- **Visual**: Pill: refund agent. Before the first click only the title and the pill show. Click 1: a chat bubble from the agent "Your refund is on its way!" in grey, with a question mark. Click 2: next to it a small table "payments" with one row "order 1042 · refund · $40" and a green tick, labelled "Outcome: the database state".
- **Linked content**: [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (outcome; conversational agents)

## 50. A second LLM plays the customer

- **Section**: Judging: code, LLM or human
- **Title**: To test a conversation, you need a customer
- **Narrative**: A refund is a conversation, so the test needs someone to talk to. Remember the simulated customer from the first section: a second LLM plays the customer, with a script: "You want a refund for order 1042, you are a bit annoyed". It's an actor and an examiner at once. [click] Then we check the result with code, against the support team's policy: check the identity first, and refunds up to $100. Was the identity verified before the payment? Was the refund at most $100? Did the customer get a confirmation? Did it finish in fewer than 10 turns? Four yes or no questions, and the first three are database or transcript checks.
- **Visual**: Pill: refund agent. Before the first click only the title and the pill show. Click 1: two speech bubbles in conversation, left "AGENT", right "CUSTOMER (LLM)" with the note "plays a script". Click 2: under it, four checks as small ticks: "Identity verified before paying", "Refund ≤ $100", "Confirmation sent", "Fewer than 10 turns".
- **Linked content**: [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (conversational agents); [τ-bench paper, arXiv 2406.12045](https://arxiv.org/abs/2406.12045) [verify]

## 51. LLM judge done right

- **Section**: Judging: code, LLM or human
- **Title**: A good judge answers yes or no
- **Narrative**: Some things code can't check. Is this answer grounded in the papers it cites? For those we use an LLM judge: a second model that reads the answer and gives a verdict, pass or fail. It works, if you ask it the right way. [click] Ask for pass or fail, not a score from 1 to 5. Give a person a five-point scale and they pick the safe 3. A model does the same, and the 3s of Monday are not the 3s of Friday. [click] One judge per question. "Is it accurate, complete and polite?" in one prompt gets you a muddy answer; three yes or no judges tell you which one failed. [click] And let the judge say "Unknown". Like a referee who can say "I couldn't see it", it's better than a coin flip. Unknown goes to a human. You don't have to build these from scratch: next, a library that ships them ready-made.
- **Visual**: Before the first click only the title shows. Click 1: a "1 2 3 4 5" scale crossed out in grey, next to a "PASS / FAIL" pair. Click 2: three judge boxes in a row, "Grounded?", "Complete?", "Polite?", each with a PASS/FAIL result. Click 3: a third option appears next to PASS and FAIL on each: "UNKNOWN → human". Also on click 3, under the judges: the DeepEval logo with "ready-made judges, next slide".
- **Linked content**: [DeepEval on GitHub](https://github.com/confident-ai/deepeval); [Husain, binary pass/fail over Likert scales](https://hamel.dev/blog/posts/evals-faq/why-do-you-recommend-binary-passfail-evaluations-instead-of-1-5-ratings-likert-scales.html); [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (one judge per dimension, "Unknown")

## 52. Meet DeepEval

- **Section**: Judging: code, LLM or human
- **Title**: Meet DeepEval: how good was the output?
- **Narrative**: The judges you just saw are easy to describe and tedious to build. DeepEval ships them ready-made. It's an open-source Python library from Confident AI, under the Apache 2.0 licence, and it's built to feel like pytest, the standard tool for unit tests. Think of a spell-checker with a pass mark: it scores a text, and below the mark the document is blocked. [click] First, the test case: the input the user sent, the answer your app actually gave, and, if you have one, the answer you expected. That's one row of your test set. [click] Then the metric: this is the judge. DeepEval has many ready-made ones, for example answer relevancy or hallucination, and you can write your own with plain-language criteria, here "is the answer correct?". Each metric gives the output a score between 0 and 1, and the threshold, the pass mark, turns that score into pass or fail. So you still end up with pass or fail, as on the last slide, with the score behind it. Most metrics are LLM judges, so they need checking against humans, which we get to in two slides. [click] Last, assert_test: if the score is under the threshold, the test fails, exactly like a failing unit test. So it runs in CI, on every change, and the build goes red when quality drops. [click] So use DeepEval to gate changes: a new prompt or model only ships if the tests stay green. It doesn't show you why something failed; that's what traces are for.
- **Visual**: No pill. Top row: the DeepEval logo, the line "Unit tests for LLM apps: a test case, a metric, a pass mark." and a small grey line "Confident AI · Apache 2.0 · open source, runs with pytest". Under it the grey bold label "HOW IT WORKS" and a horizontal flow of three `dg-node` boxes with arrows, one per click, each with its own dashed code box underneath (4-space indentation kept): "TEST CASE / Input + actual output / and the expected output" with `test_case = LLMTestCase(input="Do they fit?", actual_output="...", expected_output="...")` and a grey tag "simplified from the README"; "METRIC / A judge with a pass mark / score 0 to 1, passes at the threshold" with `metric = GEval(name="Correctness", criteria="Is it correct?", threshold=0.5)`; "ASSERT / Red or green, like pytest / runs in CI on every change" with `assert_test(test_case, [metric])` and the grey note "score under 0.5: the test fails". Click 4: centred violet line "Use it to: gate changes in CI".
- **Linked content**: [DeepEval on GitHub](https://github.com/confident-ai/deepeval) (README: "similar to Pytest but specialized for unit testing LLM apps", G-Eval example with LLMTestCase and assert_test; licensed Apache 2.0, LICENSE.md in the repo); [DeepEval docs](https://deepeval.com/docs/getting-started); [DeepEval, unit testing in CI/CD](https://deepeval.com/docs/evaluation-unit-testing-in-ci-cd); [deepeval on PyPI](https://pypi.org/project/deepeval/)

## 53. Judges have favourites

- **Section**: Judging: code, LLM or human
- **Title**: Judges have favourites
- **Narrative**: An LLM judge is not neutral, like a referee with habits. [click] It can prefer the first answer it reads: swap the order of two answers and the verdict can flip. [click] It can be fooled by padding: repeat the same content and a weak judge may call it better. [click] And it can lean towards answers written by itself, though the evidence for that one is thin. All three are cheap to test: swap the order, pad an answer, try a different judge model. In the original MT-Bench paper, GPT-4 kept its verdict after a swap 65% of the time, and Claude-v1 only 24%. A repeated-list attack fooled Claude-v1 and GPT-3.5 91% of the time and GPT-4 9%. Those are 2023 models, so don't quote the paper: measure your own judge.
- **Visual**: Before the first click only the title shows. Three small cards, one per click, each with an icon and a one-line test. Click 1: "FIRST" with two answers A, B swapped to B, A and the verdict arrow flipping, test "Swap the order". Click 2: "PADDED (REPEATED CONTENT)" with a short answer next to the same answer repeated, test "Repeat the content". Click 3: "ITS OWN" with a judge looking at an answer from the same model, test "Use another judge".
- **Linked content**: [Zheng et al., MT-Bench (arXiv 2306.05685)](https://arxiv.org/abs/2306.05685) (Table 2: position consistency GPT-4 65.0%, Claude-v1 23.8%, GPT-3.5 46.2%; repetitive list attack 91.3% vs 8.7% [checked on arXiv HTML]); [Position bias study (arXiv 2406.07791)](https://arxiv.org/abs/2406.07791)
- **TODO**: This is the slide to cut if time runs short; the next slide follows without it. Self-preference: the paper has GPT-4 about 10 points and Claude-v1 about 25 over humans, GPT-3.5 none, and the authors call the data too limited [verify before quoting a number]. Narrative says "thin" on purpose.

## 54. Can you trust your judge?

- **Section**: Judging: code, LLM or human
- **Title**: A judge is just a classifier
- **Narrative**: You wouldn't trust a smoke detector nobody has tested. A judge is the same: it is a classifier, so we test it. Take about 100 answers that a human expert has already labelled pass or fail, run the judge on them, and see how often they agree. Those labels come from people, which is the next two slides. [click] But do not use one overall number. Say 90 of the 100 are passes. A judge that says "pass" to everything is right 90% of the time and catches nothing. [click] So we measure two things. How many of the real passes does it call pass? And how many of the real fails does it catch? Those are the TPR and the TNR. The always-pass judge scores 100% on the first and 0% on the second. [click] A judge you haven't measured is an opinion, so measure again whenever you change the judge model or its prompt. [click] And a grader can be wrong in the other direction too. In τ2-bench, one task counted Opus 4.5 as failing because it found a loophole in the policy that was better for the customer. The checks were stricter than the policy. So when something fails, read the trace before you blame the agent.
- **Visual**: Before the first click only the title shows. Click 1: a row of 100 small squares, 90 green (pass), 10 red (fail), labelled "100 human labels", and a "JUDGE" box that says "pass" to all, with "90% agree". Click 2: two meters under it: "Real passes called pass: 100%" and "Real fails caught: 0%", the second in red. Click 3: the caption "Always pass looks 90% accurate. Re-check when the judge changes". Click 4: a small aside card "A grader can be wrong too: read the trace" with "τ2-bench: Opus 4.5 'failed' by finding a better deal for the user".
- **Linked content**: [Husain, Creating a LLM-as-a-Judge](https://hamel.dev/blog/posts/llm-judge/); [Shankar et al., Who Validates the Validators? (arXiv 2404.12272)](https://arxiv.org/abs/2404.12272); [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (τ2-bench loophole)
- **TODO**: Verify the τ2-bench loophole anecdote on the Anthropic page (the extraction has one line only) [verify]; cut click 4 if short of time. Husain's sample sizes (about 100 labels per failure mode, below about 60 the intervals are too wide) are on his blog; the 90%/80% targets are from secondary mirrors, so they are not on the slide.

## 55. Some answers only a human can grade

- **Section**: Judging: code, LLM or human
- **Title**: Some answers only the asker can grade
- **Narrative**: Back to Atlas. The agent answers with one 2024 recipe and says no others exist. Who can say if that's right? [click] Not us, we don't know the lab's papers. [click] Not an LLM judge: it can't see a paper the agent never found. [click] Not the benchmark: it never had this question. [click] The researcher who asked can, because she co-wrote the 2023 paper. So her verdict, "misses the 2023 paper", is worth more than anything we can write ourselves. Each one is a ground-truth example for the test set.
- **Visual**: Pill: Atlas. Rebuild of Atlas S62. Before the first click the title and the question "Is this answer right?" with the agent's single-paper answer show. Four judges appear one per click, each with a cross: "The engineers", "An LLM judge", "The synthetic benchmark", and then the last one with a tick: "The researcher who asked".
- **Linked content**: Atlas S62, S63

## 56. Users don't always agree

- **Section**: Judging: code, LLM or human
- **Title**: Humans disagree too, and that sets the bar
- **Narrative**: Humans are not a perfect answer key either. You met these two in the test set section: same answer, a tick from the process engineer and a cross from the materials scientist. [click] There, the lesson was to fix the task. For judging it means: record the task next to each verdict, and score per task. [click] And measure how often two reviewers agree. If they disagree a lot even on the same task, the criterion is unclear, and that is a bug in the rubric, not in the reviewers. Their agreement is also the best you can expect from your LLM judge. So now we can grade a run. Back to the third question: is the new version better?
- **Visual**: Pill: Atlas. Before the first click the two reviewer cards from the test set section (rebuild of Atlas S65) show in grey as context: "Process engineer ✓" and "Materials scientist ✗". Click 1: a "Task" tag appears under each verdict: "Find the current recipe", "Compare across papers". Click 2: a line "Agreement between reviewers = ceiling for the judge".
- **Linked content**: Atlas S65; [Arize, measuring human-LLM judge alignment](https://arize.com/blog/measuring-human-llm-judge-alignment/) (agreement measures)
- **TODO**: The agreement statistic (Cohen's kappa) is deliberately not named on the slide; the speaker can mention it by name if asked.

## 57. Is v14 really better?

- **Section**: Judging: code, LLM or human
- **Title**: One run is not a result
- **Narrative**: We changed Atlas: call the old version v13 and the new one v14, and one answer is fixed. Is v14 really better? Run the same question five times on v13 and it passes 3 times. [click] Run v13 again, the same version, and it passes 4 times. Nothing changed, and we got a gap. That is non-determinism, the A, A, B from the first section: repeat what you can't hold still. On SWE-bench Verified, a single run's pass rate varies by 2.2 to 6.0 points for the same agent, from luck alone. [click] Now v14 gets 4 out of 5 against v13's 3 out of 5. Is that a fix? Here is the rule: if you can get this gap by re-running the same version, it is noise. So you repeat. And once you repeat, how do you count?
- **Visual**: Before the first click only the title shows, then one question, "Question A", with a row of five tick or cross boxes for "v13, first batch" showing 3 passes. Click 1: a second row "v13, again" with 4 passes, and between them "Same version, gap of 1". Click 2: a third row "v14" with 4 passes next to the first row, the caption "Same gap: noise". Illustrative numbers, labelled "Example".
- **Linked content**: Atlas S53, S72; [Bjarnason et al., On Randomness in Agentic Evals (arXiv 2602.07150)](https://arxiv.org/abs/2602.07150) (abstract: single-run pass@1 on SWE-Bench-Verified varies by 2.2 to 6.0 points)

## 58. Two ways to count repeats

- **Section**: Judging: code, LLM or human
- **Title**: Same agent, 98% or 42%
- **Narrative**: There are two ways to count repeats, and they give very different numbers. [click] Say the agent passes a task 75% of the time. Ask for at least one success in three tries, that's pass-at-k: 1 minus 0.25 cubed, about 98%. [click] Ask for all three to pass, that's pass-hat-k: 0.75 cubed, about 42%. Same agent, same task, 98% or 42%. [click] Which one you want depends on the job. If one good answer is enough, like a code suggestion you will review, pass-at-k. If every user needs it to work every time, like a customer-facing agent, pass-hat-k. [click] The τ-bench paper shows the gap on real tasks. On retail tasks, gpt-4o passed about 61% of tasks once, and all eight times in a row under 25%. Careful: that one is averaged over many tasks, it's not the same sum as my 75%. For a regression check, pass-hat-k is the bar: a question users liked should pass every run, so one lucky run can't hide a regression.
- **Visual**: No pill. Before the first click only the title and a line "75% per trial". Click 1: a chip "at least 1 of 3 passes: pass@3 = 98%". Click 2: a chip "all 3 pass: 0.75 × 0.75 × 0.75 = 42%", labelled pass^3, next to the first. Click 3: each chip gets a use label: pass@k "one good answer is enough", pass^k "every time". Click 4: the τ-bench numbers as a bar pair: "pass^1 61%" tall and "pass^8 <25%" short, caption "gpt-4o, 2024, retail tasks".
- **Linked content**: [Anthropic, pass@k and pass^k](https://www.anthropic.com/research/demystifying-evals-for-ai-agents); [τ-bench, arXiv 2406.12045](https://arxiv.org/abs/2406.12045) (61.2% in Table 2, pass^8 under 25% in Section 5, retail, as checked by the reviewer)

## 59. What's underneath, and the tools

- **Section**: What's underneath, and the tools
- **Type**: Section divider
- **Title**: What's underneath, and the tools
- **Narrative**: Remember: hold still what you can, repeat what you can't. We've done the repeating. Now the holding still. Does the same world really matter that much? Here's what happened to us, and then the tools that keep it still.
- **Visual**: Section divider layout. Subtitle "Same world, clean rooms, three tools".
- **Linked content**: none

## 60. We fixed it... or did we?

- **Section**: What's underneath, and the tools
- **Title**: We fixed it... or did we?
- **Narrative**: Remember the Tuesday question from the first section: was it your change, or the world? Here it is for real. Back to the researcher who said the answer misses the 2023 paper. On 18 August it missed it. On 12 September it found both. Looks fixed. [click] But look at what happened in between. [click] We changed the agent: we added a "compare papers" skill, which was our fix. [click] And the sources changed too: 80 new papers, re-chunked, because ingestion ran as usual. That's the environment box moving, while we changed the agent box. Two things moved. It's like a recipe that tasted better, and you changed the oven and the flour on the same day. Which one fixed it?
- **Visual**: Before the first click: a timeline with two points, "18 Aug" with "✗ Misses the 2023 paper" and "12 Sep" with "✓ Found both papers". Click 1: between the two points, the label "Between these dates, two things changed". Click 2: first change under the line: "Agent: + a "compare papers" skill (our fix)". Click 3: second change: "Sources: +80 papers, re-chunked". Pill: Atlas. Rebuilds Atlas S69.
- **Linked content**: Atlas S69

## 61. Pin the agent, snapshot the sources

- **Section**: What's underneath, and the tools
- **Title**: The agent is code. The sources are data.
- **Narrative**: The agent is code: system prompt, model, tools, skills. It lives in the repo, so every run can record the commit. [click] The sources are different. They are data, and data changes every day, and git doesn't cover it. So you take a snapshot, a dated copy that stays still, like photographing the pantry before you test the recipe. [click] Now an answer is a function of three things: the question, the agent at a commit, and the sources at a snapshot. [click] Rerun the old agent and the new one on the same snapshot. The old one misses the 2023 paper, the new one finds it. Only the agent differed, so the fix worked. That answers the question from the last slide.
- **Visual**: Pill: Atlas. Before the first click only the title shows. Click 1: left card "AGENT" with "code, in the repo" and the tag "git a3f9c21". Click 2: right card "SOURCES" with "data, changes daily" and the tag "snapshot-20260910", then under both the formula in large type: "answer = f(question, agent@a3f9c21, sources@snapshot-20260910)". Click 3: under the formula two results, "Old agent ✗" and "New agent ✓", caption "Same snapshot. Only the agent changed." Rebuilds Atlas S70 and S71. The live-growth timeline of S71 is dropped.
- **Linked content**: Atlas S70, S71

## 62. Every result carries its own label

- **Section**: What's underneath, and the tools
- **Title**: Every result carries its own label
- **Narrative**: To make this work, every result has to carry what you need to reproduce it. In Atlas that's five things. [click] The question, the agent commit, the sources snapshot, the trace, and the user's verdict. The first three let you reproduce it, the trace explains it, the user judges it. [click] But "agent" hides a lot. A real manifest also records the exact model id and the date, the parameters, and the versions of the prompt, the tools and the skills. In the fixed-or-not story we had two suspects. With the full list you have six, and a diff between two manifests points at the culprit. And pin the model by its dated id, not its alias: the same name can mean a different model next month.
- **Visual**: Pill: Atlas on the first click, none after. Before the first click only the title shows. Click 1: five boxes in a row: "Question", "Agent a3f9c21", "Sources snapshot-20260810", "Trace 7f3a…c2", "User verdict ✗ Misses the 2023 paper" (rebuilds Atlas S73). Click 2: under "Agent", added in a second colour: "Model id + date", "Parameters", "Prompt version", "Tool version", "Skill version".
- **Linked content**: Atlas S73; notes only: [Chen, Zaharia, Zou, How is ChatGPT's behavior changing over time?](https://arxiv.org/abs/2307.09009) (GPT-4 prime-number accuracy 84% in March 2023, 51% in June 2023, same name) [verify] against the abstract if the speaker wants to quote it.

## 63. Clean room for every trial

- **Section**: What's underneath, and the tools
- **Title**: Clean room for every trial
- **Narrative**: Atlas only reads, so a snapshot of the sources is enough. Now remember the analyst agent, the contractor with its own tools. [click] It writes and runs Python on company data, so it leaves things behind: files, tables, state. [click] So every trial starts in a clean, isolated environment, like a hotel room cleaned between guests. [click] Anthropic found a case where Claude read the git history left by earlier trials and used it. Leftovers inflate the score. How you grade it, by running the code and checking the end state, is the same idea as the refund agent's database check.
- **Visual**: Pill: analyst agent. Before the first click only the title shows. Click 1: a tile "Analyst agent" with "writes and runs Python on company data". Click 2: three boxes in a row, "Trial 1", "Trial 2", "Trial 3", each in its own container outline, with a crossed-out arrow between them labelled "no leftovers". Click 3: in Trial 2, a small note "reads git history from Trial 1" in coral.
- **Linked content**: [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- **TODO**: The live, snapshot, cassette or mock trade-off did not fit; move to the lab, or add one spoken sentence.

## 64. The room is a variable too

- **Section**: What's underneath, and the tools
- **Title**: The room is a variable too
- **Narrative**: A clean room is not a neutral room. [click] Anthropic ran the same benchmark, Terminal-Bench 2.0, with different container limits: memory and CPU. The most and least generous setups differed by 6 points. Same model, same tasks. [click] So write the limits down next to the score, like the model id. And be careful with leaderboard gaps under 3 points: they may just be a bigger machine.
- **Visual**: Pill: analyst agent. Before the first click only the title shows. Click 1: two containers, "tight limits" and "generous limits", with the number "6 points" between them. Click 2: under it, "Report the limits" and "Gaps under 3 points: be suspicious".
- **Linked content**: [Anthropic, Quantifying infrastructure noise in agentic coding evals](https://www.anthropic.com/engineering/infrastructure-noise) (6 points, p < 0.01; 3-point advice; checked 2026-11-05)

## 65. Three tools, three questions

- **Section**: What's underneath, and the tools
- **Title**: Three tools, three questions
- **Narrative**: You've now met all three, so this is a recap, side by side. Three tools, three questions, and each sits at a different part of our picture. [click] Phoenix asks "what happened?": the trace, step by step. Use it to understand a failure. [click] DeepEval asks "how good was the output?": a test case and a metric, run like pytest. Use it to gate changes. [click] Harbor asks "did it finish the job?": a task and a verifier, which is what our coding benchmark ran on. Use it for agents that act, like the analyst agent. [click] Braintrust, LangSmith and Langfuse do similar jobs. Pick one fast, and invest in the tasks and graders.
- **Visual**: A recap of the three explainer slides, nothing new. Before the first click only the title shows. Three columns built left to right, one per click, each with a question in large type, the tool name, its core object and a "Use it to" line. Click 1: "What happened?", "Phoenix", "trace", "Use it to: understand a failure". Click 2: "How good was the output?", "DeepEval", "test case + metric", "Use it to: gate changes in CI". Click 3: "Did it finish the job?", "Harbor", "task + verifier", "Use it to: grade agents that act", with the analyst-agent pill dot. Click 4: grey footer "Also: Braintrust, LangSmith, Langfuse". Each column shows the tool\'s logo next to its name.
- **Linked content**: [arize-phoenix on PyPI](https://pypi.org/project/arize-phoenix/); [deepeval on PyPI](https://pypi.org/project/deepeval/); [harbor on PyPI](https://pypi.org/project/harbor/); [Harbor task docs](https://docs.harborframework.com/tasks/overview.md)
- **TODO**: Notes only, not on the slide, checked on PyPI on 2026-11-05: Phoenix 21.0.0 (Elastic-2.0), DeepEval 4.3.3 (Apache-2.0), Harbor 0.25.0 (Apache-2.0, pre-1.0 so expect changes). Re-check the week before. Harbor's current org ownership is unverified [verify].

## 66. How they stack, in Atlas

- **Section**: What's underneath, and the tools
- **Title**: How they stack, in Atlas
- **Narrative**: Here's how they fit together in Atlas. [click] Every run starts from a pinned agent and a snapshot. [click] Phoenix collects the trace of every run: that's how we followed row 12 of the user test to its trace. [click] DeepEval scores the test set on every change, hit@1 and recall@3 for retrieval. [click] MLflow, an open-source tracker for experiments, is our ledger of runs, so we can put two configurations side by side. Harbor isn't here, because Atlas has no end state to verify; the analyst agent would add it. [click] So: pin it, label it, trace it, score it, compare it. That's the plumbing underneath. Next, let's put the whole module together in one loop you can start with tomorrow.
- **Visual**: Pill: Atlas. Before the first click only the title shows. Click 1: a left box "Agent@commit + Sources@snapshot". Click 2: arrow to "Phoenix: traces". Click 3: "DeepEval: scores the test set" with labels "hit@1", "recall@3". Click 4: "MLflow: ledger of runs". Click 5: a closing line under the stack: "Pin it. Label it. Trace it. Score it. Compare it."
- **Linked content**: Atlas S60, S66

## 67. Section divider: wrap-up

- **Section**: Wrap-up
- **Type**: Section divider
- **Title**: So, is it any good?
- **Narrative**: We started with one researcher and one missing paper. Let's see what we have now.
- **Visual**: Section divider layout, title only. Section label "Wrap-up".
- **Linked content**: none

## 68. The loop, with names

- **Section**: Wrap-up
- **Title**: Every unhappy answer goes through the same loop
- **Narrative**: Now back to the researcher. At the start we had three questions and no way to answer them. Here is the loop that answers them, every step named with what we learned. [click] Step one: pick an unhappy answer. That's a task from a real failure, with an answer key. Designing the test set. [click] Step two: find the reason. We opened the trace and saw the agent returned five chunks, all from one paper, and never called the tool that fetches the whole document. Poor context, and a skipped call. [click] Step three: build the fix. A new instruction for the agent, a "compare papers" skill, that lists every matching paper first, then fetches each. [click] Step four: check, and you've seen each of these pieces. On the same snapshot of the sources, the old agent still misses the 2023 paper and the new one finds both. Then re-run every question users were happy with, a few times each. 41 out of 41 still pass. [click] If something regresses you go back to step three, and nothing ships with a regression. So: was it broken? Yes. Why? We saw it in the trace. Better or worse? Better: the old version missed the paper, the new one finds it, and nothing that worked broke. That is what lets us keep changing Atlas with confidence. And that's the Swiss cheese at work: a hole the user found in the last slice is now a test in the first.
- **Visual**: Pill: Atlas. Rebuild of Atlas S74: four numbered columns with arrows. Before the first click only the title shows. Click 1: column 1 "Pick an unhappy answer" with the line "'Misses the 2023 paper'" and, in violet, "A task with an answer key". Click 2: column 2 "Find the reason" with "fetch_document never called" and, in violet, "Read the trace, name the mistake". Click 3: column 3 "Build the fix" with "A 'compare papers' skill: list every paper, fetch each whole paper" and, in violet, "Change one thing". Click 4: column 4 "Check for regressions" with "Same sources: old ✗, new ✓" and "41 / 41 still pass" in green and, in violet, "Same sources, several runs, a judge". Click 5: the red dashed arrow from 4 back to 3, "a regression? back to 3". Labels in violet are the names from this module; keep them as short as written.
- **Linked content**: Atlas S68, S69, S71, S72, S74

## 69. The lab

- **Section**: Wrap-up
- **Title**: Now you build one
- **Narrative**: Theory only goes so far. In the hands-on part you take an agent and build the loop yourself. [click] You build a benchmark for it: tasks, answer keys, and graders. [click] You run it, [click] and you use the traces to find out why it fails. Not just that it fails, but why. That's the loop you just saw, on your own agent. [click] And if you do one thing on Monday: take twenty unhappy answers, write down what a right answer must contain, check it with code, and run each a few times. Only then reach for an LLM judge. Questions before the lab?
- **Visual**: Three steps on a line, one per click: "Build a benchmark" · "Run it" · "Read the traces: why does it fail?". Click 4: one violet line under the steps: "Monday: 20 unhappy answers · an answer key · a code check · a few runs each". Before the first click only the title shows. No Atlas content on this slide.
- **Linked content**: none
- **TODO**: The lab is not designed yet. Replace with the real agent, the number of tasks, the tools used and the timing once it is.

## 70. End

- **Section**: Wrap-up
- **Type**: End
- **Title**: Thank you
- **Narrative**: Thank you. Next time someone says "it got worse", you'll be able to check.
- **Visual**: End layout.
- **Linked content**: none
