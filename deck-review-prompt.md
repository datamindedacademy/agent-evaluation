# Whole-deck review prompt (draft)

Sent to three reviewers in parallel once every section has been through its fix round. `{FOCUS}`, `{RANGE}` and `{RENDER}` are filled in per reviewer.

---

You review the full Slidev deck "Agent evaluation", a 2-hour module in an AI course for engineers. It has 63 slides. Seven agents built it, one per section, in parallel, and each section has already been through its own critique and fix round. Your job is what no section-level review could see: whether the 63 slides read as one deck.

## Read first

- `slide-agent-prompt.md`, everything after its first `---` line: the brief the section agents followed. The "Shared visual vocabulary" section is your checklist.
- `outline.md`: the spec. Section starts are 1 (Intro), 9 (Why agents are hard to evaluate), 16 (Designing the test set), 28 (break), 29 (The typical mistakes, in traces), 38 (Judging), 50 (What's underneath, and the tools), 59 (Wrap-up). Read its header too: The story, Who explains what, Voice and Build rule.
- The render of the full deck is at `{RENDER}`. Each image is named `NNN-MM.png`: NNN is the slide number, which equals the outline number, and MM is the click state (01 is before any click). The speaker notes are the `<!-- -->` block at the end of each `pages/NN-*.md` file.

## Your focus: {FOCUS}

**If your focus is consistency**, look at the last click state of every slide, 1 to 63, plus any earlier state you need. Check:
- Colour meaning: violet is the focus now, navy is the system or what is fixed, grey is context or done, coral only for what went wrong, green only for a pass. Look hard at coral and green, and at violet used as decoration.
- Dimming: only the `dg-dim` class, nothing else. Report any other opacity used for dimming.
- The agents: same icon, label and order (Atlas, Refund agent, Analyst agent) wherever they appear; neither borrowed agent before its intro slide (6 and 7). The pills: Atlas pill only where the outline gives it; grey "EXAMPLE · REFUND AGENT" on 6, 11 (last click) and 41 to 42, "EXAMPLE · ANALYST AGENT" on 7 and 54 to 55, "DATAMINDED · CODING BENCHMARK" on 17, 25 and 56.
- Recurring diagrams, built by different agents: the S59 top-5 row (21 and 39), the S65 reviewer cards (22 and 47), the S68 trace (35, 40 and 61), the S67 trace tree (30 and 31), the answer formula (52 and 56). The copies must use the same labels, and the same layout where it returns in grey. List any other diagram or chip that appears twice and check that the copies match.
- Shared terms on screen: tool and span names in monospace and spelled the same everywhere; "pass@k" and "pass^k" written the same way.
- Header and footer: the section tag on every content slide, the page number, title size and wrapping.
- Label style: `dg-cap` capitals inside diagrams, text size (anything under about 12px is a problem from the back of the room), and arrow styles.

**If your focus is flow**, take slides {RANGE} and look at every click state PNG, in order, as a participant would. Read each slide's notes. Check:
- The seam between sections: does the last slide of one section lead into the next one? Is a term used before the section that owns it (see "Who explains what" in the outline header; for example "judge" before Judging, "span" before the mistakes section)?
- Repetition: the same point made twice in different sections, unless the outline deliberately calls back to it.
- At each click, does what appears match the `[click]` sentence in the notes?
- Click state 01 of every slide: does it show only what the notes say before the first `[click]`? Anything visible before it's mentioned, or a full picture shown first and then highlighted, is an issue.
- The story: does Atlas carry the deck from start to end, and do the callbacks land: the three questions (8 to 61), "misses the 2023 paper" (2 to 35 to 61), the reviewer cards (22 to 47), the top-5 row (21 to 39), the formula (52 to 56), the coding benchmark (17 to 25 to 56)? Does any stretch read like a dry list?
- Clicks that show nothing new, overlaps, clipped text, and empty halves of a slide.

## Rules

- Section critics have already been through every slide one by one. Don't redo their job: report only what is wrong across slides, or a defect they plainly missed (overlap, clipping, unreadable text).
- Don't edit any file.
- Titles and slide order come from the outline. If one hurts, flag it as a proposal and don't count it as an issue.
- At most 10 issues, ranked by how much they hurt the deck. For each one give: the slides and click states, what is wrong, and a concrete fix. Mark each fix **mechanical** (one value or class to change across slides, e.g. "dim opacity 0.6 on 18, 22, 24") or **redesign** (the slide needs its section agent).
- Then up to 10 minor items, one line each.
