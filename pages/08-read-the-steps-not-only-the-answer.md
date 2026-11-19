---
layout: default
outline: 8
tag: 'One run'
loop: broken
clicks: 1
---

# Read the steps, not only the answer

<!--
Now the run the analyst complained about. The agent answers: "The dashboard refresh had failed, I reran it." The dashboard is still empty. But where did it go wrong? If all you kept is the answer, you can't tell.

[click] So record every run, step by step. That record is a **trace**, and each step in it, a model call or a tool call, is a **span**. The trace is what lets you see where a run went wrong, not only that it did.

Source: Arize Phoenix docs, span kinds, https://www.arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/span-kinds.
-->

<svg class="dg mt-4" viewBox="0 0 860 300" style="max-height: 23rem">
  <defs>
    <marker id="arr-08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>

  <!-- state 01: the wrong answer, a coral mark beside it -->
  <rect x="0" y="92" width="340" height="78" rx="14" style="fill:var(--dm-surface)"/>
  <text x="18" y="116" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">ANSWER</text>
  <text x="18" y="140" style="font-size:17px;font-weight:700">The dashboard refresh had failed,</text>
  <text x="18" y="160" style="font-size:17px;font-weight:700">I reran it.</text>
  <circle cx="340" cy="92" r="16" style="fill:var(--dm-coral)"/>
  <path d="M333 85 L347 99 M347 85 L333 99" style="stroke:#fff;stroke-width:3;stroke-linecap:round"/>

  <!-- click 1: the trace behind it, one span per row -->
  <g v-click="1">
    <path d="M340 140 C 390 140, 390 238, 432 238" class="dg-line-soft"/>
    <text x="424" y="26" style="font-size:18px;fill:var(--dm-purple)"><tspan style="font-weight:700">trace</tspan>: the whole run</text>
    <rect x="420" y="38" width="280" height="232" rx="6" style="fill:none;stroke:var(--dm-purple);stroke-width:1.5"/>
    <g class="dg-node">
      <rect x="436" y="52" width="248" height="42" rx="3"/>
      <rect x="436" y="106" width="248" height="42" rx="3"/>
      <rect x="436" y="160" width="248" height="42" rx="3"/>
      <rect x="436" y="214" width="248" height="42" rx="3"/>
    </g>
    <g style="font-size:17px">
      <text x="450" y="78">search</text>
      <text x="450" y="132">orchestrator: status</text>
      <text x="450" y="186">orchestrator: rerun</text>
      <text x="450" y="240">answer</text>
    </g>
    <path d="M744 73 H690" style="stroke:var(--dm-purple);stroke-width:1.5;fill:none" marker-end="url(#arr-08)"/>
    <text x="752" y="80" style="font-size:18px;fill:var(--dm-purple)"><tspan style="font-weight:700">span</tspan>: one step</text>
  </g>

</svg>
