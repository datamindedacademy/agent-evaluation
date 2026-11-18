---
layout: default
outline: 32
tag: 'Does it work?'
clicks: 4
practice: true
---

# Turn the complaint into a test

<!--
First, turn her complaint into a task. One surprise: another employee got the same answer and ticked it. He only needed the method in use today. Remember the two experts who disagreed in the test set part? This is where that came from: different verdicts, so fix the task.

[click] So she wrote the reference: the 2023 and the 2024 paper. A few lines of code check that the answer cites both.

[click] Then we ran it several times on the same agent: [speaker: how many runs]. It passed [speaker: how many passed].

[click] If it fails run after run, it's broken, not unlucky. Like the flaky test from the counting part: one red build is luck, red after red is a bug. [speaker: confirm it failed run after run]

[click] That answers the first question. Next: why did it fail?
-->

<!-- click 4: the loop, 36% wide like the goal slides, so its station names stay at 12px or more -->
<div v-if="$clicks >= 4" style="position: absolute; top: -0.8rem; right: 3.2rem; width: 36%"><EvalLoop uid="31" compact next="why" team /></div>

<!-- state 01: the reviewer cards of the test set slide, back grey (callback): same card, order (✓ then ✗) and glyphs; only names and quotes change -->
<div :class="{ 'dg-dim': $clicks >= 1 }" class="flex items-center gap-6 mt-2" style="transition: opacity 0.3s">
  <div class="flex flex-col gap-2" style="width: 26rem; flex: none">
    <div v-for="r in [['He', '✓ I just need the method we use today'], ['She', '✗ Misses the 2023 paper']]" :key="r[0]" class="flex items-center gap-3 px-3 py-2 rounded-lg" style="background: var(--dm-surface)">
      <svg viewBox="-14 -18 28 34" style="width: 1.6rem; flex: none"><g fill="#4a4868"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
      <div><span style="color: var(--dm-muted)">{{ r[0] }}</span> <span class="font-bold" style="color: var(--dm-muted)">{{ r[1] }}</span></div>
    </div>
  </div>
  <!-- gives way to the loop at click 4 -->
  <div class="font-bold text-lg" :style="{ color: 'var(--dm-muted)', opacity: $clicks >= 4 ? 0 : 1, transition: 'opacity 0.3s' }">Different verdicts<br>→ fix the task</div>
</div>

<!-- click 1: the task with her reference, in the reference slide's layout -->
<div v-click="1" class="flex items-start gap-6 mt-5">
  <div class="p-4 rounded-xl" :style="{ width: '25rem', flex: 'none', background: '#fff', border: '1.5px solid', borderColor: $clicks >= 2 ? 'var(--dm-card-border)' : 'var(--dm-purple)', transition: 'border-color 0.3s' }">
    <div class="cap31">THE TASK</div>
    <div class="font-bold mt-1" style="font-size: 1.15rem; line-height: 1.35">Compare the methods in our papers from 2023 to 2025</div>
    <div class="mt-3 flex items-center gap-2">
      <span class="cap31">REFERENCE</span>
      <span v-for="p in ['2023 paper', '2024 paper']" :key="p" class="px-2 py-1 rounded font-bold" style="background: var(--dm-lilac)">{{ p }}</span>
    </div>
  </div>
  <div style="margin-top: 1.4rem">
    <div class="px-4 py-3 rounded-xl text-white font-bold text-lg" style="background: var(--dm-navy)">Cites every paper in the reference?</div>
    <div class="mt-1 text-sm" style="color: var(--dm-muted)">a code check</div>
  </div>
</div>

<!-- click 2: the runs; click 3: the verdict -->
<div v-click="2" class="flex items-end gap-6 mt-5">
  <div>
    <div class="font-bold" style="font-size: 1.15rem; color: var(--dm-navy)">N runs, same agent</div>
    <div class="flex gap-2 mt-2">
      <div v-for="i in 5" :key="i" class="box31">?</div>
      <div class="self-end" style="font-size: 1.4rem; color: var(--dm-muted)">…</div>
    </div>
  </div>
  <div>
    <div class="font-bold" style="font-size: 1.15rem; color: var(--dm-muted)">? of N passed</div>
    <div v-click="3" class="mt-1 font-bold" style="font-size: 1.3rem; color: var(--dm-purple)">Fails run after run: broken, not unlucky</div>
  </div>
</div>

<style>
.cap31 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.box31 { width: 2.6rem; height: 2.6rem; border: 1.5px solid var(--dm-muted); background: var(--dm-gray); border-radius: 4px; display: flex; align-items: center; justify-content: center; color: var(--dm-muted); font-weight: 700; font-size: 1.2rem; }
</style>
