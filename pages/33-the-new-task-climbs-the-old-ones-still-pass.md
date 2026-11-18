---
layout: default
outline: 33
tag: 'Improve it'
loop: better
clicks: 1
---

# The new task climbs, the old ones still pass

<!--
On the on-call agent: the late-load question climbs the hill, from failing to passing.

[click] And the old incidents in the gate still pass, every one, several trials each. Better where you aimed, nothing else broke; now you merge, and you can answer the analyst.
-->

<svg class="dg mt-6" viewBox="0 0 860 236" style="max-height: 16rem">
  <defs>
    <marker id="arr-33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- state 01: the hill row -->
  <text x="0" y="52" class="dg-cap" style="font-size:16px;font-weight:700">HILL</text>
  <path d="M70 62 C 90 62, 98 30, 112 30 C 124 30, 128 62, 140 62 Z" style="fill:var(--dm-surface);stroke:var(--dm-muted);stroke-width:1.5"/>
  <text x="180" y="54" style="font-size:22px;font-weight:700">late load</text>
  <rect x="340" y="28" width="110" height="38" rx="19" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2"/>
  <text x="395" y="53" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-coral)">fail</text>
  <path d="M460 47 H520" class="dg-line" marker-end="url(#arr-33)"/>
  <rect x="530" y="28" width="110" height="38" rx="19" style="fill:var(--dm-purple)"/>
  <text x="585" y="53" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">pass</text>

  <!-- click 1: the gate row, every old incident passes, several trials each -->
  <g v-click="1">
    <line x1="0" y1="100" x2="860" y2="100" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
    <text x="0" y="152" class="dg-cap" style="font-size:16px;font-weight:700;fill:var(--dm-navy)">GATE</text>
    <rect x="72" y="118" width="8" height="52" style="fill:var(--dm-navy)"/>
    <rect x="128" y="118" width="8" height="52" style="fill:var(--dm-navy)"/>
    <rect x="68" y="112" width="72" height="8" style="fill:var(--dm-navy)"/>
    <g v-for="(x, i) in [196, 260, 324, 388, 452, 516, 580, 644, 708]" :key="i">
      <circle :cx="x" cy="140" r="14" style="fill:var(--dm-navy)"/>
      <path :d="`M${x - 7} 140 l5 5 l9 -10`" style="fill:none;stroke:#fff;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round"/>
      <g v-for="k in 3" :key="k" style="fill:none;stroke:var(--dm-navy);stroke-width:2;stroke-linecap:round;stroke-linejoin:round">
        <path :d="`M${x - 20 + (k - 1) * 14} 176 l3 3 l6 -7`"/>
      </g>
    </g>
    <text x="196" y="210" class="dg-note" style="font-size:14px">each task, several trials</text>
  </g>
</svg>

