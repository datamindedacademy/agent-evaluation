---
layout: default
outline: 24
clicks: 3
tag: Designing the test set
atlas: true
---

# "Is this answer right?" <span class="dm-accent">needs an answer key</span>

<!--
So how do we fix a vague task? Take the researcher's question: compare the HfO₂ recipes in our 2023 to 2025 papers. There was no single chunk to point at, so the benchmark couldn't score it.

[click] Keep the question as it is.

[click] Add what a correct answer must contain: the set of papers it has to find, say the 2023 and the 2024 one, written down by the researcher who co-wrote the 2023 paper. It's the marking scheme a teacher writes before grading. And it is also a reference solution: an answer we know passes, which proves the task can be solved.

[click] Now the check is plain: did the answer cover every paper in the set? Two experts will agree, and a code check can do it.
-->

<div class="mt-10 p-8 rounded-xl" style="background: var(--dm-surface)">
  <div class="text-3xl"><span v-mark.underline.purple="1">Compare the HfO₂ ALD recipes in our 2023–2025 papers</span></div>
  <div class="mt-8 flex items-center gap-4 text-xl">
    <span style="font-family: ui-monospace, Menlo, monospace; color: var(--dm-muted)">expected =</span>
    <span v-if="$clicks < 2" class="text-4xl font-bold" style="color: var(--dm-purple)">?</span>
    <span v-else class="flex items-center gap-3">
      <span class="px-4 py-2 rounded-lg font-bold text-xl" style="background: var(--dm-authentic); color: var(--dm-purple)">2023 paper</span>
      <span class="px-4 py-2 rounded-lg font-bold text-xl" style="background: var(--dm-authentic); color: var(--dm-purple)">2024 paper</span>
      <span class="dg-cap-html">REFERENCE SOLUTION</span>
    </span>
  </div>
</div>

<div v-click="3" class="mt-10 flex items-center gap-4 text-2xl">
  <span class="i-ph-check-bold text-4xl" style="color: var(--dm-green)" /> Cites every paper in the set
</div>

<style>
.dg-cap-html { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
