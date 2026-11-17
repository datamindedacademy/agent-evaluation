# Agent evaluation: rework story (from the Nov 17 dry run)

What the dry run and its feedback mean for the next rework. This is the story and the list of changes, not the slides. Slide numbers refer to the current `outline.md`.

## What the feedback said

- **The loop works and stays.** Everyone liked it as the ground of the deck: an unhappy answer or a new feature comes in, then Does it work? → Why? → fix (other modules) → Better or worse?. A new model version counts as a new feature and enters the loop the same way.
- **Concepts are said three to five times.** Non-determinism comes back on 7, 9, 10, 11, 34, 49 and 50. "Everything moves" comes back on 10, 11, 48, 49, 66 and 67. The system picture returns on 8–11 and 48. The speaker's own verdict on 10–11: "Every box moves, freeze what you can. That's what I wanted to say. I don't need to say more."
- **Concepts and the practical example are tangled.** The knowledge agent is on stage from slide 2 and keeps cutting into the general explanation, then jumps in "out of the blue" (22, "Start from the answer"). The audience can't tell where "what any agent needs" ends and "what our team did" starts.
- **Cut abstractions that cover simple ideas.** The taxi versus vending machine (7) is fluff: "same input, different output" says it. Keep the abstractions that carry weight: Swiss cheese works, the loop works, the task map (sampling) stays.
- **Titles try too hard.** Catchy, clever titles distract when they aren't clear. Plain titles that state the point.
- **Too dense for the time.** About 56 main-line slides plus 15 backups, many of them dense. The theory gets about 1.5h of a morning it shares with the lab (9:00–12:30 with a break, people arrive late). Budget: about 30–35 main-line slides.
- **The task map is the right idea, badly explained.** A space of tasks, clusters in it, and a test set as a sample of it. The vertical axis confused people.
- **Speaker comfort.** The speaker knows this topic best and was least comfortable presenting it. The earlier roadshow deck (`source-material/ai-roadshow-2026-kbc.md`, Part 3) had a storyline that was easier to tell: why it's hard (built once), Swiss cheese, then what the team did slice by slice, tracing, reproducibility, the loop. The rework should get back to that shape.

## The story

Your agent is live. Something is broken and you need to fix it, or you want to add a feature. How do you make that change with confidence: know the fix worked, know the feature works, and know nothing else broke? An agent in production never stops changing (complaints, new features, new models), and every change raises the same two questions: does it work, and is it better or worse than before? You can't answer either without measuring, and agents are hard to measure for five reasons. No single check covers all five, so you stack checks like slices of Swiss cheese, and you build each slice from two parts: a test set and a grader. That is the first half, and it holds for any agent. Then one real team takes one real complaint once round the loop, and the engineering appears where they needed it: start from the tools, let users find what you can't, trace the run to find why, pin and snapshot to know whether the fix worked and nothing broke. The lab then hands the same loop to the participants.

### Part 0: Intro (about 5 min)

1. **The hook: how do you change an agent with confidence?** Two situations everyone recognises: you need to fix something, or you need to add a feature. Either way you change a system people rely on. How do you know the change did what you wanted, and broke nothing?
2. The knowledge agent in one slide: what it does, about 6,000 users, about 100,000 documents. Introduced as the course's example, not yet as a story. It has both situations: users are unhappy with some answers, and the team wants it to do more (a new feature, a new stage: reads → acts → runs code, a new model version).
3. The loop, built once, as the answer to the hook: does it work, why not, fix, better or worse. It is the map for the whole session.

### Part 1: The concepts, for any agent (about 40 min)

No IN PRACTICE pill in this part. Examples are short and generic, or a one-line mention of the knowledge agent; never "here is what we did".

1. **You can't improve what you can't measure.** And the trade-off: measuring costs time and experts; not measuring means users find the bugs.
2. **Why agents are hard to measure: five reasons, on one slide, built one column at a time.** This is the only place they are explained. Later slides refer to them by their tag and never explain them again.
   - Only an expert can tell: no single ground truth, reviewers disagree.
   - You don't know the tasks: open-ended input, and the questions change as people use the agent.
   - Same input, different output: the agent is non-deterministic.
   - Everything moves: the agent, the data and the tools change under you, so results drift without a code change.
   - Errors compound: many steps, 95% per step is about 60% over ten.
3. **What an agent is, and the five words.** The system picture (input → agent = model + instructions + tools → environment → outcome) and Anthropic's vocabulary (task, trial, transcript, outcome, grader), together, once.
4. **Freeze what you can, repeat what you can't, record everything.** One slide, the principle only. The how (commits, model versions, snapshots, containers, labels) belongs to Part 2.
5. **Swiss cheese.** Automated tests, beta tester sessions, production A/B testing and feedback. What each catches, which of the five reasons it handles, and that every hole becomes a new test.
6. **The test set is a sample.** The task map: the space of questions, the clusters in it, a few tasks per cluster instead of fifty of the same kind. Some clusters you can't see because you are not your users, which is why the beta tester slice exists. Define what the axes mean, or drop the axes and show only clusters.
7. **The grader.** Cheapest grader first: code checks, then a model as judge, then people. Check the outcome, not the path. Who checks the judge.
8. **Counting.** One run proves nothing: average, pass@k, pass^k, and "broken or unlucky?" as a count. This is where non-determinism pays off, so it is the one place it is used in depth, not re-explained.
9. **What the agent can do changes the test.** The theory for the three stages, carried by the WHAT IF pills. Reads: grade the answer. Acts: check the state, not the words (was the document really shared, with the right person); test what it must never do (should and shouldn't); a test copy of the system so no test touches real documents; it must work every time, so count with pass^k. Runs code: run the code and check what it produced; a clean room per trial; when a person checks the script before use, one good try is enough, so pass@k. Built from the current 24, 30, 31, 50 and 66.

### Part 2: In practice, one complaint once round the loop (about 35 min)

Opens on a clear switch slide: "Now: how one team did this." Every slide carries the IN PRACTICE pill and points back to the Part 1 concept it applies by its tag or chip, without explaining it again.

1. **Slice 1: start with the tools.** Benchmark the search tool alone, no agent. Real questions have no answers, so generate questions from chunks: the chunk is the answer. Score retrieval exactly. This is where "Start from the answer" (22) lands, introduced as the team's first step instead of out of the blue.
2. **Slice 2: users find what the benchmark can't.** User sessions give two things: the tasks people really want and a verdict on each answer. Here the complaint appears for the first time, where it was really found: "Compare the methods in our papers from 2023 to 2025", one 2024 paper, "Misses the 2023 paper". Users don't always agree: the verdict depends on the task.
3. **Why? Trace it.** Phoenix, the user-test row with its trace id, the 2023-paper trace: the search returned chunks from one paper, the document was never fetched. One or two named mistakes from that trace, not a catalogue.
4. **Fix it.** One line: a "compare papers" skill. Other modules cover how.
5. **Better or worse? Fixed, or did we?** 18 Aug missed, 12 Sep found both, but the agent and the sources both changed. Pin the agent to a commit, snapshot the sources, re-run both versions on the same snapshot, several times. This is the one place the freezing engineering is shown.
6. **The gate.** Re-run every question users were happy with (41/41). Nothing ships with a regression.
7. **Every result carries its label.** Question, agent commit, snapshot, trace, verdict.

### Wrap-up (about 5 min)

Back to the hook: the loop again, filled in with what the team did at each station, as the answer to "how do you change an agent with confidence?". Then the handover to the lab.

## Rules for the rework

- **Each concept has one home.** It is explained once, in Part 1. Anywhere else it appears as a tag, a chip or one spoken line. Before writing a slide, check the dedup map below.
- **Concept or practice, never both on one slide.** Part 1 slides say what any agent needs; Part 2 slides say what the team did. The switch slide that opens Part 2 is the only bridge.
- **The hook is the question, not the complaint.** The intro opens on "fix something or add a feature, with confidence". The complaint is a Part 2 story, and Part 1 doesn't promise to "come back to her".
- **No abstraction for a simple idea.** Keep Swiss cheese, the loop and the task map; drop comparisons that just restate a one-line idea.
- **Plain titles.** The title states the point. No wordplay that needs decoding.
- **Fewer structural slides.** Goal and remember slides for every station add about ten slides. Keep them at the part boundaries, not per station.

## Dedup map

| Concept | Its one home | Where it repeats today | Change |
|---|---|---|---|
| Non-determinism | Part 1, why-hard slide; used in depth in Counting | 7, 9, 10, 11, 34, 49, 50 | Cut 7; 10 and 11 shrink to the principle; 49 and 50 refer back |
| Everything moves | Part 1, why-hard slide plus one freeze slide | 10, 11, 48, 49, 66, 67 | The how lives in Part 2 step 5 only; backup 67 merges into it; 66 (clean room) goes to Part 1 item 9 |
| System picture | Part 1, with the five words | 8, 9, 10, 11, 48 | Built once; 48 refers to it in one line |
| Errors compound | Part 1, why-hard slide | 38, 43 | 38 becomes a column of the why-hard slide; 43 only if the trace shows it |
| Only an expert can tell | Part 1, why-hard slide | 3, 23, 27 | Part 2 shows it happening (the complaint, users disagreeing) without re-explaining |
| Swiss cheese | Part 1 | 12–16, 20, 45, 55 | One slide plus one per slice in Part 1; Part 2 names which slice it's in |
| Task map | Part 1, test set | 19–21, 52 | Built once with clear axes or none; 52 refers back |
| Freeze, repeat, record | Part 1 as principle, Part 2 step 5 as engineering | 11, 49, 66, 67 | Principle once, engineering once |
| Taxi vs vending machine | none | 7, 29, 45 | Cut; say "same input, different output" |

## Slides affected

- **Cut:** 7 (taxi), most of 10 (merged into the why-hard slide), 36 (break: the speaker places it live), the per-station goal and remember slides (18, 25, 26, 35, 37, 46, 47, 54 to review).
- **Merge:** 8 and 9 (system picture and the five words); 10, 38 and the expert tag of 3 into one why-hard slide; 48 and 49 (fixed or did we, same snapshot); 67 into Part 2 step 5; 24, 30, 31 and 66 into Part 1 item 9 (the stages).
- **Move to Part 2:** 3 (the complaint, now in user sessions), 22 (start from the answer, now slice 1), 39–45 (trace and mistakes, trimmed), 48, 49 and 51–53 (better or worse, in practice; 50 stays in Part 1 as counting).
- **Keep in Part 1, rewritten generic:** 12–16 (Swiss cheese), 19–21 and 23–24 (test set), 27–34 (grader and counting).
- **Backups (58–72):** keep only the ones the speaker will really show on request.

## Out of scope for this deck

- Formal verification (Lean): to the Outlook, if at all, once whoever raised it sends the research.
- Spec-driven development and cognitive debt: feedback for the agentic SDLC course, not this one.

## Housekeeping

- Speaker notes are the self-service path, so they must stay clean: no internal Drive links, no client names. A grep of `pages/` on Nov 17 found none; check again after the rework.

## Open questions

None left from Nov 17. Decided: no break slide (the speaker places it live); acts and runs code get their own theory (Part 1, item 9); `DmHard` grows from four tags to five ("you don't know the tasks" is new, "many steps" becomes "errors compound").
