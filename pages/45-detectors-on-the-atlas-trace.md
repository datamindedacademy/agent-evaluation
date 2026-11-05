---
layout: default
outline: 45
tag: The typical mistakes, in traces
atlas: true
clicks: 4
---

# Two more detectors, on the <span class="dm-accent">2023-paper trace</span>

<!--
Back to the trace from the researcher's complaint. The 2 sources are what the search returned, and the 5 chunks are what the query then pulled out of them. Two detectors would have caught the problem before the researcher did.

[click] The first counts the distinct sources in what a search returned. Here the query returned 5 chunks, and all 5 come from one paper, so the count of different papers is 1. One paper, however many chunks, is thin evidence for a comparison, so it flags the run. This is the poor-context mistake.

[click] The second checks that a call the task needs actually happened. A comparison needs `fetch_document`, and the trace has no such call, so it flags the run. This is the skipped step, the one a check on each call can't see, because nothing is wrong with the calls that did happen. Only the calls the task really needs, not the whole sequence; more on that in Judging.

[click] The same recipe catches the rest: a step count far above the median for that kind of question, or an error span followed by business as usual.

[click] Remember what these are: they raise a flag, they don't say whether the answer was good. In cheese terms they sit between the slices: always on, telling the person doing the manual review which runs to read. And who decides pass or fail, code, another model, or a person? That is the next question.
-->

<svg class="dg mt-2" viewBox="0 0 860 300" style="max-height: 21rem">
  <g class="dg-group"><rect x="0" y="10" width="470" height="196" rx="6"/></g>
  <text x="16" y="32" class="dg-cap">THE 2023-PAPER TRACE</text>
  <g style="font-family:ui-monospace,Menlo,monospace;font-size:14px">
    <text x="20" y="64">agent.run</text>
    <text x="36" y="92">search_source</text><text x="450" y="92" text-anchor="end" style="fill:var(--dm-muted)">2 sources</text>
    <text x="36" y="120">query_source</text><text x="450" y="120" text-anchor="end" style="fill:var(--dm-muted)">5 chunks</text>
    <text x="36" y="148">answer</text><text x="450" y="148" text-anchor="end" style="fill:var(--dm-muted)">1 paper cited</text>
  </g>
  <g v-click>
    <g style="fill:var(--dm-coral);opacity:0.16"><rect x="8" y="102" width="454" height="26" rx="3"/></g>
    <g style="stroke:var(--dm-coral);stroke-width:1.5;fill:none"><rect x="8" y="102" width="454" height="26" rx="3"/></g>
    <g class="dg-ghost"><rect x="500" y="10" width="360" height="108" rx="3"/></g>
    <text x="516" y="32" class="dg-cap">DETECTOR: DISTINCT SOURCES</text>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:12px;white-space:pre">
      <text x="516" y="58">papers = {c.paper for c in chunks}</text>
      <text x="516" y="78">if len(papers) == 1: flag("1 paper")</text>
    </g>
    <text x="516" y="104" style="font-size:14px;font-weight:700;fill:var(--dm-coral)">FLAG: 5 chunks, 1 distinct paper</text>
  </g>
  <g v-click>
    <g style="stroke:var(--dm-coral);stroke-width:1.5;fill:none;stroke-dasharray:4 3"><rect x="8" y="158" width="454" height="26" rx="3"/></g>
    <text x="36" y="176" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;fill:var(--dm-coral)">fetch_document</text><text x="450" y="176" text-anchor="end" style="font-size:14px;fill:var(--dm-coral)">never called</text>
    <g class="dg-ghost"><rect x="500" y="130" width="360" height="108" rx="3"/></g>
    <text x="516" y="152" class="dg-cap">DETECTOR: REQUIRED CALL</text>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:12px;white-space:pre">
      <text x="516" y="178">if "fetch_document" not in names:</text>
      <text x="540" y="198">flag("skipped call")</text>
    </g>
    <text x="516" y="224" style="font-size:14px;font-weight:700;fill:var(--dm-coral)">FLAG: fetch_document never called</text>
  </g>
</svg>

<div v-click class="mt-1 text-center" style="color: var(--dm-muted)">The same recipe: step count far above the median · an error span, then business as usual</div>

<div v-click class="mt-3 text-center text-xl font-bold" style="color: var(--dm-purple)">Next: who decides pass or fail?</div>
