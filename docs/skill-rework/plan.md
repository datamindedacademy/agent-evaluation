# course-build skill (was course-rework): plan for token cost and quality

Status (Nov 18): applied, all of A to G. The skill is now `~/.claude/skills/course-build`. Backup of the skill as it was: `/private/tmp/claude-501/-Users-jesusgarciaramirez-Documents-Dataminded-internal-work-agent-evaluation/2f98bea8-5b74-49b7-a039-f51a3364b148/scratchpad/course-rework.orig` (scratch, may be cleared; `~/.claude/skills/course-rework` is not in git).

Order of work: quality standards agreed (`quality-standards.md`), then applied together with this plan.

## What we measured

Source: every workflow run recorded under `~/.claude/projects/-Users-...-agent-evaluation/` and `...-agentic-ai-in-production/` (215 workflow agents). Cost weighted by cache price: cache read 0.1×, cache write 1.25×, output 5×. The `course-*` runs come to about 59M cost units (233M cache reads, 19M cache writes, 2.5M output).

| Bucket | Share of cost |
|---|---|
| Fixed context per turn (~33K system prompt and tools, re-sent every turn) | 28% |
| Output, including thinking | 21% |
| Images (renders, click states) | 18% |
| Reading `outline.md` | 10% |
| Review reports, story docs, overflowed tool output | 9% |
| Skill rules and briefs | 5% |
| `pages/*.md` | 4% |
| `patterns.md` | 2% |

By step: `write-slides` 54% (writer 20%, reviewers 18%, fixer 16%), implement 20%, restructure 6%, research 5%. Average turns: writer 39, fixer 33, implementer 23, reviewer 17. One traced writer spent its first 14 turns finding its way (story doc, old pages, old blocks, five `sed`/`awk` calls on the outline, RTK retries with `rtk proxy`). Past `Plan` agents (fewer tools, no CLAUDE.md) started at 14K instead of 33K.

## What we concluded about quality

The flow optimises each slide and each section, but nothing owns the whole talk. Everything that broke at the Nov 18 dry run was whole-deck (structure, too many threads, repetition, too abstract, no example). Agents split by section from step 1; the whole-deck check comes last; reviews work on renders while the problems sat in the plan; every review ends in additions and nobody's job is to cut (the outline grew from 120K to 221K over the rounds). Only the human gives the dry-run reaction, whether the speaker can tell the story, taste and priorities, and the "from our work" stories. An agent can give an early, cheap whole-talk read at the plan and notes level.

## Proposed changes

| # | Change | Est. saving | Quality risk | Status |
|---|---|---|---|---|
| A | `write-slides.js` writes only; the reviews move to step 4, after the user has looked at the deck | ~18% | None; adds a stop before any fix lands | Applied |
| B | One command prints the outline header plus the section's blocks; the prompt lists everything to read in the first turn, in parallel; read nothing else | ~10–15% | Low | Applied: the coordinator writes `<scratch>/outline/header.md` and `story.md` before each workflow; agents grep for their blocks and Read them with offset and limit; section reviewers read the header and page notes only, not the blocks |
| C | Custom agent type with only the tools these agents use (Read, Write, Edit, Bash, Grep, Glob; web tools for research) | ~10–14% if it holds | None | Applied: `~/.claude/agents/course-agent.md` and `course-researcher.md` (web tools added), no CLAUDE.md (`omitClaudeMd`); every `agent()` sets `agentType`. Not yet measured: this session loaded its agent list at start, so the test run (one `story.js`) must happen in a new session |
| D | Reviewers see each slide's final state at full size plus one tiled sheet of its click states; writers and implementers re-render only changed slides | ~8–10% | Medium: visual reviewer may miss small text | Applied: `scripts/sheets.sh` writes `sheet-NNN.png` per slide; reviewers look at the sheet and the final state, a single state only when in doubt; writers and implementers re-render only changed slides |
| E | Implementers get only their own section's review findings (the coordinator puts deck-review issues for a section into `decisions`) | ~2–3% | None | Applied |
| F | Outline TODO fields hold only open items; round history goes into the reports | ~2% | None | Applied |
| G1 | Step 1 ends in a concept-level plan (promise, example, one line per beat per section), followed by a whole-talk read and a stop | Saves rounds | Improves | Applied: `restructure.js` writes `plan.md`, then `story.js` |
| G2 | Whole-talk read every round before section reviews: one Opus agent reads the plan or the outline header plus Title and Narrative of every block in order (text only), retells the talk one sentence per section, lists ideas that come back more than once, names the threads, flags terms used before they are defined. Section reviewers get its verdict | Cheap (text only) | Improves | Applied: `workflows/story.js`, `references/brief-story.md`; it replaces deck review's two flow halves, so `deck-review.js` is one agent (consistency, finish, promise) |
| G3 | Reviews list cuts first; an addition must name what it replaces; each section has a slide budget in the outline header | Fewer rounds | Improves | Applied |

Not changing: `patterns.md` (2%), the three restructure proposers plus judge (6%; skip step 1 when the story is already agreed), the user's stops, the Opus/Sonnet split, effort levels.

Together A, B, E, F should cut roughly 30–35% per full run; with C about 40–50%; with D about 50–55%.

## Commands tested (on the Nov 18 outline)

- Section slice (header plus blocks 13–14, 24K of 191K bytes): `awk -v a=13 -v b=14 '/^## [0-9]+\./{n=$2+0} n==0 || (n>=a && n<=b)' outline.md`
- Whole-talk read input (header plus Section, Title, Narrative of every block, 70K of 191K bytes): `awk '/^## [0-9]+\./{n=1} !n || /^## [0-9]+\.|^- \*\*(Section|Title|Narrative)\*\*/' outline.md`

## Files each change touches

- A: `workflows/write-slides.js`, `SKILL.md` (pipeline table, step 3).
- B: `workflows/*.js` prompts, `references/rules.md` (a "Reading" rule), the briefs' "Read first" lists.
- C: a new agent file in `~/.claude/agents/`, `agentType` on every `agent()` call.
- D: `references/brief-review.md`, `brief-slides.md`, `brief-implement.md`, `SKILL.md` (contact sheet command).
- E: `SKILL.md` steps 5 and 6.
- F: `references/rules.md`, `brief-implement.md`.
- G1: `references/brief-restructure.md`, `SKILL.md` step 1.
- G2: a new `references/brief-story.md`, `workflows/section-review.js` (optional `story` arg), `SKILL.md` step 4.
- G3: `references/rules.md` (story rule 9), `references/brief-review.md`, outline header convention.

## Quality standards and instructions (applied)

The agreed standards (`quality-standards.md`) live in `references/rules.md`: the defaults table under "Deck choices", the story and slide rules, and the outline header fields (promise, point of view, time slot, threads, hero slides, budget per section, Decided). Review-only tests sit in the briefs: still weak, three likely questions and cuts first in `brief-review.md`; finish and promise in `brief-deck-review.md`; most unusual idea per proposer in `brief-restructure.md`; hero variants in `brief-slides.md`.

Instructions were shortened at the same time (bytes): SKILL.md 8.6K to 6.7K, rules.md 7.1K to 6.2K, the four slide briefs 9.8K to 6.7K, plus the new 1.2K `brief-story.md`.

## How we work (process, moved out of the quality standards)

From `standards-from-feedback.md` 21–26 and draft 1 of the standards. These are about the workflow, not the deck; they are in SKILL.md, "How we work".

- Plan in markdown, shown, before any change to slides, outline or skill; wait for the user. (21)
- Opus writes, designs and critiques; Sonnet only researches, verifies and captures images; the model is checked from the run, not assumed. (22)
- Sections are written by parallel agents; a reviewer never reviews what it wrote or drew. (23)
- The speaker's decisions go into a "Decided" list in the outline header that every agent reads and none overwrites. (24)
- The version last shown stays recoverable before a rework; don't break the running dev server without warning; commit only when asked. (25)
- Long runs report progress and stop on stalls; no slides before the concept plan is agreed. (26)
- Every existing rule gets a step that checks it: most hand corrections were rules already in rules.md that no step enforced.

## Open decisions

- A project-local copy of the old skill sits in `context-engineering/.claude/skills/course-rework/`; left untouched.
- Decided (Nov 18): one skill for creating and reworking a deck, renamed `course-build`. Step 0 states the starting point (new: sources and intent; existing: old outline, trigger, pages as a parts bin).
