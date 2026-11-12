---
layout: default
outline: 39
tag: 'Why?'
clicks: 4
---

# Every step, on the record

<!--
That path, recorded step by step, is a trace. You met the transcript among the five words: every message, every tool call, every result of one trial. A trace is the transcript with structure and timings. Think of the profile of a query that already ran: a tree of operators, each with its time and its row counts, so you find the one that went wrong instead of guessing.

[click] A trace is that for one agent run, from the question to the answer.

[click] It's built from spans. A span is one step with a start, an end and a label: one model call, one tool call, one search.

[click] Spans nest, like the operators under a join in a query plan, so a trace is a tree.

[click] The top span is the whole run, and everything the agent did hangs underneath it, in order. So how do you get one out of your agent?
-->

<svg class="dg mt-2" viewBox="0 0 860 310" style="max-height: 22rem">
  <g v-click>
    <g class="dg-group"><rect x="0" y="0" width="560" height="300" rx="6"/></g>
    <text x="18" y="28" class="dg-cap" style="font-size:12px">RUN</text>
    <text v-if="$clicks < 4" x="64" y="28" class="dg-note" style="font-size:14px">1 question → 1 answer</text>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="74" y="118" width="300" height="40" rx="3"/></g>
    <text x="90" y="143" style="font-size:15px">model call</text>
    <g :class="$clicks > 2 ? 'dg-dim' : ''">
      <path d="M374 138 H394" class="dg-line" style="stroke:var(--dm-purple)"/>
      <text x="402" y="134" style="font-size:16px;font-weight:700;fill:var(--dm-purple)">span = one step</text>
      <text x="402" y="154" style="font-size:14px;fill:var(--dm-purple)">start, end, label</text>
    </g>
  </g>
  <g v-click>
    <path d="M44 118 V258 M44 138 H74 M44 198 H74 M44 258 H74" class="dg-line"/>
    <g class="dg-node">
      <rect x="74" y="178" width="300" height="40" rx="3"/>
      <rect x="74" y="238" width="300" height="40" rx="3"/>
    </g>
    <text x="90" y="203" style="font-size:15px">tool call</text>
    <text x="90" y="263" style="font-size:15px">model call</text>
  </g>
  <g v-click>
    <path d="M44 84 V118" class="dg-line"/>
    <g class="dg-node"><rect x="20" y="44" width="354" height="40" rx="3"/></g>
    <text x="36" y="69" style="font-size:15px;font-weight:700">agent run <tspan class="dg-note" style="font-weight:400">(top span)</tspan></text>
    <path d="M574 44 H592 V278 H574" class="dg-line" style="stroke:var(--dm-purple);stroke-width:1.5"/>
    <path d="M592 161 H610" class="dg-line-soft"/>
    <text x="618" y="168" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">trace = the whole tree</text>
  </g>
</svg>
