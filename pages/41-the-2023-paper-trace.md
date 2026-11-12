---
layout: default
outline: 41
tag: 'Why?'
practice: true
---

# Where the 2023 paper got lost

<!--
Now our own. Back to the employee who co-wrote the 2023 paper. Her feedback reached us through our user test of 18 August, as a row in the test's sheet: the question, her comment "Misses the 2023 paper", and a trace id. The sheet tells us what she thought; the trace tells us why the agent got there, so we follow the id.

[click] The run starts, and `search_source` finds 2 sources.

[click] Then `query_source` pulls 5 chunks out of them, and all 5 come from one 2024 paper. Five chunks look like plenty, but there's no variety: the model was handed one paper and wrote about one paper.

[click] Then the answer, citing 1 paper. And look at what isn't there: `fetch_document`, the tool that reads a whole paper, was never called. A comparison across papers needs it, and every call that did happen was fine.

[click] It's the query profile again: the result was wrong, and the profile shows where. Two things went wrong here, not one: the evidence was thin, and a step the task needed never happened. Two causes need two fixes. Three mistakes show up in traces again and again. Ours shows two of them: thin evidence, and a call that never happened. The third needs a long run, and ours was short. First: the model answers from what it was given.
-->

<svg class="dg mt-4" viewBox="0 0 860 330" style="max-height: 24rem">
  <defs>
    <marker id="arr-38" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the sheet row: what she thought -->
  <text x="0" y="40" class="dg-cap" style="font-size:12px">USER TEST · 18 AUG</text>
  <rect x="0" y="50" width="470" height="28" style="fill:var(--dm-surface)"/>
  <g style="font-size:13px;fill:var(--dm-muted)">
    <text x="10" y="69" style="fill:var(--dm-muted)">#</text>
    <text x="40" y="69" style="fill:var(--dm-muted)">Question</text>
    <text x="250" y="69" style="fill:var(--dm-muted)">Comment</text>
    <text x="386" y="69" style="fill:var(--dm-muted)">trace_id</text>
  </g>
  <rect x="0" y="78" width="470" height="62" style="fill:#e9edff;stroke:var(--dm-lilac)"/>
  <text x="10" y="103" style="font-size:14px;fill:var(--dm-muted)">12</text>
  <text x="40" y="103" style="font-size:14px">Compare the methods in our</text>
  <text x="40" y="124" style="font-size:14px">papers from 2023 to 2025</text>
  <circle cx="256" cy="98" r="5" style="fill:var(--dm-coral)"/>
  <text x="268" y="103" style="font-size:14px">Misses the</text>
  <text x="268" y="124" style="font-size:14px">2023 paper</text>
  <text x="386" y="103" style="font-size:14px;font-weight:700;fill:var(--dm-purple);font-family:ui-monospace,Menlo,monospace">7f3a…c2</text>
  <text x="0" y="172" style="font-size:16px;fill:var(--dm-muted)">What she thought.</text>
  <!-- the trace panel: same geometry on "Mistake 1" (query_source row) and "Catch it without reading" (whole) -->
  <g v-click>
    <path d="M454 99 H496" class="dg-line" style="stroke:var(--dm-purple);stroke-width:1.5" marker-end="url(#arr-38)"/>
    <text x="500" y="40" class="dg-cap" style="font-size:12px">PHOENIX · TRACE 7f3a…c2</text>
    <rect x="500" y="50" width="360" height="224" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="516" y="80" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">agent.run</text>
    <text x="532" y="114" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">search_source</text>
    <text x="844" y="114" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">2 sources</text>
  </g>
  <g v-click>
    <text x="532" y="148" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">query_source</text>
    <text x="844" y="148" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">5 chunks</text>
    <text x="548" y="172" style="font-size:14px;fill:var(--dm-coral)">all 5 from one 2024 paper</text>
  </g>
  <g v-click>
    <g class="dg-ghost"><rect x="524" y="188" width="328" height="34" rx="3"/></g>
    <text x="532" y="210" style="font-size:14px;font-family:ui-monospace,Menlo,monospace;text-decoration:line-through;fill:var(--dm-muted)">fetch_document</text>
    <text x="844" y="210" text-anchor="end" style="font-size:14px;font-weight:700;fill:var(--dm-coral)">never called</text>
    <text x="532" y="250" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">answer</text>
    <text x="844" y="250" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">1 paper cited</text>
  </g>
  <g v-click>
    <text x="500" y="302" style="font-size:16px;fill:var(--dm-navy)">Why the agent got there.</text>
    <text x="500" y="324" style="font-size:13px;fill:var(--dm-muted)">two things went wrong</text>
  </g>
</svg>
