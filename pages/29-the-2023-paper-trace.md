---
layout: default
outline: 29
tag: 'Why?'
practice: true
clicks: 5
---

# Where the 2023 paper got lost

<!--
Back to her row in the sheet from the beta tester sessions: her cross, and next to it a trace id. The sheet tells us what she thought; the trace will tell us why the agent got there, so we follow the id.

[click] Here is her trace in Phoenix. At the top, the whole run.

[click] The run starts: `search_source` picks where to look and finds 2 sources [speaker: what a source is].

[click] Then `query_source` pulls 5 chunks out of them, and all 5 come from one 2024 paper. Five chunks look like plenty, but there's no variety: the model was handed one paper and wrote about one paper.

[click] Then the answer, citing 1 paper. And look at what isn't there: `fetch_document`, the tool that reads a whole paper, was never called. A comparison across papers needs it, and every call that did happen was fine.

[click] That's what the profile is for: the result was wrong, and the trace shows where. Two things went wrong: the evidence was thin, and a step the task needed never happened. Everything after built on that: the fifth reason, errors compound. Two causes, so two names and two checks.
-->

<svg class="dg mt-4" viewBox="0 0 860 330" style="max-height: 24rem">
  <defs>
    <marker id="arr-30" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the sheet of the beta tester sessions, as built on "Users find what the benchmark can't": same columns, other rows grey, her row lit -->
  <text x="0" y="40" class="dg-cap" style="font-size:12px">BETA TESTER SESSION · 18 AUG</text>
  <rect x="0" y="50" width="440" height="34" style="fill:var(--dm-surface)"/>
  <text x="14" y="72" class="dg-cap" style="font-size:13px;font-weight:700">QUESTION</text>
  <text x="214" y="72" class="dg-cap" style="font-size:13px;font-weight:700">VERDICT</text>
  <text x="324" y="72" class="dg-cap" style="font-size:13px;font-weight:700">TRACE ID</text>
  <g v-for="r in 2" :key="r">
    <line x1="0" :y1="84 + r * 40" x2="440" :y2="84 + r * 40" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
    <rect x="14" :y="58 + r * 40" width="170" height="10" rx="5" style="fill:#e2e1ea"/>
    <rect x="214" :y="58 + r * 40" width="80" height="10" rx="5" style="fill:#e2e1ea"/>
    <rect x="324" :y="58 + r * 40" width="90" height="10" rx="5" style="fill:#e2e1ea"/>
  </g>
  <!-- her row: the coral cross, and the trace id lit -->
  <rect x="0" y="168" width="440" height="40" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2.5"/>
  <rect x="14" y="183" width="170" height="10" rx="5" style="fill:#c4c3d0"/>
  <path d="M218 180 L234 196 M234 180 L218 196" style="stroke:var(--dm-coral);stroke-width:4;stroke-linecap:round"/>
  <text x="324" y="193" style="font-size:15px;font-weight:700;fill:var(--dm-purple);font-family:ui-monospace,Menlo,monospace">7f3a…c2</text>
  <text x="0" y="302" style="font-size:16px;fill:var(--dm-muted)">What she thought.</text>
  <!-- the trace panel: same geometry, grey, on "Turn each mistake into a check" -->
  <g v-click="1">
    <path d="M408 188 H496" class="dg-line" style="stroke:var(--dm-purple);stroke-width:1.5" marker-end="url(#arr-30)"/>
    <text x="500" y="40" class="dg-cap" style="font-size:12px">PHOENIX · TRACE 7f3a…c2</text>
    <rect x="500" y="50" width="360" height="224" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="516" y="80" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">agent.run</text>
  </g>
  <g v-click="2">
    <text x="532" y="114" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">search_source</text>
    <text x="844" y="114" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">2 sources</text>
  </g>
  <g v-click="3">
    <text x="532" y="148" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">query_source</text>
    <text x="844" y="148" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">5 chunks</text>
    <text x="548" y="172" style="font-size:14px;fill:var(--dm-coral)">all 5 from one 2024 paper</text>
  </g>
  <g v-click="4">
    <g class="dg-ghost"><rect x="524" y="188" width="328" height="34" rx="3"/></g>
    <text x="532" y="210" style="font-size:14px;font-family:ui-monospace,Menlo,monospace;text-decoration:line-through;fill:var(--dm-muted)">fetch_document</text>
    <text x="844" y="210" text-anchor="end" style="font-size:14px;font-weight:700;fill:var(--dm-coral)">never called</text>
    <text x="532" y="250" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">answer</text>
    <text x="844" y="250" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">1 paper cited</text>
  </g>
  <g v-click="5">
    <text x="500" y="302" style="font-size:16px;fill:var(--dm-navy)">Why the agent got there.</text>
    <text x="500" y="324" style="font-size:13px;fill:var(--dm-muted)">two things went wrong</text>
  </g>
</svg>

<div v-click="5" class="flex justify-end" style="margin-top: -1.4rem"><DmHard kind="steps" grey /></div>
