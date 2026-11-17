---
layout: default
outline: 28
tag: 'Why?'
practice: true
clicks: 4
---

# Trace every run

<!--
Why did it fail? Her verdict says what she thought, not how the agent got there. For that, the team records every run as a trace. You met the transcript among the five words: every message, every tool call, every result of one trial. A trace is that transcript with structure and timings. Think of the profile of a query that already ran: a tree of operators, each with its time and its row counts, so you find the one that went wrong instead of guessing.

[click] A trace is built from spans. A span is one step with a start, an end and a label: one model call, one tool call, one search.

[click] Spans nest, like the operators under a join in a query plan, so a trace is a tree: the top span is the whole run, and everything the agent did hangs underneath it, in order.

[click] To collect them, the team uses Phoenix, a tracing tool from Arize that you can run yourself, the same tool you'll use in the lab. The agent runs as before. An instrumentation library wraps the model calls and tool calls and emits a span for each, over OpenTelemetry, a standard way to ship traces, so Phoenix doesn't care which framework or model you use. Phoenix stores them and shows you the tree: what went in and out of each step, the cost and the time.

[click] Use it to understand a failure, step by step. It doesn't run your agent and it doesn't decide pass or fail. Now let's open her trace.
-->

<svg class="dg mt-4" viewBox="0 0 860 300" style="max-height: 22rem">
  <defs>
    <marker id="arr-29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- the span tree -->
  <g v-click="1">
    <g class="dg-node"><rect x="60" y="100" width="210" height="40" rx="3"/></g>
    <text x="76" y="125" style="font-size:16px">model call</text>
    <g :class="$clicks >= 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
      <path d="M270 120 H288" class="dg-line" style="stroke:var(--dm-purple)"/>
      <text x="296" y="116" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">span = one step</text>
      <text x="296" y="138" style="font-size:16px;fill:var(--dm-purple)">start, end, label</text>
    </g>
  </g>
  <g v-click="2">
    <g class="dg-node"><rect x="20" y="30" width="250" height="40" rx="3"/></g>
    <text x="36" y="55" style="font-size:16px;font-weight:700">agent run <tspan class="dg-note" style="font-weight:400">(top span)</tspan></text>
    <path d="M40 70 V220 M40 120 H60 M40 170 H60 M40 220 H60" class="dg-line"/>
    <g class="dg-node">
      <rect x="60" y="150" width="210" height="40" rx="3"/>
      <rect x="60" y="200" width="210" height="40" rx="3"/>
    </g>
    <text x="76" y="175" style="font-size:16px">tool call</text>
    <text x="76" y="225" style="font-size:16px">model call</text>
    <path d="M20 256 V264 H270 V256" class="dg-line" style="stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="145" y="290" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">trace = the whole tree</text>
  </g>
  <!-- how the team collects them -->
  <g v-click="3">
    <g class="dg-node">
      <rect x="500" y="10" width="340" height="56" rx="3"/>
      <rect x="500" y="100" width="340" height="56" rx="3"/>
      <rect x="500" y="200" width="340" height="56" rx="3"/>
    </g>
    <text x="516" y="32" class="dg-cap" style="font-size:13px">YOUR AGENT</text>
    <text x="516" y="55" style="font-size:16px;font-weight:700">Runs as before</text>
    <path d="M670 66 V96" class="dg-line" marker-end="url(#arr-29)"/>
    <text x="516" y="122" class="dg-cap" style="font-size:13px">INSTRUMENTATION</text>
    <text x="516" y="145" style="font-size:16px;font-weight:700">One span per step</text>
    <path d="M670 156 V196" class="dg-line" marker-end="url(#arr-29)"/>
    <text x="682" y="182" class="dg-note" style="font-size:14px">OpenTelemetry</text>
    <text x="516" y="222" class="dg-cap" style="font-size:13px">PHOENIX</text>
    <text x="516" y="245" style="font-size:16px;font-weight:700">Stores and shows the tree</text>
    <path d="M500 228 C 400 228, 330 270, 276 262" class="dg-line-soft" marker-end="url(#arr-29)"/>
  </g>
</svg>

<div v-click="4" class="mt-3 text-center text-xl font-bold" style="color: var(--dm-purple)">Use it to understand a failure, step by step</div>
