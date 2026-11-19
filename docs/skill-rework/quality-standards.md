# Quality standards for course decks

Status (Nov 18): agreed. Sources: `standards-from-feedback.md` (F1–F26, the speaker's own words, Nov 10–18, two decks) and `standards-from-talk.md` (T1–T16, Katie Dill, Stripe, "How to scale intent, quality, and artistry with AI"). Quotes and dates are in those files.

Changes from draft 1: the standards describe the deck, not the process (the process items moved to `plan.md`, "How we work"). Choices that differ between decks are no longer settled by the latest deck: the skill keeps a default and each deck records its choice in its outline header. Each standard says where it came from: **both decks**, **one deck** (AP = Agents in production, AE = Agent evaluation) or **talk**.

## What a good deck is

A participant who did the earlier modules can follow the whole talk, retell it, and use what they learned; the speaker can tell it in their own words; and it looks made with care, not assembled. The seven qualities below spell that out. Each has tests a reviewer can answer with yes or no, or with a list.

### 1. Coherent: one story the participant can retell

- The participant can retell the talk in one sentence per part, and say which question each part answers and what it trades off. (F7, both decks; T12)
- Each concept is explained on one slide; anywhere else it gets at most one spoken line. A second explanation is a defect. (F2, both decks, raised 7 times)
- At most three threads run through the deck (the recurring picture, the example, a carried comparison), and each is named in the outline header. (T14; the deck chooses how many, see "Deck choices")
- The whole picture and the why come before the parts. (F5, both decks)

### 2. Clear: every slide teaches one thing

- After each slide a newcomer can say in one sentence what they learned. (rules.md story 5)
- No idea, term or tool name appears before the slide that explains it. (F5, both decks)
- The title reads in one pass: no wordplay, nothing to decode. (F15, both decks; style varied, see "Deck choices")
- One term per concept, used everywhere. (F17, AE)
- A comparison stays only when it carries something the plain sentence can't. (F16, AE)
- For the three questions a participant is most likely to ask in a part, the slide or note where each arises answers it. (T5)

### 3. Grounded: principles land on something real

- One example runs through the deck, introduced once; no parallel examples. (F8, both decks)
- Every principle is named, with its term, and lands on the example within the same step. (F6, AE)
- Every fact, number and anecdote is a lesson the audience can reuse; decorative history and one-team specifics go. (F9, AE)
- Nothing about the team's work is invented: every claim traces to a source the speaker gave, and slides say only what the system really does. (F18, both decks)
- No client names or internal links anywhere; open-source tech is named where it helps. (F19, both decks)

### 4. Visual and readable from the back of the room

- A crowded slide is split or simplified, never shrunk; a text-only slide becomes a drawing when a drawing can carry the idea. (F11, both decks)
- No run of slides with the same box layout; real screenshots break the run wherever they show the point. (F12, both decks)
- A screenshot fills most of the slide, with no caption under it; the source goes in the notes. (F13, AP)
- Things appear when they are said; nothing is visible before the notes mention it. (rules.md slide 4)

### 5. Crafted: every detail is a decision

- The reviewer can name the reason for every element, colour and click. (T13)
- The last review on the final render lists fine-finish fixes: alignment, spacing, arrow ends, label consistency, click timing. (T6)
- Each review names at least one thing that follows every rule and is still weak, or says there is none. (T10)
- The few slides that carry the talk are named in the outline header and get several design variants before the speaker picks one. (F14, AP; T15)
- There are two or three moments the audience doesn't see coming. (T14)

### 6. The speaker's own

- The outline header states the course's promise and its point of view (what we believe, what we advise against) in the speaker's words. Test: list the slides that could appear unchanged in another company's deck on the topic. (T1, T8)
- The speaker can tell every slide from the slides and notes in their own words; slides are not written to be read alone. (F20, AE; T4)
- Titles, terms and choices the speaker dictated appear exactly as dictated. (F24, AE)
- The deck keeps its promise, judged separately from the mechanical checks: which slides deliver it? (T2)

### 7. Lean: it fits the slot

- The main line fits the time slot. (F10, AE)
- Repeats and filler are cut; a dense part may grow into more slides if repeats elsewhere go ("cut repeats, split substance"). (F3, F10, both decks)
- A review lists cuts before additions, and an addition names what it replaces. (F3, both decks; T11)

## Deck choices: a default in the skill, the choice in each outline header

These differed between decks, so no deck's choice becomes the rule. The outline header records the deck's choice in a "Deck choices" section, and every agent follows it.

| Choice | Skill default | AP | AE (Nov 18) |
|---|---|---|---|
| Threads | Up to three, named | Anchor map plus the real agent | One: the loop at the start and the end |
| Goal and remember slides | One of each per section | Per section | At part boundaries only |
| Example | One running example, real where possible | The team's real agent | A simple generic agent; real learnings as short moments |
| Step shape | Beats: what can go wrong, under the hood, solved, remember | Beats | Problem, principle, how, from our work |
| Title style | Plain, states the point | Statement titles, then plain | Plain |
| Callbacks | Allowed, listed in the header, grey with the new part in colour | Yes | None |

## Decided (Nov 18)

All standards kept, including the single-deck and talk ones. The deck choices defaults are right. Applied in `~/.claude/skills/course-build/references/rules.md` and the briefs.
