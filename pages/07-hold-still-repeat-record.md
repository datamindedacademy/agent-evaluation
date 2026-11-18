---
layout: default
outline: 7
tag: 'Measuring'
clicks: 4
---

# Freeze what you can, repeat the rest, record it all

<!--
Three moves: freeze what you can, repeat the rest, record it all. Say you change the prompt on Monday, and on Tuesday the score is up. Your change, the new documents, or luck? The answer is old: change one thing, keep the rest still, repeat, and write it down. So go box by box and ask: can I hold this still?

[click] Two boxes you own outright, so you fix them: the input is your test set, and the agent you pin to a commit and an exact model version, the way you pin a package version.

[click] The environment, mostly: a snapshot of the data, or a test copy of the system the agent changes. Like a table you query as of a date. Choosing the test set, pinning the agent, snapshotting the world: that's "freeze what you can".

[click] What you can't hold still, like the model's randomness or an API you don't own, you handle by running the whole trial several times and counting how often it passes.

[click] And record everything: the transcript of every run and what it ran on, so afterwards you can tell what changed. Freezing makes a number trustworthy, but only about the tasks you wrote. No single check sees everything. So you stack them.
-->

<DmSystem uid="07" grey :hi="[[], ['input', 'agent'], ['environment'], [], []][$clicks]" style="max-height: 24rem">
  <text x="-24" y="-28" style="font-size:24px;font-weight:700">Can I hold it still?</text>
  <g v-click="1">
    <text x="280" y="164" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 1 ? 'purple' : 'navy'});font-weight:700`">PIN</text>
    <text x="280" y="188" style="font-size:17px">commit + model version</text>
    <text x="0" y="164" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 1 ? 'purple' : 'navy'});font-weight:700`">CHOOSE</text>
    <text x="0" y="188" style="font-size:17px">the test set</text>
  </g>
  <g v-click="2">
    <text x="564" y="226" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 2 ? 'purple' : 'navy'});font-weight:700`">SNAPSHOT</text>
    <text x="564" y="252" style="font-size:17px">the data, or</text>
    <text x="564" y="276" style="font-size:17px">a test copy of what it changes</text>
  </g>
  <!-- repeat: the whole trial as a stack of cards, two more behind it -->
  <g v-click="3" :style="`fill:none;stroke:var(--dm-${$clicks === 3 ? 'purple' : 'lilac'});stroke-width:1.6;stroke-dasharray:8 6`">
    <rect x="-10" y="2" width="876" height="314" rx="8"/>
    <path d="M-2 2 V-6 H874 V308 H866" style="stroke-dasharray:none"/>
    <path d="M6 -6 V-14 H882 V300 H874" style="stroke-dasharray:none"/>
    <text x="882" y="-26" text-anchor="end" style="stroke:none;font-size:17px;fill:var(--dm-navy)"><tspan class="dsy-cap" :style="`fill:var(--dm-${$clicks === 3 ? 'purple' : 'navy'});font-weight:700`">REPEAT</tspan><tspan dx="12">several trials, then count</tspan></text>
  </g>
  <g v-click="4">
    <rect x="0" y="334" width="860" height="40" rx="8" :style="`fill:none;stroke:var(--dm-${$clicks === 4 ? 'purple' : 'lilac'});stroke-width:1.6`"/>
    <text x="18" y="360" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 4 ? 'purple' : 'navy'});font-weight:700`">RECORD</text>
    <text x="118" y="360" style="font-size:17px">every run: the transcript + what it ran on</text>
  </g>
</DmSystem>

<style>
/* the grey picture dims its lines; the box labels stay readable */
.dg.dsy .dsy-box.dsy-g text { fill: var(--dm-navy); }
</style>
