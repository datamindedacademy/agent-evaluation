---
layout: default
outline: 45
tag: 'Why?'
practice: true
clicks: 4
---

# Catch it without reading

<!--
Back to our trace, with two detectors that would have caught it before she did. A detector is a few lines of code that read one trace and raise a flag. No new platform, just a script over the spans you already collect. Think of a row-count anomaly check on a load: it doesn't fix the data, it tells you which load to look at.

[click] The first counts the distinct sources in what came back. Five chunks, one paper: the count is 1. One paper is thin evidence for a comparison, so it flags the run. That's poor context.

[click] The second checks that a call the task needs actually happened. A comparison needs `fetch_document`, the trace has none, so it flags the run. That's the missing call, the one a check on each call can't see.

[click] Remember the taxi: the answer, then the key stops. This is that key stop, now caught in a trace. Check only the calls the task really needs, never the whole sequence.

[click] The same approach gives you the repeated-call check from long tasks, and a step count far above the median. And remember what these are: they raise a flag, they don't say whether the answer was good. In cheese terms they belong to the third slice, production monitoring: always on, pointing an engineer at the runs worth reading first.
-->

<svg class="dg mt-2" viewBox="0 -18 860 290" style="max-height: 21rem">
  <!-- callback: the 2023-paper trace panel, grey, same geometry shifted left by 500 and up by 40 -->
  <g transform="translate(-500 -40)">
    <text x="500" y="40" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">PHOENIX · TRACE 7f3a…c2</text>
    <rect x="500" y="50" width="360" height="224" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.2"/>
    <g style="font-size:14px">
      <text x="516" y="80" style="font-family:ui-monospace,Menlo,monospace;fill:var(--dm-muted)">agent.run</text>
      <text x="532" y="114" style="font-family:ui-monospace,Menlo,monospace;fill:var(--dm-muted)">search_source</text>
      <text x="844" y="114" text-anchor="end" style="fill:var(--dm-muted)">2 sources</text>
      <text x="532" y="148" style="font-family:ui-monospace,Menlo,monospace;fill:var(--dm-muted)">query_source</text>
      <text x="844" y="148" text-anchor="end" style="fill:var(--dm-muted)">5 chunks</text>
      <text x="548" y="172" style="fill:var(--dm-muted)">all 5 from one 2024 paper</text>
      <text x="532" y="210" style="font-family:ui-monospace,Menlo,monospace;text-decoration:line-through;fill:var(--dm-muted)">fetch_document</text>
      <text x="844" y="210" text-anchor="end" style="fill:var(--dm-muted)">never called</text>
      <text x="532" y="250" style="font-family:ui-monospace,Menlo,monospace;fill:var(--dm-muted)">answer</text>
      <text x="844" y="250" text-anchor="end" style="fill:var(--dm-muted)">1 paper cited</text>
    </g>
    <g class="dg-ghost"><rect x="524" y="188" width="328" height="34" rx="3"/></g>
    <g v-click="1">
      <rect x="520" y="128" width="336" height="54" rx="3" style="fill:none;stroke:var(--dm-coral);stroke-width:2"/>
      <path d="M856 150 H880 V83 H898" style="stroke:var(--dm-coral);stroke-width:1.5;fill:none"/>
    </g>
    <g v-click="2">
      <rect x="520" y="184" width="336" height="42" rx="3" style="fill:none;stroke:var(--dm-coral);stroke-width:2"/>
      <path d="M856 205 H898" style="stroke:var(--dm-coral);stroke-width:1.5;fill:none"/>
    </g>
  </g>
  <g v-click="1">
    <g class="dg-ghost"><rect x="400" y="0" width="316" height="86" rx="3"/></g>
    <text x="414" y="22" class="dg-cap" style="font-size:12px">DETECTOR: DISTINCT SOURCES</text>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:13px">
      <text x="414" y="48">papers = {c.paper for c in chunks}</text>
      <text x="414" y="70">if len(papers) == 1: flag("1 paper")</text>
    </g>
    <text x="400" y="110" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">FLAG: 5 chunks, 1 paper</text>
  </g>
  <g v-click="2">
    <g class="dg-ghost"><rect x="400" y="138" width="316" height="86" rx="3"/></g>
    <text x="414" y="160" class="dg-cap" style="font-size:12px">DETECTOR: REQUIRED CALL</text>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:13px">
      <text x="414" y="186">if "fetch_document" not in names:</text>
      <text x="438" y="208">flag("skipped call")</text>
    </g>
    <text x="400" y="248" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">FLAG: fetch_document never called</text>
  </g>
</svg>

<div class="flex items-end justify-between" style="margin-top: -1.4rem">
  <div v-click="4" class="text-xl font-bold" style="color: var(--dm-purple)">A flag says: read this run first</div>
  <div v-click="3" class="flex items-end gap-3" style="width: 47%">
    <div class="i-ph-taxi-bold text-3xl" style="color: var(--dm-muted)" />
    <!-- the taxi from "Check the answer, then the key steps", half size and grey; only the required stop is new -->
    <svg class="dg" viewBox="0 0 330 76" style="flex: 1; min-width: 0">
      <g transform="translate(0 6) scale(0.5)" style="opacity:0.55">
        <circle cx="10" cy="44" r="8" fill="#080635"/>
        <path d="M18 44 C 70 100, 120 100, 175 70 S 260 30, 315 78 S 420 106, 475 76 S 530 56, 552 44" class="dg-line" style="stroke-width:3"/>
        <path d="M560 10 V56" class="dg-line" style="stroke-width:3"/>
        <path d="M560 10 L586 20 L560 30 z" fill="#080635"/>
      </g>
      <text x="280" y="54" text-anchor="middle" class="dg-note" style="font-size:14px">answer</text>
      <circle cx="157.5" cy="45" r="6" style="fill:var(--dm-purple)"/>
      <text x="157.5" y="72" text-anchor="middle" style="font-size:14px;font-weight:700;fill:var(--dm-purple)">required stop</text>
    </svg>
  </div>
</div>
