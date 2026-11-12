---
layout: default
tag: 'Does it work? · the grader'
outline: 34
clicks: 3
---

# Broken, or just unlucky?

<!--
Back to the question we started with: does it really fail, or was she unlucky? One run is one sample, and her answer was one run. Now we have everything we need. The task: compare the methods in our papers from 2023 to 2025, with its answer key, the 2023 and the 2024 paper, and a code check: does the answer cite every paper in the answer key?

[click] Run it several times on the same agent: [speaker: how many runs].

[click] Count the passes: [speaker: how many passed]. It's the flaky test from the first part: one red run might be bad luck; red run after run is a real bug. Had it passed almost every run, her answer would have been bad luck.

[click] If it fails run after run, that's not bad luck: it's broken. That answers the first question.
-->

<div class="flex items-start gap-8 mt-2">
  <div class="px-5 py-4 rounded" style="background: var(--dm-navy); color: #fff; width: 27rem; flex: none">
    <div class="cap31" style="color: #b3a7f2">TASK</div>
    <div class="mt-1 font-bold" style="font-size: 1.2rem; line-height: 1.35">Compare the methods in our papers from 2023 to 2025</div>
    <div class="cap31 mt-4" style="color: #b3a7f2">ANSWER KEY</div>
    <div class="flex gap-2 mt-2">
      <span class="chip31">2023 paper</span><span class="chip31">2024 paper</span>
    </div>
    <div class="mt-4 pt-3" style="border-top: 1px solid #36288f; font-size: 1.05rem">Cites every paper in the answer key</div>
  </div>
  <div v-click="1" class="pt-2">
    <div class="font-bold" style="font-size: 1.5rem; color: var(--dm-navy)">× N trials</div>
    <div class="flex gap-2 mt-3">
      <div v-for="i in 5" :key="i" class="box31" :style="$clicks >= 2 ? 'background: var(--dm-gray); border-color: var(--dm-muted); color: var(--dm-muted)' : ''">{{ $clicks >= 2 ? '?' : '' }}</div>
      <div class="self-end" style="font-size: 1.4rem; color: var(--dm-muted)">…</div>
    </div>
    <div class="mt-3 font-bold" style="font-size: 1.3rem; color: var(--dm-navy)" :style="{ visibility: $clicks >= 2 ? 'visible' : 'hidden' }">? of N passed</div>
    <div class="mt-1" style="font-size: 0.8rem; color: var(--dm-muted)">illustrative</div>
  </div>
</div>

<div class="flex items-center gap-8 mt-8" :style="{ visibility: $clicks >= 3 ? 'visible' : 'hidden' }">
  <div class="font-bold" style="font-size: 1.6rem; color: var(--dm-purple)">Fails run after run → broken, not unlucky</div>
  <div class="flex items-center gap-2 px-4 py-2 rounded-full" style="border: 1.5px solid var(--dm-navy); color: var(--dm-navy)">
    <div class="i-ph-list-checks-bold text-2xl" style="color: var(--dm-navy)" />
    <span class="font-bold" style="font-size: 1.1rem">Does it work?</span>
    <div class="i-ph-check-bold text-xl" style="color: var(--dm-navy)" />
  </div>
</div>

<style>
.cap31 { font-family: ui-monospace, Menlo, monospace; font-size: 0.72rem; letter-spacing: 0.14em; }
.chip31 { background: #fff; color: var(--dm-navy); border-radius: 999px; padding: 0.15rem 0.8rem; font-size: 0.95rem; font-weight: 700; }
.box31 { width: 2.6rem; height: 2.6rem; border: 1.5px solid var(--dm-lavender); border-radius: 4px; display: flex; align-items: center; justify-content: center; color: #fff; font-weight: 700; font-size: 1.2rem; transition: background 0.3s; }
</style>
