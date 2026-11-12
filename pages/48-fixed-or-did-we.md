---
layout: default
outline: 48
tag: 'Better or worse?'
practice: true
clicks: 4
---

# Fixed… or did we?

<!--
Back to the employee who co-wrote the 2023 paper. On 18 August the agent missed her paper. On 12 September, same question, it found both papers. Looks fixed.

[click] But look at what happened between those two dates.

[click] We changed the agent: we added the "compare papers" skill. That was our fix.

[click] And the sources changed too: 80 papers were re-chunked, because ingestion ran as usual.

[click] Remember the system picture from the first hour. We moved the agent box, and in the same weeks the environment box moved by itself. Two things moved. It's the dashboard number that moved overnight, now with a twist: you changed the transformation, and a backfill landed the same night. Which one moved the number? Here: which one found the paper?
-->

<div class="grid items-center mt-4" style="grid-template-columns: 1.9fr 1fr; gap: 1.5rem">
<div :class="{ 'dg-dim': $clicks >= 4 }">
<svg class="dg" viewBox="-10 56 580 250">
  <line x1="70" y1="130" x2="490" y2="130" class="dg-line"/>
  <text x="70" y="80" text-anchor="middle" class="dg-cap" style="font-size:15px">18 AUG</text>
  <circle cx="70" cy="130" r="22" style="fill: var(--dm-coral)"/>
  <text x="70" y="139" text-anchor="middle" style="font-size:24px;font-weight:700;fill:#fff">✗</text>
  <text x="70" y="178" text-anchor="middle" style="font-size:18px">Misses the</text>
  <text x="70" y="197" text-anchor="middle" style="font-size:18px">2023 paper</text>
  <text x="490" y="80" text-anchor="middle" class="dg-cap" style="font-size:15px">12 SEP</text>
  <circle cx="490" cy="130" r="22" style="fill: var(--dm-navy)"/>
  <text x="490" y="139" text-anchor="middle" style="font-size:24px;font-weight:700;fill:#fff">✓</text>
  <text x="490" y="178" text-anchor="middle" style="font-size:18px">Found both</text>
  <text x="490" y="197" text-anchor="middle" style="font-size:18px">papers</text>
  <g v-click="1">
    <path d="M120 100 V88 H440 V100" class="dg-line" style="stroke: var(--dm-purple)"/>
    <text x="280" y="74" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">Between these dates</text>
  </g>
  <g v-click="2">
    <circle cx="190" cy="130" r="7" style="fill: var(--dm-purple)"/>
    <path d="M190 138 V224" class="dg-line" style="stroke: var(--dm-purple)"/>
    <text x="190" y="248" text-anchor="middle" class="dg-cap" style="font-size:15px">AGENT</text>
    <text x="190" y="272" text-anchor="middle" style="font-size:18px">+ a ‘compare papers’ skill</text>
    <text x="190" y="292" text-anchor="middle" style="font-size:18px">(our fix)</text>
  </g>
  <g v-click="3">
    <circle cx="390" cy="130" r="7" style="fill: var(--dm-purple)"/>
    <path d="M390 138 V224" class="dg-line" style="stroke: var(--dm-purple)"/>
    <text x="390" y="248" text-anchor="middle" class="dg-cap" style="font-size:15px">SOURCES</text>
    <text x="390" y="272" text-anchor="middle" style="font-size:18px">80 papers</text>
    <text x="390" y="292" text-anchor="middle" style="font-size:18px">re-chunked</text>
  </g>
</svg>
</div>
<div v-click="4">
  <DmSystem uid="45" grey compact :hi="['agent', 'environment']" />
  <div class="text-center font-bold mt-3" style="font-size: 1.3rem; color: var(--dm-purple)">Two things moved</div>
</div>
</div>
