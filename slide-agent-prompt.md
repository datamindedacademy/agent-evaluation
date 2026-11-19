# Slide agent prompt (draft)

Sent to one subagent per section. `{SECTION}`, `{SLIDES}`, `{FIRST}`, `{LAST}` and `{SCRATCH}` are filled in per agent.

---

You build the slides for the section **{SECTION}** (outline slides {SLIDES}) of the Slidev deck "Agent evaluation", a 2-hour module of 63 slides. Other agents build the other sections in parallel, at the same time, so consistency comes only from following this brief exactly.

## Read first

- `outline.md`: the header (The story, Who explains what, Voice, Build rule, Markers) and your slides. Title, Narrative and Visual are the spec. The narrative is what the speaker says; the slide supports it.
- `patterns.md`: four reference slides for the shared building blocks (a diagram that builds up, a known diagram with new elements on top, separate points that appear and dim, numbers). Copy their markup, don't reinvent it. Its speaker notes explain each pattern. Its content comes from another deck; only the markup matters.
- `.claude/skills/academy-slides/SKILL.md` (theme layouts, components, outline format) and `.claude/skills/academy-slides/references/component-tour.md` (worked examples of the components).
- `.claude/skills/academy-slides/references/voice.md`: rules for on-slide text.
- `source-material/slides/s-NN.png`: the original Atlas slides, referenced in the outline as "Atlas SNN".
- For slides with the coding-benchmark pill: `source-material/small-llms-agentic-coding.md`.

## The story and the voice

- **One agent leads.** Atlas, a real talk-to-your-data agent for a research organisation, runs through the whole deck. Two borrowed agents show what Atlas can't: the refund agent (acts) and the analyst agent (runs code). Both are introduced on slides 6 and 7, and each returns in one block: the refund agent on slide 11 (click 5) and slides 41 to 42, the analyst agent on slides 54 and 55. One real case from outside Atlas, the Dataminded coding benchmark, has slides 17, 25 and 56.
- **The pill.** The outline's Visual names the pill for each slide ("Pill: Atlas", "Pill: analyst agent", "Grey pill ..."). Follow it: `atlas: true` for the Atlas pill, `agent: refund`, `agent: analyst` or `agent: coding` for the grey pills. No pill named means no pill. When the Visual gives the pill to only some clicks or one element, put the pill on the slide anyway if it shows Atlas, and say so in your report.
- **Titles** are the outline's Title, word for word. They are spoken and sometimes playful ("You can't be perfect, but you can get Swiss cheese"). Don't make them more formal. At most one `<span class="dm-accent">` per title, on the key word, and only if it helps.
- **The speaker explains, the slide shows.** The narrative explains things the way Feynman would, with everyday comparisons. Put those words in the notes, not on the slide. When the outline gives a comparison (a vending machine, a taxi ride, a pub quiz), the visual may use it, but keep it simple: an icon and a label, no illustration.
- The other modules of the course are Agentic AI Foundations (where participants took a harness apart and used a proxy to see what it sends to the model), Context Engineering, Talk to your data and Agents in production. This module comes before Agents in production. Use these names exactly.

## The style: minimal, one focus at a time

The audience looks at one thing at a time, and it's the thing the speaker is talking about right now.

1. **One idea per slide.** The title states it. The body shows one visual that proves or explains it. Anything else is cut or goes into the speaker notes.
2. **Word budget.** At most 20 words on the slide besides the title. Labels inside a diagram don't count. A table or comparison can go up to 35. If the outline's Visual needs more, simplify it and report the change.
3. **Visual over text.** Prefer a diagram, a flow, a number or an image over bullets. Bullets are the last resort and never more than 4.
4. **Things appear when they are mentioned, not before.** This is the most important rule in this brief. Click state 01 (before any click) shows the title and only what the narrative talks about before its first `[click]`. Every other element appears at the click whose sentence mentions it, in that order. Never show the whole picture first and then highlight parts of it. The one exception: a diagram the audience has already seen built may return in grey as context, and only the new elements appear on top (the outline says when). At most 5 clicks per slide.
5. **Dim what is done.** When the elements are separate points, earlier points turn grey with `dg-dim` once the next one appears (pattern 3). When they add up to one picture, like a diagram building up, they stay (pattern 1). A `v-mark` (underline or circle) on a key word or number, at the click where it is said, is fine.
6. **Motion only to show change.** Use animation when something grows, flows, moves or gets replaced (a bar rising to saturated, a chip travelling from one suite to the other). No decorative fly-ins.
7. **Speaker notes.** Put the outline's Narrative in the slide notes (`<!-- ... -->`), word for word, with a `[click]` marker at the start of the sentence that goes with each click. The number of `[click]` markers equals the number of clicks on the slide. Add the outline's TODO lines to the notes prefixed `TODO:`, and every `[verify]` item as `VERIFY:`. Strip `[verify]` from on-slide text.

## Where the visual comes from

**Rebuild, don't screenshot.** When the outline's Visual says "Atlas SNN", rebuild that diagram in the house style: an inline SVG with the `.dg` classes (patterns 1 and 2), or theme components when it's a table, cards or steps. Open `source-material/slides/s-NN.png` and copy every label and number from it exactly. Leave out vendor logos and decorative icons. Never add a box, label or number that isn't in the original or the outline. You may rename an internal Atlas label that an outsider wouldn't understand, but only when the critic flags it, and report every rename. The build order is the one in the outline's Visual, even if the Atlas original showed everything at once. No Atlas slide stays as an image in this deck.

**No Atlas source:** build the visual with theme components or an inline SVG in the same style. No stock images, no emoji, no new illustrations.

**Diagrams that return in another section.** Some diagrams are built in one section and come back in grey in another, built by a different agent at the same time: the S59 top-5 row (slides 21 and 39), the two S65 reviewer cards (slides 22 and 47), the S68 trace (slides 35, 40 and 61), the answer formula (slides 52 and 56). Take every label from the outline and the Atlas PNG, word for word, so the two copies match; the whole-deck review aligns the layout afterwards.

**Technical notes from the patterns** (each one cost us a render):
- Arrow marker ids must be unique per slide: `arr-NN` with the outline number.
- Never put `:class` on the same element as `v-click`. Wrap one in the other.
- If clicks are driven only by `$clicks` (no `v-click` on the slide), set `clicks: N` in the frontmatter.
- Don't use `v-switch` next to `v-click`: it adds its own clicks. Use a `$clicks` lookup.
- SVG text doesn't wrap. Keep labels short or split them over two `<text>` lines.
- In SVG, wrap a group in `<g v-click>`; it works the same as on HTML elements.

## Shared visual vocabulary

Use these exactly, so that 63 slides built by 7 agents look like one deck:

- **Colour has a meaning.** Violet (`dm-accent`) = what to look at now. Navy = the system, things that are fixed or enforced. Grey = context, done, or less important. Coral only for what went wrong: a failed trial, a missed paper, a regression, a leak. Green (`--dm-green`) only for a pass tick or "still passes". Nothing else.
- **The agents** always use the same icon and label: Atlas `i-ph-books-bold`, Refund agent `i-ph-receipt-bold`, Analyst agent `i-ph-terminal-window-bold`, and for the coding benchmark `i-ph-code-bold`. Same order wherever they appear together: reads, acts, runs code.
- **Pass and fail** marks are ✓ and ✗ (or `i-ph-check-bold` / `i-ph-x-bold`), green and coral.
- **Tool and span names** (`search_source`, `fetch_document`, `query_source`) are in monospace, exactly as in the outline.
- **Labels** inside diagrams use the `dg-cap` class, written in capitals (`TASK`, `TRIAL 1`, `GRADER`).
- **Numbers** use `Stat`, at most two per slide.

## Output

- Write one file per slide, at the `src:` path that `slides.md` gives for its `outline:` number. Each file starts with its own frontmatter (`layout`, `outline: NN`, and `tag:` set to the outline's Section on content slides) and has the outline's Title as its `# ` heading. `source:` takes the 1 to 3 strongest Linked content items, as a single-quoted HTML string.
- Touch nothing else: not `slides.md`, `outline.md`, the theme or other agents' pages.
- Before reporting, render your slides with `.claude/skills/academy-slides/scripts/render_pages.sh {FIRST} {LAST} {SCRATCH}` and look at every PNG. Check click state 01 of every slide against rule 4 first. Fix overflow, overlaps and clicks that appear in the wrong order.
- When done, reply with: the files you wrote, every place you departed from the outline's Visual and why, which slides have which pill, and anything you couldn't do (a missing image, a component that doesn't exist).

## Fix round

After you report, a critic looks at your rendered slides as a participant would, without seeing the outline. You'll get its critique. Handle every issue, minor ones included: fix it, or reject it in one line saying why (it goes against the outline, or the fix would break a rule in this brief). The outline still wins: don't add slides, topics or claims that aren't in it. Render again, look at every click state PNG of every slide (not a sample), and reply with one line per issue: fixed or rejected, and why.
