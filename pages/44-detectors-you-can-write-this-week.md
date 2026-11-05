---
layout: default
outline: 44
tag: The typical mistakes, in traces
atlas: true
---

# Detectors you can write <span class="dm-accent">this week</span>

<!--
A smoke alarm doesn't put out the fire. It tells you to go and look. A detector is that, for traces: a few lines of code that read one trace and raise a flag. No new platform, just a script over the spans you already export.

[click] Here is a trace, step by step, with each tool call and its arguments. This one is made up to keep it short.

[click] Our first detector looks for the loop from Mistake 2. It takes each call, the tool name and its arguments, and counts how many times the same pair shows up. If one shows up three times, it flags the run.

[click] On this trace it lights up: the same search, with the same words, three times in a row. Nobody checked whether the answer was good. The detector only knows this run looks lost.

[click] That is the whole job of a detector: it doesn't judge, it tells you which traces to read first. On the next slide, two more, on our own 2023-paper trace.
-->

<svg class="dg mt-2" viewBox="0 0 860 330" style="max-height: 24rem">
  <g v-click>
    <g class="dg-group"><rect x="0" y="10" width="470" height="230" rx="6"/></g>
    <text x="16" y="32" class="dg-cap">A TRACE (MADE UP)</text>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:14px">
      <text x="20" y="66">agent.run</text>
      <text x="36" y="100">search_source(q="HfO2 ALD recipes")</text>
      <text x="36" y="134">query_source(q="HfO2 ALD 2023")</text>
      <text x="36" y="168">query_source(q="HfO2 ALD 2023")</text>
      <text x="36" y="202">query_source(q="HfO2 ALD 2023")</text>
      <text x="20" y="232">answer</text>
    </g>
  </g>
  <g v-click>
    <g class="dg-ghost"><rect x="500" y="10" width="360" height="104" rx="3"/></g>
    <text x="516" y="32" class="dg-cap">DETECTOR: REPEATED CALL</text>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:12px;white-space:pre">
      <text x="516" y="58">calls = [(s.name, s.args) for s in trace]</text>
      <text x="516" y="78">if max(Counter(calls).values()) &gt;= 3:</text>
      <text x="540" y="98">flag("same call 3 times")</text>
    </g>
  </g>
  <g v-click>
    <g style="fill:var(--dm-coral);opacity:0.16"><rect x="8" y="112" width="454" height="100" rx="3"/></g>
    <g style="stroke:var(--dm-coral);stroke-width:1.5;fill:none"><rect x="8" y="112" width="454" height="100" rx="3"/></g>
    <path d="M462 162 H496" class="dg-line" style="stroke:var(--dm-coral)"/>
    <rect x="500" y="140" width="360" height="44" rx="3" style="fill:var(--dm-coral)"/>
    <text x="516" y="168" style="font-size:16px;font-weight:700;fill:#fff">FLAG: same call 3 times, a loop</text>
  </g>
</svg>

<div v-click class="mt-2 text-center text-xl font-bold" style="color: var(--dm-purple)">A flag says: read this trace first</div>
