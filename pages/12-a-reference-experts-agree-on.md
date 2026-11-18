---
layout: default
outline: 12
tag: 'The test set'
clicks: 3
---

# A reference two experts agree on

<!--
A reference says what counts as right, and someone has to write it. Here's the trap.

[click] Two experts read the same answer to the same input. One ticks it, the other crosses it: they had different needs in mind, and nothing in the task said what right means. That's the first reason, only an expert can tell, showing up inside your test set.

[click] So here's the test for a reference: give the task to two experts, separately. Same verdict, the reference is clear. Different verdicts: fix the reference, not the agent.

[click] Written down, a reference works like the marking scheme a teacher writes before grading the first exam: two markers with the same scheme give the same mark. Now, who checks every run against it?
-->

<div class="mt-4 p-4 rounded-xl" style="width: 32rem; background: #fff; border: 1.5px solid var(--dm-purple)">
  <div class="cap12">THE TASK</div>
  <div class="font-bold mt-1 text-xl">Summarise this project report</div>
  <div class="mt-3 flex items-center gap-3" style="min-height: 2.6rem">
    <span class="cap12 whitespace-nowrap">REFERENCE</span>
    <span v-if="$clicks < 3" class="text-xl font-bold" style="color: var(--dm-muted)">?</span>
    <span v-else class="font-bold text-lg" style="color: var(--dm-purple)">what counts as right · written down</span>
  </div>
</div>

<div v-click="1" class="flex items-center gap-5 mt-8">
  <div class="p-3 rounded-xl" :class="{ 'dg-dim': $clicks >= 3 }" style="width: 11rem; background: #fff; border: 1.5px solid var(--dm-card-border); transition: opacity 0.3s">
    <div class="cap12" style="color: var(--dm-muted)">ONE ANSWER</div>
    <div class="font-bold mt-1">A summary</div>
  </div>
  <div class="text-2xl" :class="{ 'dg-dim': $clicks >= 3 }" style="color: var(--dm-muted); transition: opacity 0.3s">→</div>
  <div class="flex flex-col gap-2" style="width: 15rem">
    <div v-for="(r, i) in [['✓ good', 'var(--dm-navy)'], ['✗ not good', 'var(--dm-coral)']]" :key="i" class="flex items-center gap-3 px-3 py-2 rounded-lg" style="background: var(--dm-surface)">
      <svg viewBox="-14 -18 28 34" style="width: 1.6rem; flex: none"><g fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
      <div><span style="color: var(--dm-muted)">Expert</span> <span class="font-bold" :style="{ color: $clicks >= 3 ? 'var(--dm-navy)' : r[1] }">{{ $clicks >= 3 ? '✓ good' : r[0] }}</span></div>
    </div>
  </div>
  <div class="flex flex-col gap-3 items-start" :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
    <DmHard kind="expert" grey />
    <div v-click="2" class="font-bold text-lg">Different verdicts<br>→ fix the reference</div>
  </div>
</div>

<style>
.cap12 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
