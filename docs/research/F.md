# Research F: Wrap-up (slides 55-58)

Verifier pass, 2026-11-11. All pages re-opened with WebFetch (summarising fetch, so quotes are near-verbatim; the first Anthropic quote is confirmed only as the fragment "20-50 simple tasks drawn from real failures").

## 1. Confirmed

### F5 (slide 57, Harbor claims)
- Claim for the notes: "A Harbor task is an instruction, an environment and a test script, kept as a directory of files." Quote: "A Harbor task is an instruction, environment, and test script." and "The task is defined as a directory of files with the following structure:". https://docs.harborframework.com/tasks/overview.md, Harbor docs, undated.
- Claim: "The test script writes a numerical reward to a file." Quote: "A task defines the logic to verify the completion of the instruction and produce a reward in the `tests/test.sh` script." and "The script must produce a numerical reward in the environment at `/logs/verifier/reward.txt`" (reward.json is the alternative for labelled rewards; "If both are present, Harbor prefers `reward.json`." from https://docs.harborframework.com/tasks/verifier.md).
- Claim (reworded, see section 2): "The tests are copied in only after the agent has finished." Quote: "Harbor uploads `tests/` to `/tests/` after the agent runs." https://docs.harborframework.com/tasks/verifier.md, undated. Page notes an exception when a dedicated verifier image or build definition supplies the tests.
- Claim (narrow): "When there is no dedicated verifier image, the verifier runs in a fresh copy of the agent environment." Quote: "Harbor starts a fresh copy of the agent environment and uploads `tests/` to `/tests/`." plus "The agent's filesystem changes are not inherited." Same URL. This is about the verifier, not each trial.
- Claim: "Harbor is pre-1.0 (latest stable 0.25.0, Oct 25, 2026)". PyPI https://pypi.org/project/harbor/ shows 0.25.0 stable (Oct 25, 2026); 0.25.1.dev202611100641 (Nov 10, 2026) is marked pre-release. No stability statement by the project, so "pre-1.0" is a version-number inference; say "version 0.25, so expect changes".

### F6 (slide 56, takeaways)
Source: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, Anthropic Engineering, Jan 9, 2026.
- "twenty real failures": "In reality, 20-50 simple tasks drawn from real failures is a great start." Notes should say "twenty to fifty; start with twenty".
- "two experts agree": "A good task is one where two domain experts would independently reach the same pass/fail verdict." (source says verdict, not answer key.)
- "grade what it left behind": "it's often better to grade what the agent produced, not the path it took."
- "test the judge": LLM graders "calibrated with human experts" (verbatim fragment confirmed; full sentence from the earlier researcher: "LLM-as-judge graders should be closely calibrated with human experts").
- "read first": the article closes with "Read the transcripts!"; earlier researcher's fuller quote: "You won't know if your graders are working well unless you read the transcripts and grades from many trials."
- "cheapest grader": the source says "deterministic graders where possible" (full: "We recommend choosing deterministic graders where possible, LLM graders where necessary"). It never says "cheapest"; keep "cheapest" as the deck's own phrase.
- Word-for-word check against the remember blocks and the 77-word count were not redone by me (not in the fetched sources); take the earlier researcher's result and rerun check_sync once pages 13, 22, 32, 43, 54 are final. Decision stands: keep the five full sentences spoken-only; the slide carries the short badge lines.
- Takeaways 1 (hold still, repeat, record) and 5 (same snapshot, several runs, a label) are the course's own synthesis; no external citation needed.

### F7 (slides 55, 57, Monday advice)
- "A failure becomes a test": "Converting user-reported failures into test cases ensures your suite reflects actual usage." (fragment "Converting user-reported failures into test cases" confirmed). Same Anthropic URL, Jan 9, 2026.
- "Start with twenty or so real failures": "In reality, 20-50 simple tasks drawn from real failures is a great start." Source covers only the count; "answer key each, code check, a few runs each" is not sourced by this quote (code graders: "deterministic graders where possible" supports the code check).

## 2. Refuted or unconfirmed
- F5 "tests are hidden from the agent": refuted as wording. "hidden" appears nowhere on the overview or verifier pages (no matches). Use "tests are only copied in after the agent has finished". "Hidden" is an inference (agent cannot read what is not there yet).
- F5 "each trial runs in a fresh container": unconfirmed. The overview says tasks are "independent, isolated, reproducible pieces of code" (about tasks, not trials; no "fresh" on that page). The only "fresh" is the verifier sentence above. Also "container" on the overview only appears in the multi-container compose file mention. Drop the claim or mark `[verify]`; safe wording: "each run starts from the task's own environment".
- F5 "pre-1.0" as a project statement: unconfirmed; version-number inference only.
- F6 "cheapest": partly supported, see above.
- F7 Monday line parts "an answer key each", "a few runs each": unsourced here.
- Phoenix chip GitHub link: not checked (outside these findings).

## 3. For the speaker
- F1 (55): How many runs of the 2023-paper task before the fix, and how many missed? Which papers are in the real answer key? Did the old version really miss in the same-snapshot comparison and the new one find both? Figures must match the payoff slide in "Is it broken?". If never run, label illustrative and drop "over several runs".
- F2 (55): Is "41 out of 41 still pass" real, with how many runs per question? Was DeepEval the tool that ran the 41-question regression set (the old source shows it scoring retrieval only)? If not, drop the DeepEval chip.
- F3 (55): Did the trace really show five chunks from one 2024 paper and the whole-document fetch tool never called? Was the "compare papers" skill what shipped as the fix? Add a `[speaker]` marker.
- F4 (57): Which agent do participants use, how many tasks and runs, is one judge included, how long, is reading transcripts the first exercise? Do the four steps match the real exercises?
- F8 (58): Pick one closing wording: outline says "you can check", page says "you'll be able to check". Sync issue, not research.

## 4. Screenshot candidates
None. No incident in this section; quotes only.

## Not researched in this run
None.
