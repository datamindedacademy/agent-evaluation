---
layout: default
outline: 21
tag: Designing the test set
clicks: 3
---

# Twenty tasks today beat <span class="dm-accent">two hundred next quarter</span>

<!--
How many dots do you need to start? Fewer than you think. The most common mistake is waiting: people think a test set means hundreds of tasks, so they never start.

[click] Say you wait until you have 200 tasks. That takes a quarter. Meanwhile you keep changing the agent every week, a new instruction, a new tool, and every one of those changes goes out unchecked. You are changing it blind.

[click] Now start today with 20 tasks from real failures. Anthropic suggests 20 to 50 as a good start. From week one, every change gets checked. It's like a house move: you don't need a perfect inventory, you need the first ten boxes labelled.

[click] And pick the failures by how much the user was hurt, so the first boxes are the ones that matter.
-->

<svg class="dg mt-4" viewBox="0 0 860 330" style="max-height: 26rem">
  <text v-if="$clicks >= 1" x="0" y="26" class="dg-cap" style="font-size:12px">WAIT FOR 200 TASKS</text>
  <g v-if="$clicks >= 1">
    <path d="M0 78 H820" class="dg-line" />
    <g v-for="w in 12" :key="w">
      <circle :cx="40 + (w - 1) * 66" cy="78" r="11" style="fill:none;stroke:var(--dm-coral);stroke-width:2" />
      <path :d="`M${34 + (w - 1) * 66} 72 l12 12 m0 -12 l-12 12`" style="stroke:var(--dm-coral);stroke-width:2;fill:none" />
    </g>
    <text x="40" y="120" class="dg-note" style="font-size:13px">every change goes out unchecked</text>
    <text x="820" y="120" text-anchor="end" class="dg-note" style="font-size:13px">a quarter later: test set ready</text>
  </g>
  <text v-if="$clicks >= 2" x="0" y="174" class="dg-cap" style="font-size:12px;fill:var(--dm-purple)">START WITH 20</text>
  <g v-if="$clicks >= 2">
    <path d="M0 226 H820" class="dg-line" />
    <g v-for="w in 12" :key="w">
      <circle :cx="40 + (w - 1) * 66" cy="226" r="11" style="fill:var(--dm-green)" />
      <path :d="`M${34 + (w - 1) * 66} 226 l4 4 l8 -9`" style="stroke:#fff;stroke-width:2.2;fill:none" />
    </g>
    <text x="40" y="268" class="dg-note" style="font-size:13px">every change checked, from week one</text>
  </g>
  <text v-if="$clicks >= 1" x="852" y="20" text-anchor="end" class="dg-note" style="font-size:11px">weeks, left to right</text>
  <g v-if="$clicks >= 1" class="dg-note" style="font-size:12px">
    <text x="40" y="52" text-anchor="middle">week 1</text><text x="766" y="52" text-anchor="middle">week 12</text>
  </g>
  <g v-if="$clicks >= 2" class="dg-note" style="font-size:12px">
    <text x="40" y="200" text-anchor="middle">week 1</text><text x="766" y="200" text-anchor="middle">week 12</text>
  </g>
  <text v-if="$clicks >= 3" x="430" y="318" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">Pick the ones that hurt users most</text>
</svg>
