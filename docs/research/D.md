# Research D: "Why?" (outline slides 34 to 43)

Verified 2026-11-11. D1 from the PDF via pdftotext; D2 from the HTML via curl; D3, D4, D5 via WebFetch summaries (small-model paraphrase, so quotes there are as returned by the tool; eyeball live pages before pasting verbatim).

## 1. Confirmed

### D1, slide 41: wrong arguments or wrong information is the biggest class (confirmed, scoped)
- Notes should say: "In the τ-bench paper, a manual look at 36 failures of one model (gpt-4o, function calling) in the retail customer-service split found that wrong arguments or wrong information made up about 55% of them, the biggest class. Wrong decisions, meaning the wrong type of tool call, were 25%." Do not generalise to airline, other models or all agents.
- Quote (Sec. 5.2): "We sample 115 gpt-4o FC agent trajectories in τ-retail (1 trial per task), out of which 40 tasks have failed (pass^1=65.2%) ... 4 of them are caused by user instruction typo or ambiguity ..., and the remaining 36 failure cases are agent issues". "These failures account for ~55% of overall failures" (the PDF text renders it garbled as "5̃5%"). "wrong decision-making failures (25% of overall failures)".
- Figure 5 numbers: 33.3%, 22.2%, 25.0%, 19.4% (partially resolved). The pdftotext layout does not tie 33.3 to "wrong argument" and 22.2 to "wrong info" unambiguously; the text only confirms the 55% total and the 25%. Say "about 55% combined", not the split, unless the figure is checked by eye (page 7 rendered to scratch, not inspected).
- "Wrong info" also covers omitting or miscalculating information (wrong total price), so "wrong arguments or wrong information" is the accurate phrase.
- URL: https://arxiv.org/abs/2406.12045 (PDF https://arxiv.org/pdf/2406.12045), Yao, Shinn, Razavi, Narasimhan, Sierra / Princeton, v1 2024-06-17, Section 5.2, Figure 5. Remove the [verify] tags.

### D2, slide 40: MAST figures (confirmed, with scope fix)
- Confirmed: "step repetitions (FM-1.3, 15.7%)", "not recognizing task completion (FM-1.5, 12.4%)", and "1642 annotated execution traces". FM-1.5's mode name is "Unaware of termination conditions". "Not knowing when to stop" is a fair paraphrase if the source is named. Do not confuse with FM-3.1 premature termination.
- Denominator: the Fig. 1 caption says "the prevalence of each failure mode ... as observed in our analysis of 1642 MAS execution traces". So say "share of traces" (a trace can carry several modes; the traces include successful runs). No sentence defines the denominator more explicitly; the appendix normalises by traces.
- Notes should say: "MAST, a study of multi-agent systems, annotated 1,642 traces. Step repetition showed up in 15.7% of traces, and being unaware of when the task is done in 12.4%."
- Bridge: the paper covers multi-agent systems only. Replace "the shape is the same for one agent" with the speaker's own reading, for example: "This study looked at multi-agent systems, so the numbers are theirs; the same two slips are easy to picture in a single agent, because a long run gives a slip more steps to carry." Or add [speaker: do you have single-agent evidence from your own traces?].
- URL: https://arxiv.org/abs/2503.13657 (HTML https://arxiv.org/html/2503.13657), Cemri et al., "Why Do Multi-Agent LLM Systems Fail?".

### D3, slide 39: Chroma context rot (confirmed)
- "In this report, we evaluate 18 LLMs, including the state-of-the-art GPT-4.1, Claude 4, Gemini 2.5, and Qwen3 models." Remove [verify] on the count.
- "We observe that model performance varies significantly as input length changes, even on simple tasks." Say "performance", not strictly accuracy.
- "Even a single distractor reduces performance relative to the baseline (needle only)" and "adding four distractors compounds this degradation further." (Both returned by the fetch this time, so one distractor is also supported.)
- Slide: "18 models from four providers"; no vendor names on slides. Not every experiment uses all 18.
- URL: https://www.trychroma.com/research/context-rot, Chroma technical report (Hong, Troynikov, Huber), 14 July 2025. The old research.trychroma.com URL redirects here; link the new one.

### D4, slide 35: public backing for compounding errors (partly confirmed)
- Anthropic Engineering, "Demystifying evals for AI agents", 9 Jan 2026: "Agents use tools across many turns, modifying state in the environment and adapting as they go—which means mistakes can propagate and compound." Supports the qualitative point only. Keep 0.95^10 labelled as the slide's own illustrative arithmetic. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Independence caveat: Sinha et al., arXiv 2509.09677, "The Illusion of Diminishing Returns": "the per-step accuracy of models degrades as the number of steps increases", plus a "self-conditioning effect" where models become more likely to make mistakes when the context contains their own earlier errors. So errors are not independent and 0.95^10 is a best case. Wording of the self-conditioning sentence is from the tool's paraphrase; copy it from the abstract before quoting. https://arxiv.org/abs/2509.09677

### D5, slide 40: loop incident (confirmed)
- Use as an evidence card: GitHub issue anthropics/claude-code #15909, title "Bug: Sub-agent stuck in infinite loop, consumed ~27M tokens", opened 31 Dec 2025. Same `npm install -D @vitest/coverage-v8` command "300+ times", "~4.6 hours", "~27 million tokens" before it timed out. The 27M is the reporter's own estimate. Closed "not planned" by an inactivity bot on 15 Feb 2026 (no maintainer ruling), then locked. Say "a user bug report", not "post-mortem". Frame as "a long run with nothing noticing it is going nowhere". https://github.com/anthropics/claude-code/issues/15909
- Backup: anomalyco/opencode #45442, title "subagent: infinite loop of identical tool calls for ~50min with no loop protection, uncontrollable token burn", opened 27 Aug 2026; "364 identical grep tool calls", "No built-in detection, limit, warning, or auto-interrupt." Quote calls and minutes, not tokens (mostly cache reads). https://github.com/anomalyco/opencode/issues/45442
- Both dates re-checked against the fetched pages.

## 2. Refuted or unconfirmed
- D4, Mittal arXiv 2609.01660 ("How Fast Do Agents Rot?"): not opened in this verification, quote was never captured verbatim, the "28 of 36 geometric" count came from a search snippet, single-author preprint. Unconfirmed: do not cite.
- D4, arXiv 2604.11978 and 2608.06663: never opened. Not cited.
- D5, the $47,000 multi-agent loop: secondhand only. Not verified; do not use without [verify].
- D1, Figure 5 per-label split (33.3 vs 22.2): inferred from layout, not confirmed. Use the combined 55%.
- D2, explicit denominator sentence: not found; "share of traces" rests on the Fig. 1 caption.

## 3. For the speaker
- D9 (slides 42, 38): Does the team really run the detectors (repeat-call, distinct-source count, skipped-step check) on the knowledge agent, or only would they have caught the 2023-paper case? This decides whether IN PRACTICE applies to the detectors or only to the trace.
- D10 (slide 38): Are you happy to show the real spreadsheet row 12, trace id `7f3a…c2`, the 18 August sheet and the real counts (2 sources, 5 chunks all from one 2024 paper, 1 paper cited, `fetch_document` never called)? Please confirm each.
- D11 (slides 34, 35): How many runs can a person read by hand, and how many runs per day arrive at 6,000 users? "A few dozen" is a soft figure.

## 4. Screenshot candidates
- Slide 40: https://github.com/anthropics/claude-code/issues/15909. Audience must read the title "Sub-agent stuck in infinite loop, consumed ~27M tokens" and the line showing the same install command repeated 300+ times over ~4.6 hours. Lands because it is first-hand, one repeated call, a big number. Generic label under it: "Bug report, coding agent".
- Slide 40 (backup): https://github.com/anomalyco/opencode/issues/45442. Read the title (364 identical calls, ~50 min) and "No built-in detection, limit, warning, or auto-interrupt."

## Not researched in this run
- D6 (slide 34): source for "reading transcripts does not scale, automated checks only find what you looked for". Soften the sentence or check the Anthropic evals post.
- D7 (slide 41): exact names of the Phoenix tool selection and tool invocation evaluators.
- D8 (slide 37): re-check the Phoenix version, licence and `auto_instrument` call the week before the talk.
