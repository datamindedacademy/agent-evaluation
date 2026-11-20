---
layout: default
outline: 30
tag: 'Improve it'
loop: why
clicks: 3
---

# Read the failures, note the first mistake, count

<!--
The benchmark says four of ten fail. Which fix? Remember the prompt line we added on Monday, by feel?

[click] Don't guess. Do **error analysis**: open the failed traces one by one and note the first thing that went wrong in each. Only the first: errors compound, and what comes after the first slip is often just its echo.

[click] Then count. Three times the search found the wrong runbook page, once the query had a wrong date filter. Now you know where to start.

[click] Phoenix helps with the reading: you mark each trace and filter on your marks. The counting you do yourself, in a sheet or in a few lines of code.

Sources: Hamel Husain, Evals FAQ, https://hamel.dev/blog/posts/evals-faq/ ("focus on noting the first failure observed in a trace, as upstream errors can cause downstream issues"). Phoenix, annotating in the UI, https://arize.com/docs/phoenix/tracing/how-to-tracing/feedback-and-annotations/annotating-in-the-ui; filter expressions, https://arize.com/docs/phoenix/tracing/how-to-tracing/filter-expressions.
TODO: [speaker: "first mistake" (the deck's word) or Hamel's "first failure"?] [speaker: a real Phoenix screenshot of the traces list, later].
-->

<svg class="dg mt-2" viewBox="0 0 860 330" style="max-height: 22rem">
  <!-- four failed traces; each card: header with a coral cross, four spans as a small tree -->
  <g v-for="(t, i) in [
    { spans: ['search', 'orchestrator: status', 'orchestrator: rerun', 'answer'], first: 0 },
    { spans: ['search', 'orchestrator: status', 'orchestrator: rerun', 'answer'], first: 0 },
    { spans: ['search', 'SQL query', 'orchestrator: status', 'answer'], first: 1 },
    { spans: ['search', 'orchestrator: status', 'orchestrator: rerun', 'answer'], first: 0 }
  ]" :key="i" :transform="`translate(${10 + i * 214} 6)`">
    <rect x="0" y="0" width="196" height="186" rx="6" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.2"/>
    <text x="14" y="26" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">FAILED TRACE</text>
    <path d="M168 14 L180 26 M180 14 L168 26" style="stroke:var(--dm-coral);stroke-width:3;stroke-linecap:round"/>
    <path d="M18 44 V164" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
    <g v-for="(s, j) in t.spans" :key="j">
      <path :d="`M18 ${58 + j * 32} H26`" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
      <rect x="26" :y="46 + j * 32" width="158" height="24" rx="3"
        :style="$clicks >= 1 && j === t.first
          ? 'fill:#fff;stroke:var(--dm-coral);stroke-width:2.5'
          : 'fill:var(--dm-surface);stroke:none'"/>
      <text x="36" :y="63 + j * 32"
        :style="$clicks >= 1 && j === t.first ? 'font-size:14px;font-weight:700;fill:var(--dm-coral)'
          : $clicks >= 1 && j > t.first ? 'font-size:14px;fill:var(--dm-muted);opacity:0.55'
          : 'font-size:14px'">{{ s }}</text>
    </g>
  </g>
  <!-- click 1: the legend for the coral span -->
  <g v-click="1">
    <rect x="10" y="206" width="22" height="14" rx="3" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2.5"/>
    <text x="42" y="218" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">first mistake</text>
    <text x="160" y="218" style="font-size:16px;fill:var(--dm-muted)">the rest is its echo</text>
  </g>
  <!-- click 2: the tally -->
  <g v-click="2">
    <text x="10" y="262" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">wrong runbook page</text>
    <text x="226" y="263" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">×3</text>
    <path d="M276 246 V268 M288 246 V268 M300 246 V268" style="stroke:var(--dm-purple);stroke-width:3;stroke-linecap:round"/>
    <text x="10" y="304" style="font-size:20px;fill:var(--dm-muted)">wrong date filter</text>
    <text x="226" y="305" style="font-size:20px;fill:var(--dm-muted)">×1</text>
    <path d="M276 288 V310" style="stroke:var(--dm-muted);stroke-width:3;stroke-linecap:round"/>
  </g>
  <!-- click 3: Phoenix helps with the reading -->
  <g v-click="3">
    <rect x="560" y="246" width="290" height="62" rx="31" style="fill:var(--dm-surface)"/>
    <image href="/tools/phoenix.svg" x="578" y="257" width="40" height="40"/>
    <text x="630" y="276" style="font-size:18px;font-weight:700">Phoenix</text>
    <text x="630" y="297" style="font-size:17px;fill:var(--dm-muted)">annotate · filter</text>
  </g>
</svg>
