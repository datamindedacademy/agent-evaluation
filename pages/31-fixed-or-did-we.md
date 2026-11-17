---
layout: default
outline: 31
tag: 'Better or worse?'
practice: true
clicks: 4
---

# Was it the fix, or the data?

<!--
On 18 August the agent missed her paper. On 12 September, with the compare papers skill, same question, it found both. Looks fixed. But think of a dashboard number that moved overnight: before you celebrate, you ask what changed.

[click] Between those dates two things changed. We changed the agent: the skill. And the sources changed by themselves: 80 papers were re-chunked, because ingestion ran as usual. The fourth reason, everything moves, in our own data. Which one found the paper?

[click] So we did what the first part said: pin, freeze, repeat, record. The agent is code: every run records its commit. The sources are data: we snapshot them, and every test names its snapshot.

[click] Then re-run both versions, v13, the agent before the skill, and v14, with it, on the same snapshot, several times each [speaker: how many runs each]. Old fails, new passes, same data: the fix worked.

[click] And every result carries a label: the question, the agent commit, the snapshot, the trace, the verdict. You keep the same metadata for every pipeline run. The first three let you reproduce it, the trace explains it, the verdict judges it: her cross in a session, the code check in a re-run. Fixed. But did we break anything?
-->

<div class="grid gap-x-8 gap-y-4 mt-3" style="grid-template-columns: 1.15fr 1fr">

<div :class="$clicks >= 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<svg class="dg" viewBox="0 0 480 150">
  <!-- before and after, one question -->
  <path d="M40 48 H440" class="dg-line"/>
  <text x="40" y="20" text-anchor="middle" class="dg-cap" style="font-size:13px">18 AUG</text>
  <circle cx="40" cy="48" r="14" style="fill:var(--dm-coral)"/>
  <text x="40" y="54" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✗</text>
  <text x="26" y="84" style="font-size:14px;fill:var(--dm-coral)">misses the 2023 paper</text>
  <text x="440" y="20" text-anchor="middle" class="dg-cap" style="font-size:13px">12 SEP</text>
  <circle cx="440" cy="48" r="14" style="fill:var(--dm-navy)"/>
  <text x="440" y="54" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✓</text>
  <text x="454" y="84" text-anchor="end" style="font-size:14px;fill:var(--dm-navy)">found both papers</text>
  <!-- what changed in between -->
  <g v-click="1">
    <rect x="10" y="100" width="225" height="48" rx="4" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="22" y="119" class="dg-cap" style="font-size:13px">AGENT</text>
    <text x="22" y="139" style="font-size:14px;fill:var(--dm-purple)">+ "compare papers" skill</text>
    <rect x="245" y="100" width="225" height="48" rx="4" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="257" y="119" class="dg-cap" style="font-size:13px">SOURCES</text>
    <text x="257" y="139" style="font-size:14px;fill:var(--dm-purple)">80 papers re-chunked</text>
  </g>
</svg>
</div>

<div :class="$clicks >= 2 ? 'dg-dim' : ''" class="flex items-end" style="transition: opacity 0.3s">
<div v-click="1" class="pb-2"><DmHard kind="moves" grey /></div>
</div>

<svg class="dg" viewBox="0 0 480 120">
  <!-- pin: both versions by commit -->
  <g v-click="2">
    <text x="0" y="16" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">PIN</text>
    <text x="0" y="56" style="font-size:16px;font-weight:700">v13</text>
    <text x="40" y="56" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">agent@a3f9c21</text>
    <text x="0" y="104" style="font-size:16px;font-weight:700">v14</text>
    <text x="40" y="104" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">agent@e71b04d</text>
  </g>
  <!-- repeat: several runs each (marks illustrative) -->
  <g v-click="3">
    <text x="187" y="16" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">REPEAT</text>
    <g v-for="(x, i) in [200, 234, 268]" :key="i">
      <circle :cx="x" cy="51" r="13" style="fill:var(--dm-coral)"/>
      <text :x="x" y="57" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">✗</text>
      <circle :cx="x" cy="99" r="13" style="fill:var(--dm-navy)"/>
      <text :x="x" y="105" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">✓</text>
    </g>
    <text x="292" y="57" style="font-size:16px;fill:var(--dm-muted)">…</text>
    <text x="292" y="105" style="font-size:16px;fill:var(--dm-muted)">…</text>
    <text x="320" y="57" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">misses it</text>
    <text x="320" y="105" style="font-size:16px;font-weight:700;fill:var(--dm-navy)">finds both</text>
  </g>
</svg>

<div class="flex flex-col gap-5">
<div v-click="2">
  <div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-muted)">SNAPSHOT · SAME FOR BOTH</div>
  <div class="mt-2 px-4 py-1 text-center" style="border: 1.5px solid var(--dm-purple); border-radius: 999px; background: var(--dm-authentic); color: var(--dm-purple); font-family: ui-monospace, Menlo, monospace; font-size: 14px">sources@snapshot-20260910</div>
</div>
<div v-click="4" class="w-full px-3 py-3" style="border: 1.5px solid var(--dm-purple); border-radius: 6px; background: var(--dm-authentic)">
  <div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-muted)">RECORD</div>
  <div class="mt-1 font-bold" style="font-size: 1.05rem; color: var(--dm-purple); white-space: nowrap">Question · Agent · Snapshot · Trace · Verdict</div>
</div>
</div>

</div>
