---
layout: default
outline: 20
tag: 'Why?'
clicks: 6
---

# Trace every run

<!--
Second station: why? The score says a task failed; it doesn't say where. For that you record every run as a trace. You met the transcript among the five words: every message, every tool call, every result of one trial. A trace is that transcript with structure and timings. Think of the profile of a query that already ran: a tree of operators, each with its time and its row counts, so you find the one that went wrong instead of guessing.

[click] A trace is built from spans. A span is one step with a start, an end and a label: one model call, one tool call, one search.

[click] Spans nest, like the operators under a join in a query plan, so a trace is a tree: the top span is the whole run, and everything the agent did hangs underneath it, in order.

[click] To collect them you need a tracing tool, and the agent itself runs as before.

[click] An instrumentation library wraps the model calls and tool calls and emits a span for each, over OpenTelemetry, a standard way to ship traces, so the tool doesn't care which framework or model you use.

[click] Phoenix, from Arize, stores the spans and shows the tree. It's one you can run yourself, and it's the one you'll use in the lab.

[click] Here's what that looks like, from Phoenix's own docs: the tree on the left, and for each step what went in and what came out, with its cost and time. Use it to understand a failure, step by step. It doesn't run your agent and it doesn't decide pass or fail.
-->

<svg v-if="$clicks < 6" class="dg mt-4" viewBox="0 0 860 300" style="max-height: 22rem">
  <defs>
    <marker id="arr-20" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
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
  <!-- how you collect them -->
  <g v-click="3">
    <g class="dg-node"><rect x="500" y="10" width="340" height="56" rx="3"/></g>
    <text x="516" y="32" class="dg-cap" style="font-size:13px">YOUR AGENT</text>
    <text x="516" y="55" style="font-size:16px;font-weight:700">Runs as before</text>
  </g>
  <g v-click="4">
    <path d="M670 66 V96" class="dg-line" marker-end="url(#arr-20)"/>
    <g class="dg-node"><rect x="500" y="100" width="340" height="56" rx="3"/></g>
    <text x="516" y="122" class="dg-cap" style="font-size:13px">INSTRUMENTATION</text>
    <text x="516" y="145" style="font-size:16px;font-weight:700">One span per step</text>
  </g>
  <g v-click="5">
    <path d="M670 156 V196" class="dg-line" marker-end="url(#arr-20)"/>
    <text x="682" y="182" class="dg-note" style="font-size:14px">OpenTelemetry</text>
    <g class="dg-node"><rect x="500" y="200" width="340" height="56" rx="3"/></g>
    <text x="516" y="222" class="dg-cap" style="font-size:13px">PHOENIX</text>
    <text x="516" y="245" style="font-size:16px;font-weight:700">Stores and shows the tree</text>
    <path d="M500 228 C 400 228, 330 270, 276 262" class="dg-line-soft" marker-end="url(#arr-20)"/>
  </g>
</svg>

<template v-else>
<svg viewBox="350 100 1250 756" class="mx-auto mt-2" style="display: block; height: 21rem; width: auto; aspect-ratio: 1250 / 756; border-radius: 8px">
  <defs>
    <linearGradient id="fade-20" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
  </defs>
  <image href="/tools/phoenix-trace.png" x="0" y="0" width="1600" height="856" />
  <rect x="350" y="816" width="1250" height="40" fill="url(#fade-20)" />
  <g style="fill: none; stroke-width: 5; stroke: var(--dm-purple)">
    <rect x="362" y="252" width="370" height="134" rx="8" />
    <rect x="750" y="426" width="820" height="424" rx="8" />
  </g>
  <g style="font-size: 30px; font-weight: 700; fill: #fff">
    <rect x="362" y="396" width="330" height="48" rx="6" style="fill: var(--dm-purple)" /><text x="380" y="430">the tree of spans</text>
    <rect x="1110" y="730" width="430" height="48" rx="6" style="fill: var(--dm-purple)" /><text x="1128" y="764">what went in, what came out</text>
  </g>
</svg>
<div class="mt-3 text-center text-xl font-bold" style="color: var(--dm-purple)">Use it to understand a failure, step by step</div>
</template>
