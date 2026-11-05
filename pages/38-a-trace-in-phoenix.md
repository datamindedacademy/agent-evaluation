---
layout: default
outline: 38
tag: The typical mistakes, in traces
clicks: 3
---

# What one trace looks like in <span class="dm-accent">Phoenix</span>

<!--
That's the idea, and that's the tool. Here's what one trace looks like on the Phoenix screen.

[click] On the left, the tree. The top span is the whole run, "search", and under it the steps: a retrieval from the vector database, then picking the results.

[click] Click a span and you see exactly what went in and what came out: here the query "sports" and the IDs the search returned. This is where you'll catch a search that came back with the wrong evidence.

[click] And at the top, the status, cost and latency of the whole run: the numbers we said to record for every task.
-->

<svg viewBox="0 0 1600 856" style="width: 100%; height: 19rem; border-radius: 8px">
  <image href="/tools/phoenix-trace.png" x="0" y="0" width="1600" height="856" />
  <g style="fill: none; stroke-width: 5">
    <rect v-if="$clicks >= 1" x="362" y="252" width="370" height="134" rx="8" :style="{ stroke: $clicks > 1 ? '#8e8ca3' : 'var(--dm-purple)' }" />
    <rect v-if="$clicks >= 2" x="750" y="426" width="820" height="424" rx="8" :style="{ stroke: $clicks > 2 ? '#8e8ca3' : 'var(--dm-purple)' }" />
    <rect v-if="$clicks >= 3" x="372" y="124" width="330" height="64" rx="8" style="stroke: var(--dm-purple)" />
  </g>
  <g style="font-size: 30px; font-weight: 700; fill: #fff">
    <g v-if="$clicks === 1"><rect x="362" y="396" width="330" height="48" rx="6" style="fill: var(--dm-purple)" /><text x="380" y="430">the tree of spans</text></g>
    <g v-if="$clicks === 2"><rect x="750" y="370" width="430" height="48" rx="6" style="fill: var(--dm-purple)" /><text x="768" y="404">what went in, what came out</text></g>
    <g v-if="$clicks === 3"><rect x="712" y="132" width="380" height="48" rx="6" style="fill: var(--dm-purple)" /><text x="730" y="166">cost and latency per run</text></g>
  </g>
</svg>
