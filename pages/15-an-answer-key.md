---
layout: default
outline: 15
tag: 'The test set'
clicks: 4
---

# A task needs an answer key

<!--
A task is a question plus what counts as right, and real questions come without the second half.

[click] Here's the trap. Two experts read the same answer to the same question. One ticks it, the other crosses it: they had different needs in mind, and nothing in the task said what a right answer must contain. That's the first reason, only an expert can tell, showing up inside your test set.

[click] So here's the test for a task: give it to two experts, separately. Same verdict, the task is clear. Different verdicts: fix the task, not the agent.

[click] The fix is an answer key: what a right answer must contain, written by someone who knows. For a question about who works on a topic, the key is the list of people the answer has to name. It's the marking scheme a teacher writes before grading the first exam.

[click] Now the check is plain: does the answer name everyone in the key? This one names only person A, one of three: it fails, and both experts would agree. A few lines of code can check it. That's the test set: tasks sampled from real use, each with an answer key. Now, who grades the runs?
-->

<div class="flex items-start gap-6 mt-4">
  <div class="p-4 rounded-xl" :style="{ width: '29rem', background: '#fff', border: '1.5px solid', borderColor: $clicks >= 4 ? 'var(--dm-card-border)' : 'var(--dm-purple)', transition: 'border-color 0.3s' }">
    <div class="cap16">THE TASK</div>
    <div class="font-bold mt-1 text-xl">Who works on topic X?</div>
    <div class="mt-3 flex items-center gap-2" style="min-height: 2.6rem">
      <span class="cap16 whitespace-nowrap">ANSWER KEY</span>
      <span v-if="$clicks < 3" class="text-xl font-bold" style="color: var(--dm-muted)">?</span>
      <template v-else>
        <span v-for="p in ['person A', 'person B', 'person C']" :key="p" class="px-2 py-1 rounded font-bold whitespace-nowrap" style="background: var(--dm-lilac)">{{ p }}</span>
      </template>
    </div>
  </div>
  <div v-click="4" style="margin-top: 1.4rem">
    <div class="px-4 py-3 rounded-xl text-white font-bold text-lg" style="background: var(--dm-navy)">Names everyone in the key?</div>
    <div class="mt-1 text-sm" style="color: var(--dm-muted)">a code check</div>
  </div>
</div>

<div v-click="1" class="relative">
  <div class="flex items-center gap-5 mt-8">
    <div class="p-3 rounded-xl" :class="{ 'dg-dim': $clicks === 3 }" style="width: 11rem; background: #fff; border: 1.5px solid var(--dm-card-border); transition: opacity 0.3s">
      <div class="cap16" style="color: var(--dm-muted)">ONE ANSWER</div>
      <div class="font-bold mt-1">Names person A</div>
    </div>
    <div class="text-2xl" :class="{ 'dg-dim': $clicks >= 3 }" style="color: var(--dm-muted); transition: opacity 0.3s">→</div>
    <div class="flex flex-col gap-2" :class="{ 'dg-dim': $clicks >= 3 }" style="width: 15rem; transition: opacity 0.3s">
      <div v-for="r in [['✓ good', 'var(--dm-navy)'], ['✗ not good', 'var(--dm-coral)']]" :key="r[0]" class="flex items-center gap-3 px-3 py-2 rounded-lg" style="background: var(--dm-surface)">
        <svg viewBox="-14 -18 28 34" style="width: 1.6rem; flex: none"><g fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
        <div><span style="color: var(--dm-muted)">Expert</span> <span class="font-bold" :style="{ color: r[1] }">{{ r[0] }}</span></div>
      </div>
    </div>
    <div class="flex flex-col gap-3 items-start" :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
      <DmHard kind="expert" grey />
      <div v-click="2" class="font-bold text-lg">Different verdicts<br>→ fix the task</div>
    </div>
  </div>
<div v-click="4" class="absolute left-0 px-3 py-1 rounded-lg text-white font-bold" style="top: calc(100% + 0.5rem); background: var(--dm-navy)">✗ 1 of 3</div>
</div>

<style>
.cap16 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
