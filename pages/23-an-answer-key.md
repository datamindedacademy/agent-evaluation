---
layout: default
outline: 23
tag: 'Does it work? · the test set'
clicks: 4
practice: true
---

# If two experts disagree, the task is broken

<!--
Her question has no single chunk to point at, so the benchmark couldn't score it. And there's a second problem: a task is only useful if everyone agrees what passing means.

[click] The same answer, one method from a 2024 paper, got a tick from one employee, who just needed the method in use today, and a cross from another: "Misses the 2023 paper". They read the same question with different needs in mind, and nothing in the task said what a right answer must contain. So here's the test for a task: give it to two experts, separately. Same verdict, the task is clear. Different verdicts, fix the task, not the agent.

[click] So how do we fix this one? Keep the question as it is.

[click] Then write down what a right answer must contain: the set of papers it has to find, written by the employee who co-wrote the 2023 paper. It's the marking scheme a teacher writes before grading the first exam. And it proves the task can be solved.

[click] Now the check is plain: does the answer cite every paper in the set? Two experts agree on that, and a few lines of code can check it. One last tip: if an agent scores zero over many trials, check the task first. Anthropic found tasks in a public coding benchmark that needed a file path the task never gave. A broken task looks exactly like a weak agent.
-->

<div v-click="1">
  <div :class="{ 'dg-dim': $clicks >= 2 }" class="flex items-center gap-5 mt-2">
    <div class="p-3 rounded-xl" style="width: 13rem; background: #fff; border: 1.5px solid var(--dm-navy)">
      <div class="cap20" style="color: var(--dm-muted)">THE ANSWER</div>
      <div class="font-bold mt-1">One method, from a 2024 paper</div>
    </div>
    <div class="text-2xl" style="color: var(--dm-muted)">→</div>
    <div class="flex flex-col gap-2" style="flex: 1">
      <div v-for="r in [['✓', 'good', 'I just need the method we use today', 'var(--dm-navy)'], ['✗', 'not good', 'Misses the 2023 paper', 'var(--dm-coral)']]" :key="r[1]" class="flex items-center gap-3 px-3 py-2 rounded-lg" style="background: var(--dm-surface)">
        <svg viewBox="-14 -18 28 34" style="width: 1.6rem; flex: none"><g fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
        <div><span style="color: var(--dm-muted)">Employee</span> <span class="font-bold" :style="{ color: r[3] }">{{ r[0] }} {{ r[1] }}:</span> {{ r[2] }}</div>
      </div>
    </div>
  </div>
  <div :class="{ 'dg-dim': $clicks >= 2 }" class="mt-2 font-bold" style="margin-left: 15.5rem">Same verdict, on their own? <span style="color: var(--dm-coral)">✗</span></div>
</div>

<div class="flex items-start gap-6 mt-6">
  <div v-click="2"><div class="p-4 rounded-xl" :style="{ width: '24rem', background: '#fff', border: '1.5px solid', borderColor: $clicks >= 4 ? 'var(--dm-card-border)' : 'var(--dm-purple)' }">
    <div class="cap20">THE TASK</div>
    <div class="font-bold mt-1 text-lg">Compare the methods in our papers from 2023 to 2025</div>
    <div v-if="$clicks < 3" class="mt-2" style="font-family: ui-monospace, Menlo, monospace; color: var(--dm-muted)">expected = ?</div>
    <div v-else class="mt-2 flex items-center gap-2">
      <span class="cap20">ANSWER KEY</span>
      <span class="px-2 py-1 rounded font-bold" style="background: var(--dm-lilac)">2023 paper</span>
      <span class="px-2 py-1 rounded font-bold" style="background: var(--dm-lilac)">2024 paper</span>
      <span class="px-2 py-1 rounded font-bold" style="background: var(--dm-lilac)">…</span>
    </div>
  </div></div>
  <div v-click="4" style="margin-top: 1.6rem">
    <div class="px-4 py-3 rounded-xl text-white font-bold text-lg" style="background: var(--dm-navy)">Cites every paper in the set ✓</div>
    <div class="mt-1 text-sm" style="color: var(--dm-muted)">a code check</div>
  </div>
</div>

<style>
.cap20 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
