# Standards from the talk "How to scale intent, quality, and artistry with AI"

Source: Katie Dill (Stripe), Lenny's Podcast, 21:48, https://www.youtube.com/watch?v=GLvFTMtw4Jk. Quotes are verbatim from the auto-cleaned captions. *(extrapolation)* marks my translation where the talk says nothing about it. "rules.md" is `~/.claude/skills/course-rework/references/rules.md`; briefs and workflows are cited where they matter.

## Principles

### 1. Have a point of view, or you get the probable one
- **Quote**: "You have to have a point of view. If you don't, AI will give it for you." Also: "LLMs are really good at telling you the most probable answer".
- **In the talk**: without a stated stance the model fills the gap with what is common, so the result is generic.
- **For a course deck**: the course needs a stance (what we believe, what we advise against) that only this team would say; otherwise agents write the average deck on the topic. *(extrapolation)* The running example is our main source of specificity.
- **Check**: Does the outline header state the course's point of view in one or two sentences? List the slides that could appear unchanged in another company's deck on this topic.
- **In rules.md**: partly. Story rule 4 (one running example, real where possible) and the restructure brief's "promise"; no rule asks for a stance.

### 2. Polished is not solved
- **Quote**: "AI makes things feel finished really, really fast, all too often prematurely."
- **In the talk**: the "burrito dilemma": speed makes people overlook serious flaws; "Does it really solve the problem?"
- **For a course deck**: a clean render, `In sync` and zero Vue warnings say nothing about whether a participant learns.
- **Check**: Does the final report answer "does the deck keep the promise?" separately from the mechanical checks, naming the slides that deliver it?
- **In rules.md**: no. SKILL.md "Before you report" is mechanical only.

### 3. Judge the output, not how it was made
- **Quote**: "It doesn't matter to the users how it was made. It matters to them if it's good or not."
- **In the talk**: AI-made work gets the same bar as anything else, set from the user's side.
- **For a course deck**: no lower bar for agent-written slides and no credit for rounds spent. Reviewers judge what the room sees and hears.
- **Check**: Does every review finding point to something the participant sees or hears (a slide, a click, a note sentence), not to process?
- **In rules.md**: yes, in brief-review: the Feynman lens ("You are a participant") and the visual lens ("as the room sees it").

### 4. Treat it as long-lived, with an owner
- **Quote**: "it often feels disposable and worst is treated that way".
- **In the talk**: cheap work invites dropping responsibility for decisions: "who's maintaining this anyways?"
- **For a course deck**: *(extrapolation)* the speaker delivers and maintains the deck; every argument must be one they can defend in their own words.
- **Check**: List the slides whose point the speaker could not explain without the notes, plus every open `[verify]` and `[speaker: …]`.
- **In rules.md**: partly. Facts and names covers facts, not ownership of the argument.

### 5. Care shows as anticipated needs
- **Quote**: "It anticipates the issues that the agent could have while buying online and has the troubleshooting built in".
- **In the talk**: small details and anticipating the user's context show the builder cared.
- **For a course deck**: the deck answers the participant's likely question at the moment it arises.
- **Check**: Per section, list the three questions a participant is most likely to ask. Does the slide or note where each arises answer it?
- **In rules.md**: partly. Story rules 5 (Feynman test) and 6 (a question the next slide answers as a bridge).

### 6. Go one level deeper than the audience can see
- **Quote**: "we're shooting to go one level deeper than what your customer could see."
- **In the talk**: one crit on one ad produced "17 bullet points of improvements" (frost, softer edges, smaller bubbles).
- **For a course deck**: a fine-finish pass on the final render: alignment, spacing, arrow ends, label consistency, click timing.
- **Check**: Did the last review list fine-detail fixes on the final render, and were they applied?
- **In rules.md**: partly. Slide rules 7 and 8 cover readability and crowding, not finish.

### 7. Build taste by noticing
- **Quote**: "Notice what your users need and what they want, not just what they say."
- **In the talk**: standards come from noticing what signals good, great and meh, in users and in analogous fields.
- **For a course deck**: the dry run is the noticing moment: where people got lost or went quiet, not only their explicit feedback.
- **Check**: Do the restructure inputs include observed behaviour (where participants got lost, what they asked), and does the story name which observation each change answers?
- **In rules.md**: partly. The restructure judge scores "the trigger feedback is answered".

### 8. Scale intent, not only consistency
- **Quote**: "the old system scaled consistency. But the new system needs to scale intent."
- **In the talk**: with no designer in the room to fill blanks, the system carries the decisions; inputs must say "this is what I believe in. This is what good is."
- **For a course deck**: rules.md scales consistency (word budgets, colours, clicks) and rarely says why. The user's intent reaches only restructure (`intent` arg); write-slides gets none, section-review and implement only `focus`.
- **Check**: Does every agent prompt carry the course's promise and point of view, plus at least one example of what good looks like?
- **In rules.md**: partly.

### 9. Opinionated templates and flows, at the right time
- **Quote**: "it's not just components and atomic parts, but it's actually full templates and flows."
- **In the talk**: design docs behind an MCP were too loose ("Three different people could put in the same prompt and get three different results"); a harness with full templates, read "at the right time and place to avoid context rot", fixed it.
- **For a course deck**: `patterns.md` has components; the beats are a template in words. *(extrapolation)* A finished reference section (pages plus render) is the full flow a writer can match.
- **Check**: Does each writer get a finished exemplar section and only the rules for its step?
- **In rules.md**: partly. Story rule 2 (beats), `patterns.md`.

### 10. A system can satisfy every rule and still be dead
- **Quote**: "A system can satisfy every rule and still be dead." (Christopher Alexander)
- **In the talk**: encoded standards are "just the baseline".
- **For a course deck**: a deck that passes rules.md can still be dull or pointless.
- **Check**: Does each review report name at least one thing that follows every rule and is still weak, or say there is none?
- **In rules.md**: no.

### 11. The editor: filter after building, own the whole
- **Quote**: "the filtering that used to be throughout the process now needs to happen post build when it is a lot harder to say no. This is where the role of an editor comes in"
- **In the talk**: cheap building removed the old filter (20 ideas, staff one). Someone must look "at the end-to-end", say no, and ask "is it even fully formed?"
- **For a course deck**: our gap exactly: sections get polished, nobody owns the talk, reviews add. The editor has a cut mandate and sees everything; deck-review.js splits flow into two halves, so no one reader does.
- **Check**: Did one reviewer read the whole deck in one pass? Does its report list cuts first, and is the round's net slide count zero or lower, or each addition paired with a cut?
- **In rules.md**: partly. Story rule 9 (cut before you add); no one holds the role.

### 12. Experience it like a user, end to end
- **Quote**: "A lot of things look good in isolation, but then when you pull it all together into the user journey, it feels a little disconnected."
- **In the talk**: the editor's core skill: does it solve the problem, match how the user thinks, cohere?
- **For a course deck**: section reviewers judge in isolation; someone must follow the talk in order with the notes.
- **Check**: Can the reviewer retell the talk in one sentence per section, and list where the thread breaks or an idea repeats?
- **In rules.md**: partly. brief-deck-review's flow focus, but per half.

### 13. Every detail is a decision
- **Quote**: "The cup is green but may as well have been blue. An editor takes accountability for every decision".
- **In the talk**: slop is the sense that details don't matter.
- **For a course deck**: every element, colour and click has a reason.
- **Check**: List the elements on each slide whose reason the reviewer cannot name.
- **In rules.md**: partly. Slide rules 4, 5 and 6 (appear when said, motion only for change, colour has a meaning).

### 14. Continuous themes and unexpected details
- **Quote**: "the continuous themes that tie it all together to a whole. These are the things that AI is not great at."
- **In the talk**: Nabeel Qureshi's marks of great art: unexpected details, deeper meaning, continuous themes.
- **For a course deck**: threads are the running example, the anchor, callbacks, one carried comparison. Surprise is a moment the audience didn't see coming.
- **Check**: List the threads through the whole deck and the two or three surprising moments. Are there at most three threads?
- **In rules.md**: partly. Story rules 3, 4, 5 and 8 cover threads; nothing covers surprise.

### 15. Iterate many times where it counts
- **Quote**: "56 iterations later, he got to something truly beautiful."
- **In the talk**: AI made a complex scene possible; pixel-by-pixel scrutiny over many tries made it good.
- **For a course deck**: *(extrapolation)* spend iterations on the few slides that carry the talk (opening, anchor, the key picture per section), not evenly.
- **Check**: Are the hero slides named in the outline header, and did each get more than one design variant?
- **In rules.md**: no.

### 16. Protect the strange; stress the outputs
- **Quote**: "Protect the strange." Also: "use adversarial agents to help you critique it ... But, you yourself should always be pushing for better."
- **In the talk**: cookie-cutter patterns are "safe and cozy"; leave room to explore, critique hard, and keep a human pushing.
- **For a course deck**: three restructure proposers open the space, but a merging judge can sand off the odd idea. Reviewers and the research refuter are the adversaries; the user's stops are the push.
- **Check**: Does the judge's report list each proposer's most unusual idea and whether it survived, with a reason if cut?
- **In rules.md**: partly. brief-restructure ("what you rejected and why"), SKILL.md stops.

## What does not carry over

- Brand personality as product character (Stripe's optimism, a bot's animation). A deck has a house style, not a brand to differentiate; what carries is the point of view (1).
- "Invent new interfaces" and new aesthetics. Our medium is fixed (Slidev, house theme); creativity carries as surprising examples and drawings.
- Generative UI, agents fixing products overnight, prompt-to-production speed.
- The CLI and MCP specifics; only the lesson in 9 carries.
- AI-assisted art (the marbled cover, the 3D animation). rules.md bans AI-generated images; the talk gives no reason to change that.

## Recommendations, ranked

1. **Add an editor who owns the whole talk and cuts** (11, 12). One agent reads the full plan or deck in order every round, before section reviews, retells it, lists repeats and breaks, and proposes cuts first; additions name what they replace. Matches plan.md G2 and G3. It replaces the split-in-halves flow review.
2. **Write the point of view down and send it to every agent** (1, 8). The outline header holds the course stance and "what good is" in the user's words; every workflow prompt carries it.
3. **Separate done from good at the final gate** (2, 10). "Before you report" adds: does the deck keep the promise, and what is rule-compliant but still weak.
4. **Filter at plan level, when no is cheap** (11). Judge the concept-level plan as a whole before any slide is written (plan.md G1).
5. **Name the hero slides and threads in the outline header** (14, 15). Iterate on the hero slides, cap the threads, and have the editor check both.
