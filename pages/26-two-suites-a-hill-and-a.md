---
layout: default
outline: 26
tag: Designing the test set
atlas: true
---

# One suite to climb, <span class="dm-accent">one to keep green</span>

<!--
Not all tasks play the same role, so keep two suites.

[click] The capability suite is a hill to climb. It holds hard tasks the agent mostly fails today, so it starts low and gives you something to improve.

[click] The regression suite is a gate. First the word: a regression is something that used to work and now doesn't, because of a change you made somewhere else. Fix a squeaky door and the window stops closing. Say we fix how Atlas compares papers and a plain "find a paper" question starts failing: that is a regression. So the gate holds tasks the agent already does well, it should sit near 100%, and any drop means something broke.

[click] A task that passes reliably graduates to the gate. In Atlas, "Misses the 2023 paper" starts on the hill. After the compare-papers fix, it joins the 41 questions researchers were happy with, which are the regression suite, re-run on every change. Keep that number, 41: it comes back.

[click] And if the whole hill turns green, the suite is saturated: it can't tell you anything new, and you need harder tasks. A climbing wall you can already top has nothing left to teach.
-->

<div class="grid items-start mt-4" style="grid-template-columns: 1fr 210px 1fr">
  <div v-click="1">
    <div class="dg-cap-html">CAPABILITY · PASS RATE</div>
    <div class="mt-3 h-6 rounded" style="background: var(--dm-surface)">
      <div class="h-6 rounded" :style="{ width: $clicks >= 4 ? '100%' : '20%', background: $clicks >= 4 ? 'var(--dm-green)' : 'var(--dm-purple)', transition: 'width 1s, background 1s' }" />
    </div>
    <div class="mt-2 text-sm" style="color: var(--dm-muted)">a hill to climb</div>
    <div v-click="4" class="mt-2 text-sm font-bold" style="color: var(--dm-muted)">saturated: write harder tasks</div>
  </div>
  <div />
  <div v-click="2">
    <div class="dg-cap-html">REGRESSION · PASS RATE</div>
    <div class="mt-3 h-6 rounded" style="background: var(--dm-surface)"><div class="h-6 rounded" style="width: 97%; background: var(--dm-green)" /></div>
    <div class="mt-2 text-sm" style="color: var(--dm-muted)">a gate that stays green</div>
  </div>
</div>

<div v-click="2" class="mt-7 flex flex-wrap items-center justify-center gap-x-4 gap-y-1 text-base whitespace-nowrap">
  <span class="dg-cap-html">REGRESSION</span>
  <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">find a paper <span style="color: var(--dm-green)">✓</span></span>
  <span style="color: var(--dm-muted)">→ after the compare fix →</span>
  <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">find a paper <span style="color: var(--dm-coral)">✗</span></span>
  <span class="text-sm" style="color: var(--dm-muted)">illustrative</span>
</div>

<div v-click="3" class="grid items-center mt-5" style="grid-template-columns: 1fr 210px 1fr">
  <div />
  <div class="relative" style="height: 90px">
    <div class="absolute text-xs text-center w-full" style="top: 0; color: var(--dm-purple)">graduates</div>
    <div class="absolute w-full text-center text-3xl" style="top: 14px; color: var(--dm-purple)">→</div>
    <div v-if="$clicks >= 3" class="chip-travel absolute px-2 py-1 rounded-lg text-xs font-bold whitespace-nowrap" style="top: 50px; background: var(--dm-authentic); color: var(--dm-purple)">Misses the 2023 paper</div>
  </div>
  <div class="p-2 rounded-lg text-sm" style="border: 1.5px solid var(--dm-purple)"><span class="dg-cap-html">ATLAS</span><br>41 questions users were happy with</div>
</div>

<style>
.dg-cap-html { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.14em; color: var(--dm-purple); }
.chip-travel { animation: chip-travel 1s ease-in-out forwards; }
@keyframes chip-travel { from { left: 0; } to { left: 62px; } }
</style>
