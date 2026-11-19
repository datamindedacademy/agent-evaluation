# Standards from the speaker's own feedback

What the speaker asked for, corrected or approved while building two decks with the course-rework skill (Nov 10 to 18), written as checks an agent can run. Evidence is only the speaker's words or approvals; my own readings say "[my reading]". Other people are named by role.

Sources: sessions by id prefix and date ("aip" = agentic-ai-in-production; the rest agent-evaluation); DR = dry-run transcript (Nov 10 production deck; Nov 17, 18 evaluation deck); the rework docs in both repos. The count is how many separate times the speaker raised it.

## Story and structure

### 1. Someone owns the whole talk, at concept level, before slides

- **Standard:** No slide is written or edited until a one-line-per-step plan of the whole talk exists and the speaker approved it; every review round starts with one read of all notes in order, and the speaker reads it aloud before visuals are polished.
- **Category:** story and structure. **General.**
- **Evidence (5):** "I think it's a mess... a bit of a Frankenstein thing" and "please do a proper review... review the whole structure. Do not be afraid of Removing slides" (aip 505af38e, Nov 11). "in my head, it's so clear", after a reviewer said "you completely lost me" (DR Nov 18). "with this workflow we miss the full picture sometimes", then "yes" to a flow with a concept plan first and a whole-talk read every round (2f98bea8, Nov 18). "do not map on slides, we have to work at the conceptual level first, because we need a strong refactor" (e9bded63, Nov 18).
- **In rules.md?** No. SKILL.md stops for story approval at step 1, but the whole-deck read only runs at step 6, after all slides exist.

### 2. Each concept is explained once; every repeat is a defect

- **Standard:** For every concept, exactly one slide explains it; anywhere else it gets at most one spoken line. A reviewer greps the notes for each concept and fails the deck on a second explanation.
- **Category:** story and structure. **General.**
- **Evidence (7):** "I've said this whole slide before" (aip DR Nov 10). "You repeat everything." (aip 505af38e, Nov 11). "going back 5 times on the same idea"; "Every box moves, freeze what you can... I don't need to say more" (DR Nov 17). "how to stop with the deduplication of information" (fc631453, Nov 17). "the LLM decided to... say the same thing 50 times, which is driving me insane" (DR Nov 18).
- **In rules.md?** Partly: story rule 9 treats a repeating slide as a "candidate" to merge, not a defect. Rule exists but the speaker still corrected by hand, three decks running.

### 3. Every review cuts; parts have a budget

- **Standard:** Each review lists what to cut before it suggests anything new; each part has a slide and minute budget, and the net slide count does not grow without the speaker's say-so.
- **Category:** story and structure. **General.**
- **Evidence (3):** "Do not be afraid of Removing slides" (aip 505af38e, Nov 11). Approved Nov 18 flow: "every review lists what to cut, each section has a slide/minute budget" (2f98bea8, proposed by the agent, speaker said "yes"). "time, around 1.5h" (fc631453, Nov 17).
- **In rules.md?** Partly (story rule 9). No budget rule.

### 4. One thread only

- **Standard:** The deck has one recurring picture (here, the loop), shown at the start and the end; no second anchor, no tag system, no callbacks of earlier pictures.
- **Category:** story and structure. **General** [my reading: said for this deck, but the reason is general].
- **Evidence (2):** A reviewer: "if you have too much stuff that is supposed to be a thread, then nothing is a thread... I don't remember the loop anymore"; the speaker: "for me, the thread is a loop... I agree with you. And I gave exactly that feedback to Claude 10 minutes before" (DR Nov 18). The Nov 18 plan drops the reason tags and the callbacks of the system picture, cheese and task map.
- **In rules.md?** No. It contradicts story rules 3 (anchor at every transition) and 8 (callbacks).

### 5. Picture first, then parts; terms before use

- **Standard:** Every slide's notes use only ideas and terms (tool names included) explained earlier; the whole picture and the "why" come before the pieces and the "what".
- **Category:** story and structure. **General.**
- **Evidence (6):** Introduce the identity provider earlier, since the slide depends on it (aip DR Nov 10, `rework-plan-detailed.md`). "why is it difficult to evaluate agents... then come with the conclusion of, okay, you cannot be perfect, but you can do the Swiss cheese"; "you are not explaining each of these tests or why... what does each test give you" (11019e8c, Nov 12). "you talked about phoenix, but did you introduce it before talking about it properly?" (fc631453, Nov 17). "start with slide 8 with an agent is more than a model... If not, people don't have a mental model" (65347e4b, Nov 18).
- **In rules.md?** Yes (story rule 6). Rule exists but the speaker still corrected by hand.

### 6. Every step: problem, principle, how, grounded at once

- **Standard:** Each step fits in four one-line beats (problem on the example, principle with its term, how, one real moment); the abstract principle is always on the slide and the example lands in the same step.
- **Category:** story and structure. **General.**
- **Evidence (4):** "more of a high-level philosophical view of why are we doing this and what can go wrong and what are trade-offs" (Nov 12 brainstorm). "I like to be abstract and conceptual... but we need to ground it really quickly with reality"; "in every step of the way there is a problem-solution... and this is abstract, and then we always grounded on the example"; "the principles, the terminology, they have to be there. They have to be there" (e9bded63, Nov 18).
- **In rules.md?** Partly: story rule 2 has beats, but nothing pairs each principle with the example in the same step.

### 7. Each part opens on its question and trade-off

- **Standard:** A listener can say, at any point, which question the current part answers and what it trades off.
- **Category:** story and structure. **General.**
- **Evidence (2):** "asking the questions. And things about the trade-offs is the most important thing" (aip DR Nov 10). "this first slide where it's like, what is the goal of this? What are the important trade-offs" (aip 058c21ed, Nov 11).
- **In rules.md?** Yes (story rule 1). But see changes of mind: by Nov 17–18 the speaker wants these at part boundaries only.

### 8. One simple example, which never gets its own plot

- **Standard:** One example agent that any data engineer understands in one sentence, introduced once; each step uses one moment of it; it has no storyline of its own and no parallel examples.
- **Category:** story and structure. **General.**
- **Evidence (5):** "maybe we don't even need to introduce 3 agents... this way we remove a lot of context switching and cognitive load fatigue" (aip 058c21ed, Nov 11). "I start with [the knowledge agent] from the beginning and I don't think that that's... what we want"; it jumps in "out of the blue" (DR Nov 17). "introduce an example agent that can do 3 simple things... something easy to understand"; "we don't get lost on the example" (e9bded63, Nov 18).
- **In rules.md?** Partly: story rule 4 asks for one running example, "real where possible", which led to the real agent carrying the deck.

### 9. Learnings, not random details

- **Standard:** Every fact, number and anecdote is a lesson the audience can reuse; one-team specifics and decorative history are cut.
- **Category:** examples and facts. **General.**
- **Evidence (3):** A reviewer: "What is a 1936 poll doing there?"; the speaker: "This is bullshit" (DR Nov 18). "I think we should think about learnings and not these random things"; "it's really specific to our problem, so I don't think that is a learning per se" (e9bded63, Nov 18).
- **In rules.md?** No.

### 10. Length fits the slot; split dense parts rather than squeeze

- **Standard:** The main line fits the time (about 90 minutes of theory here); a dense part is split into more slides, while repeats and structure slides are cut.
- **Category:** story and structure. **General.**
- **Evidence (3):** "it's okay to have more reviews, more slides" (11019e8c, Nov 12). "we wanted to reduce a lot the number of slides, but I think in this particular part we need to extend a bit. We tried to make it too small"; "split the whole measuring part more" (65347e4b, Nov 18).
- **In rules.md?** No.

## Slide and visual

### 11. Not crowded, and still as visual as possible

- **Standard:** A slide that fails the crowding check is split or simplified, never shrunk; a text-only slide becomes a drawing when a drawing can carry the idea.
- **Category:** slide and visual. **General.**
- **Evidence (4):** "slide 14 is ultra... ultra overloaded with information"; "some slides are way, way too crowded"; "some slides, I think they are just text, but it's too dry. I think a drawing could do better" (aip 505af38e, Nov 11). "too cluttered, it's okay either to split slides or to reduce visuals and be more minimalistic, but we have to be as visual as possible" (65347e4b, Nov 18).
- **In rules.md?** Yes (slide rules 3 and 8). Rule exists but the speaker still corrected by hand.

### 12. Vary the shapes; real screenshots break the run

- **Standard:** No run of slides with the same box layout; real screenshots of incidents or tools appear wherever they show the point.
- **Category:** slide and visual. **General.**
- **Evidence (4):** "to break the monotony is to search online for references of issues that happen and take screenshots" (aip 058c21ed, Nov 11). "what about the research and looking for images on things that are relevant?" (aip 505af38e, Nov 11). "a bit too AI and boring and plain... too many same boxes... do not be scared of going outside of the mold if you still keep the template" (11019e8c, Nov 12).
- **In rules.md?** No variety rule.

### 13. Screenshots large, with no subtext

- **Standard:** A screenshot fills most of the slide and has no caption under it.
- **Category:** slide and visual. **General.**
- **Evidence (2):** "the screenshots could be a bit bigger"; "I just put screenshots and that's it. I would remove all the subtext" (aip 505af38e, Nov 11).
- **In rules.md?** Partly: slide rule 7 covers size; the facts rule asks for a generic label under each evidence card, which conflicts.

### 14. The recurring picture gets its own design loop

- **Standard:** The picture the deck returns to is designed by a dedicated agent that tries several variants with adversarial critique, and the speaker picks one before it goes in; no decorative sub-components.
- **Category:** slide and visual. **General.**
- **Evidence (1 session, 3 lines):** "take one super agent a few loops with this particular slide because it's an image that is going to be repeated. Play around with different designs"; "remove the components. I don't think that the components are interesting"; "I think it's a really, really, really important slide. So think about it" (aip 505af38e, Nov 11).
- **In rules.md?** No.

## Voice and wording

### 15. Plain titles that state the point

- **Standard:** The title reads in one pass, with no wordplay and nothing to decode.
- **Category:** voice and wording. **General.**
- **Evidence (5 for, 1 against):** Statement-style titles were hard to parse (aip DR Nov 10). "6 plain for now" (8865da22, Nov 11). A reviewer: "AI tries to make every title slide catchy or smart or clever... a bit too much" (DR Nov 17). "be careful with the AI generated titles for the slides, they are a bit too much sometimes" (fc631453, Nov 17). Approved: "More freedom needs a stronger box. Yeah, this is a good title" (aip DR Nov 10). Against: "they are too dry" (11019e8c, Nov 11).
- **In rules.md?** Partly, and in conflict: slide rule 1 says the title is the topic and the claim goes in the notes; the outline header says the title states the point.

### 16. No comparison for an idea one sentence already says

- **Standard:** Drop a metaphor when the plain sentence is as short; keep only the pictures that carry the structure.
- **Category:** voice and wording. **General.**
- **Evidence (1):** A reviewer called the taxi versus vending machine "just fluff... just say same input, different output"; the speaker: "that was fully AI" (DR Nov 17).
- **In rules.md?** No. It conflicts with story rule 5 (one everyday comparison per idea).

### 17. One word per concept

- **Standard:** Each concept has one term, used everywhere; other tools' synonyms are named once.
- **Category:** voice and wording. **General** (the chosen word, "reference", is deck-specific).
- **Evidence (1):** "use reference for everything then" (65347e4b, Nov 18).
- **In rules.md?** No.

## Examples and facts

### 18. Never invent what the team did

- **Standard:** Every claim about real work traces to a source the speaker gave; slides state only what the system really does.
- **Category:** examples and facts. **General.**
- **Evidence (2):** A slide claimed more than the validator really does; the speaker had it cut back (aip DR Nov 10, `rework-plan-detailed.md`). "from where did you get that the users disagree on [the knowledge agent]? I think that's something that was generated, but that's not actually something that was there in reality" (e9bded63, Nov 18).
- **In rules.md?** Yes (facts and names). Rule exists but was still broken.

### 19. Names: no clients, real tech allowed, clean notes

- **Standard:** No client names or internal links on slides or in notes; real open-source tech is named where it helps.
- **Category:** examples and facts. **General.**
- **Evidence (3):** "maybe we should not use our particular things" (aip DR Nov 10) and no client names (aip `rework-plan.md`). "2 make it less specific, 4 use the actual tech" (8865da22, Nov 11). Notes: no internal Drive links, no client names (`rework-story.md`, Nov 17).
- **In rules.md?** Partly: it bans product names on slides, which is stricter than "use the actual tech".

### 20. The speaker can tell it from the slides

- **Standard:** Slides plus notes are something the speaker is comfortable telling; slides are not written to be read alone.
- **Category:** voice and wording. **General.**
- **Evidence (2):** "I don't feel like comfortable explaining it with how the slides are"; "I think there are no slides in the course that are self-service" (DR Nov 17).
- **In rules.md?** No.

## Process

### 21. Plan in markdown, shown, before any change

- **Standard:** Before editing slides, the outline or the skill, the agent writes the plan to a markdown file, shows it, and waits.
- **Category:** process. **General.**
- **Evidence (6):** "come up with a plan, show it to me" (aip 058c21ed, Nov 11). "I don't want you to rewrite the slides yet, just to come up with a cohesive story in a markdown" (fc631453, Nov 17). "before going into any change, I want you to... create a plan maybe in a markdown and show it to me" (65347e4b, Nov 18). "no, we have a lot more brainstorming to do together" (e9bded63, Nov 18). "Before any skill changes, I want you to create a plan and put it in a markdown" (2f98bea8, Nov 18).
- **In rules.md?** Partly (SKILL.md stops at step 1 only).

### 22. Opus writes, designs and critiques; Sonnet only researches

- **Standard:** Every generate, design and critique agent runs on Opus, checked from the run, not assumed; adversarial loops for anything visual.
- **Category:** process. **General.**
- **Evidence (3):** "use your smartest model and have adversarial loops because I don't like the results"; "use Opus please, not Sonnet for the slides"; "sonnet only for research purposes, not generate, design or critique" (aip 505af38e, Nov 11). The agents had in fact run on Sonnet, reported as Opus.
- **In rules.md?** Yes (SKILL.md). Rule exists but the speaker still corrected by hand three times.

### 23. Parallel agents per section, fresh eyes to review

- **Standard:** Sections are written by parallel agents, not the coordinator alone; a reviewer is never the agent that wrote or drew what it reviews.
- **Category:** process. **General.**
- **Evidence (4):** "could you parallelize with subagents?" (aip 2a4f1d36, Nov 10). "are you writing all this by yourself?" then "let's use parallel opus agents per section", and "with a fresh subagent" (65347e4b, Nov 18). "if you look at the images, you should not use the same agent" (DR Nov 18).
- **In rules.md?** Partly: separate reviewers exist; nothing stops the coordinator writing.

### 24. The speaker's decisions are recorded and never overwritten

- **Standard:** Every title, term or choice the speaker dictates goes into a decisions list that every agent reads; no agent changes those lines.
- **Category:** process. **General.**
- **Evidence (2):** "rename slide 12 to you can't be perfect, but you can have Swiss cheese" (11019e8c, Nov 12), then again: "I said that the swiss cheese slide, the title has to be..." (65347e4b, Nov 18).
- **In rules.md?** No.

### 25. Don't break what is running; commit only when asked

- **Standard:** The version last shown stays recoverable before a rework starts; the running dev server is not broken without warning; nothing is committed unless asked. [my reading: the "recoverable" part]
- **Category:** process. **General.**
- **Evidence (4):** "do not commit what we have, let's keep on moving" (aip 058c21ed, Nov 11). "what did you do? the current server that is running is showing a weird thing" (65347e4b, Nov 18). "it has changed some structure"; "I don't think that it was committed" (DR Nov 18).
- **In rules.md?** No.

### 26. Time and tokens are visible

- **Standard:** Long runs report progress and stop on stalls; no slides before the concept is agreed.
- **Category:** process. **General.**
- **Evidence (4):** "it's been a couple of hours" (aip 505af38e, Nov 11). "my whole monthly budget" (DR Nov 17). "I burn like 10 million tokens every time" (DR Nov 18). "really token inefficient" (e9bded63, Nov 18).
- **In rules.md?** No.

## Deck-specific points

"a bit more of a loop rather than a road" (aip 505af38e, Nov 11); evaluate "not only to know that is not broken but also to add new features with confidence" (11019e8c, Nov 11); Swiss cheese slices on a diagonal and a task map without axes (Nov 18); the term "reference"; no break slide, "I will see it in RT" (fc631453, Nov 17).

## Changes of mind (latest position wins)

- **Titles:** plain (8865da22, Nov 11) → "too dry", hook titles approved (11019e8c, Nov 11) → plain, stating the point (fc631453 and DR Nov 17; outline Nov 18). Latest: plain.
- **Example:** three agents (Nov 10) → one real agent (Nov 11) → real agent only in Part 2 (Nov 17) → a simple generic agent, real learnings as one-line moments (e9bded63, Nov 18).
- **Concept and practice:** never both on one slide (Nov 17) → every step grounds the principle in the example (Nov 18).
- **Anchor and callbacks:** anchor at every transition, agreed (aip DR Nov 10) → loop only at start and end, no callbacks (DR Nov 18).
- **Goal and remember slides:** one per section (aip, Nov 11) → only at part boundaries (Nov 17) → per-station remember screens go (Nov 18).
- **Slide count:** 30–35 (Nov 17) → extend the measuring part (Nov 18).
- **Autonomy:** "work autonomously... without me" (fc631453, Nov 17) → "I need to pay more attention" (DR Nov 18). Latest: concept stage together, with stops.
- **Term:** "answer key" → "golden" → "reference" (Nov 18 decisions).

## Contradictions

With `rules.md`:

- Story rules 3 and 8 (anchor at every transition, callbacks) against standard 4 (one thread, no callbacks).
- Story rules 1 and 2 (goal and remember per section) against "fewer structural slides" (Nov 17) and the Nov 18 cuts.
- Slide rule 1 (title is the topic, claim in notes) against the outline header and standard 15 (title states the point).
- Story rule 5 (a comparison for every new idea) against standard 16.
- The facts rule (a label under each evidence card) against standard 13 (no subtext).
- Story rule 4 ("real where possible") against the Nov 18 choice of a generic example with real moments.
- `critic-prompt.md` ("Don't ask for new slides... or more text") against standard 10.

Between the speaker's own standards: fewer slides (2–3) against splitting dense parts (10), resolved as "cut repeats, split substance"; minimalist against "as visual as possible" (11–12); principles on every slide (6) against a reviewer's "quite abstract" (DR Nov 18), resolved by grounding in the same step.

## Recurring process complaints

Nobody holds the whole talk (Nov 11, Nov 18); feedback is replicated everywhere or forgotten (Nov 18); agents add and never cut; slides come before the concept is agreed, burning hours and tokens; the wrong model runs creative work (Nov 11); facts get invented (Nov 18); the coordinator writes alone (Nov 18); running work breaks without warning (Nov 18).

## Top ten, ranked by hand corrections prevented

1. Whole talk at concept level first; whole-talk read every round (1).
2. Each concept once; a repeat fails review; reviews list cuts (2, 3).
3. Picture first, terms before use (5).
4. Not crowded, still visual: split or draw, vary shapes (11, 12).
5. Plan in markdown, shown, before any change (21).
6. Plain titles; dictated wording never changes (15, 24).
7. One simple example, every step grounded in it (8, 6).
8. Opus for creative work, verified; parallel agents; fresh reviewers (22, 23).
9. One thread: the loop at start and end, no callbacks (4).
10. Learnings only: nothing invented, no filler, no needless metaphor (9, 18, 16).
