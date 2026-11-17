---
layout: default
outline: 42
tag: 'Backup'
clicks: 3
---

# A trace in Phoenix

<!--
Here's what one trace looks like on the Phoenix screen, the tracing tool from the Why? part; this one comes from Phoenix's own docs, not from the knowledge agent.

[click] On the left, the tree of spans. A span is one step with a start, an end and a label. The top span is the whole run, "search", and under it the steps: a retrieval from a vector database, then picking the results. The spans come from an instrumentation library that wraps the model and tool calls and ships a span for each over OpenTelemetry, a standard way to ship traces, so Phoenix doesn't care which framework or model you use.

[click] Click a span and you see exactly what went in and what came out: here the query "sports" and the IDs the search returned. This is where you'd catch a search that came back with the wrong evidence, like the five chunks from one paper.

[click] And at the top, the status, cost and latency of the whole run: fields for every result's label. This demo run shows zero; on the knowledge agent that field holds the real price of the run.
-->

<svg viewBox="350 100 1250 756" class="mx-auto" style="display: block; height: 23rem; width: auto; aspect-ratio: 1250 / 756; border-radius: 8px">
  <defs>
    <linearGradient id="fade-65" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
  </defs>
  <image href="/tools/phoenix-trace.png" x="0" y="0" width="1600" height="856" />
  <rect x="350" y="816" width="1250" height="40" fill="url(#fade-65)" />
  <g style="fill: none; stroke-width: 5">
    <rect v-if="$clicks >= 1" x="362" y="252" width="370" height="134" rx="8" :style="{ stroke: $clicks > 1 ? '#8e8ca3' : 'var(--dm-purple)' }" />
    <rect v-if="$clicks >= 2" x="750" y="426" width="820" height="424" rx="8" :style="{ stroke: $clicks > 2 ? '#8e8ca3' : 'var(--dm-purple)' }" />
    <rect v-if="$clicks >= 3" x="372" y="124" width="330" height="64" rx="8" style="stroke: var(--dm-purple)" />
  </g>
  <g style="font-size: 30px; font-weight: 700; fill: #fff">
    <g v-if="$clicks === 1"><rect x="362" y="396" width="330" height="48" rx="6" style="fill: var(--dm-purple)" /><text x="380" y="430">the tree of spans</text></g>
    <g v-if="$clicks === 2"><rect x="1110" y="730" width="430" height="48" rx="6" style="fill: var(--dm-purple)" /><text x="1128" y="764">what went in, what came out</text></g>
    <g v-if="$clicks === 3"><rect x="712" y="132" width="380" height="48" rx="6" style="fill: var(--dm-purple)" /><text x="730" y="166">cost and latency per run</text></g>
  </g>
</svg>
