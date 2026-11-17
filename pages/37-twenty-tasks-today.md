---
layout: default
outline: 37
tag: 'Backup'
clicks: 3
---

# Twenty tasks today

<!--
How many tasks do you need to start? Fewer than you think. The most common mistake is waiting: a test set sounds like hundreds of tasks, so nobody starts.

[click] Say you wait until you have 200 tasks. That takes a quarter. Meanwhile the agent keeps changing every week, a new instruction, a new tool, and every one of those changes goes out unchecked. You are changing it blind.

[click] Now start today with twenty tasks from real failures. From week one, every change gets checked. It's how you start data tests on a new pipeline: you don't wait for a complete set of quality rules before the first not-null check goes in.

[click] And pick the failures by how much the user was hurt, so the first tasks are the ones that matter.
-->

<svg class="dg mt-4" viewBox="0 0 860 330" style="max-height: 24rem">
  <g v-if="$clicks >= 1">
    <text x="0" y="22" class="dg-cap" style="font-size:13px">WAIT FOR 200 TASKS</text>
    <g class="dg-note" style="font-size:13px"><text x="40" y="52" text-anchor="middle">week 1</text><text x="766" y="52" text-anchor="middle">week 12</text></g>
    <path d="M0 78 H820" class="dg-line" />
    <g v-for="w in 12" :key="w">
      <circle :cx="40 + (w - 1) * 66" cy="78" r="12" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2" />
      <path :d="`M${34 + (w - 1) * 66} 72 l12 12 m0 -12 l-12 12`" style="stroke:var(--dm-coral);stroke-width:2;fill:none" />
    </g>
    <text x="40" y="122" style="font-size:15px;fill:var(--dm-coral)">every change goes out unchecked</text>
    <text x="820" y="122" text-anchor="end" class="dg-note" style="font-size:15px">a quarter later: test set ready</text>
  </g>
  <g v-if="$clicks >= 2">
    <text x="0" y="172" class="dg-cap" style="font-size:13px">START WITH 20</text>
    <g class="dg-note" style="font-size:13px"><text x="40" y="202" text-anchor="middle">week 1</text><text x="766" y="202" text-anchor="middle">week 12</text></g>
    <path d="M0 228 H820" class="dg-line" />
    <g v-for="w in 12" :key="w">
      <circle :cx="40 + (w - 1) * 66" cy="228" r="12" style="fill:var(--dm-navy)" />
      <path :d="`M${34 + (w - 1) * 66} 228 l4 4 l8 -9`" style="stroke:#fff;stroke-width:2.2;fill:none" />
    </g>
    <text x="40" y="272" style="font-size:15px;fill:var(--dm-navy)">every change checked, from week one</text>
  </g>
  <text v-if="$clicks >= 3" x="430" y="322" text-anchor="middle" style="font-size:22px;font-weight:700;fill:var(--dm-purple)">Pick the ones that hurt users most</text>
</svg>
