---
layout: default
outline: 26
tag: 'Many tasks'
loop: broken
clicks: 1
---

# Start with ten past incidents

<!--
How do you start? Not from scratch: you already have the tasks. Every incident ticket the team closed is one. The alert or the question is the input, and what the on-call engineer wrote down as the fix is the reference.

[click] Pick ten past incidents with known fixes, of different kinds: a late load, a stuck stream, a schema change. That's your first test set. Ten is enough to start; it grows later.
-->

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.6rem">
  <defs>
    <marker id="arr-26" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- state 01: a pile of closed incident tickets, each an alert and a fix -->
  <text x="0" y="80" class="dg-cap" style="font-size:14px;fill:var(--dm-navy)">CLOSED INCIDENTS</text>
  <rect v-for="i in [4, 3, 2, 1]" :key="i" :x="i * 8" :y="130 - i * 8" width="260" height="134" rx="5" style="fill:var(--dm-navy);stroke:#fff;stroke-width:1.5"/>
  <rect x="0" y="130" width="260" height="134" rx="5" style="fill:var(--dm-navy);stroke:#fff;stroke-width:1.5"/>
  <text x="16" y="156" class="dg-cap" style="font-size:12px;fill:#b3a7f2">ALERT</text>
  <text x="16" y="180" style="font-size:16px;font-weight:700;fill:#fff">Sales dashboard empty</text>
  <path d="M16 198 H244" style="stroke:#36288f;stroke-width:1.5"/>
  <text x="16" y="220" class="dg-cap" style="font-size:12px;fill:#b3a7f2">FIX</text>
  <text x="16" y="244" style="font-size:15px;fill:#fff">Ingest load failed: rerun it</text>
  <!-- click 1: ten of different kinds become the first test set -->
  <g v-click="1">
    <path d="M300 197 H342" class="dg-line" marker-end="url(#arr-26)"/>
    <text x="356" y="14" class="dg-cap" style="font-size:14px;font-weight:700">YOUR FIRST TEST SET</text>
    <text x="368" y="38" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">INPUT</text>
    <text x="518" y="38" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">REFERENCE</text>
    <template v-for="(t, i) in tasks" :key="t">
      <rect :x="356 + (i % 2) * 262" :y="46 + Math.floor(i / 2) * 58" width="242" height="48" rx="4" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.4"/>
      <path :d="`M${506 + (i % 2) * 262} ${46.7 + Math.floor(i / 2) * 58} H${593 + (i % 2) * 262} a4 4 0 0 1 4 4 V${89.3 + Math.floor(i / 2) * 58} a4 4 0 0 1 -4 4 H${506 + (i % 2) * 262} Z`" style="fill:var(--dm-authentic)"/>
      <path :d="`M${506 + (i % 2) * 262} ${46 + Math.floor(i / 2) * 58} V${94 + Math.floor(i / 2) * 58}`" style="stroke:var(--dm-purple);stroke-width:1"/>
      <text :x="368 + (i % 2) * 262" :y="75 + Math.floor(i / 2) * 58" style="font-size:14px;font-weight:700">{{ t }}</text>
      <rect :x="518 + (i % 2) * 262" :y="61 + Math.floor(i / 2) * 58" width="62" height="7" rx="3.5" style="fill:#b3a7f2"/>
      <rect :x="518 + (i % 2) * 262" :y="74 + Math.floor(i / 2) * 58" width="42" height="7" rx="3.5" style="fill:#b3a7f2"/>
    </template>
  </g>
</svg>

<script setup>
// ten kinds of incident on the on-call agent's platform
const tasks = ['Late load', 'Stuck stream', 'Schema change', 'Disk full', 'Job timeout', 'Duplicate rows', 'Access denied', 'Late file', 'Wrong timezone', 'Queue stuck']
</script>
