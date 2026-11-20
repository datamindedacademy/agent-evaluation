---
layout: default
outline: 6
tag: 'One run'
loop: broken
clicks: 2
---

# Same question, two different runs

<!--
Back to the fix you made: let's start measuring. You ask the on-call agent our question. It finds the failed job, reruns it, answers. Great.

[click] You ask again: same words, same data. This time it finds the failed job, tells you about it, and doesn't rerun it.

[click] Same input, different output. Neither run is a bug in your code. The model picks each next step with some randomness, and a small difference early on sends the run another way. So which of the two is your agent?

Source: Anthropic, Demystifying evals for AI agents, 2026-01-09, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ("Because model outputs vary between runs, we run multiple trials").
-->

<svg class="dg mt-6" viewBox="0 0 860 300" style="max-height: 22rem">
  <defs>
    <marker id="arr-06" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arr-06g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#9b9ab0"/></marker>
  </defs>

  <!-- run 1: the good run, from arrival -->
  <g>
    <text x="0" y="20" class="dg-cap" style="font-size:12px">RUN 1</text>
    <rect x="0" y="32" width="160" height="66" rx="12" style="fill:var(--dm-authentic)"/>
    <text x="14" y="54" style="font-size:14px;font-weight:700">Why is the sales</text>
    <text x="14" y="71" style="font-size:14px;font-weight:700">dashboard empty</text>
    <text x="14" y="88" style="font-size:14px;font-weight:700">this morning?</text>
    <path d="M160 65 H176" class="dg-line" marker-end="url(#arr-06)"/>
    <g class="dg-node">
      <rect x="178" y="34" width="96" height="62" rx="3"/>
      <rect x="292" y="34" width="80" height="62" rx="3"/>
      <rect x="390" y="34" width="110" height="62" rx="3"/>
      <rect x="518" y="34" width="110" height="62" rx="3"/>
      <rect x="646" y="34" width="214" height="62" rx="3"/>
    </g>
    <path d="M274 65 H290" class="dg-line" marker-end="url(#arr-06)"/>
    <path d="M372 65 H388" class="dg-line" marker-end="url(#arr-06)"/>
    <path d="M500 65 H516" class="dg-line" marker-end="url(#arr-06)"/>
    <path d="M628 65 H644" class="dg-line" marker-end="url(#arr-06)"/>
    <g style="font-size:15px;font-weight:700">
      <text x="190" y="60">search</text>
      <text x="304" y="60">query</text>
      <text x="402" y="60">orchestrator</text>
      <text x="530" y="60">orchestrator</text>
    </g>
    <g style="font-size:13px;fill:var(--dm-muted)">
      <text x="190" y="80" style="fill:var(--dm-muted)">late load</text>
      <text x="304" y="80" style="fill:var(--dm-muted)">0 rows</text>
      <text x="402" y="80" style="fill:var(--dm-muted)">ingest failed</text>
      <text x="530" y="80" style="fill:var(--dm-muted)">rerun ingest</text>
    </g>
    <text x="658" y="60" style="font-size:14px">The load failed at 02:10,</text>
    <text x="658" y="80" style="font-size:14px">I reran it, data is back.</text>
  </g>

  <!-- click 1: run 2, same steps up to the failed job, no rerun, another answer -->
  <g v-click="1">
    <text x="0" y="200" class="dg-cap" style="font-size:12px">RUN 2</text>
    <rect x="0" y="212" width="160" height="66" rx="12" style="fill:var(--dm-authentic)"/>
    <text x="14" y="234" style="font-size:14px;font-weight:700">Why is the sales</text>
    <text x="14" y="251" style="font-size:14px;font-weight:700">dashboard empty</text>
    <text x="14" y="268" style="font-size:14px;font-weight:700">this morning?</text>
    <path d="M160 245 H176" class="dg-line" marker-end="url(#arr-06)"/>
    <g class="dg-node">
      <rect x="178" y="214" width="96" height="62" rx="3"/>
      <rect x="292" y="214" width="80" height="62" rx="3"/>
      <rect x="390" y="214" width="110" height="62" rx="3"/>
    </g>
    <path d="M274 245 H290" class="dg-line" marker-end="url(#arr-06)"/>
    <path d="M372 245 H388" class="dg-line" marker-end="url(#arr-06)"/>
    <g style="font-size:15px;font-weight:700">
      <text x="190" y="240">search</text>
      <text x="304" y="240">query</text>
      <text x="402" y="240">orchestrator</text>
    </g>
    <g style="font-size:13px">
      <text x="190" y="260" style="fill:var(--dm-muted)">late load</text>
      <text x="304" y="260" style="fill:var(--dm-muted)">0 rows</text>
      <text x="402" y="260" style="fill:var(--dm-muted)">ingest failed</text>
    </g>
    <!-- the gap where the rerun was -->
    <g class="dg-ghost"><rect x="518" y="214" width="110" height="62" rx="3"/></g>
    <path d="M500 245 H516" style="stroke:#9b9ab0;stroke-width:1.2;fill:none" marker-end="url(#arr-06g)"/>
    <path d="M628 245 H644" style="stroke:#9b9ab0;stroke-width:1.2;fill:none" marker-end="url(#arr-06g)"/>
    <rect x="646" y="214" width="214" height="62" rx="3" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.4"/>
    <text x="658" y="240" style="font-size:14px">The ingest job failed</text>
    <text x="658" y="260" style="font-size:14px">at 02:10.</text>
  </g>

  <!-- click 2: the label across both runs -->
  <text v-click="2" x="430" y="158" text-anchor="middle" style="font-size:26px;font-weight:700;fill:var(--dm-purple)">Same input, different output</text>
</svg>
