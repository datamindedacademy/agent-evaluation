---
layout: default
outline: 58
tag: 'Judging: code, LLM or human'
---

# Same agent, 98% or 42%

<!--
There are two ways to count repeats, and they give very different numbers.

[click] Say the agent passes a task 75% of the time. Ask for at least one success in three tries, that's pass-at-k: 1 minus 0.25 cubed, about 98%.

[click] Ask for all three to pass, that's pass-hat-k: 0.75 cubed, about 42%. Same agent, same task, 98% or 42%.

[click] Which one you want depends on the job. If one good answer is enough, like a code suggestion you will review, pass-at-k. If every user needs it to work every time, like a customer-facing agent, pass-hat-k.

[click] The τ-bench paper shows the gap on real tasks. On retail tasks, gpt-4o passed about 61% of tasks once, and all eight times in a row under 25%. Careful: that one is averaged over many tasks, it's not the same sum as my 75%. For a regression check, pass-hat-k is the bar: a question users liked should pass every run, so one lucky run can't hide a regression.
-->

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-2">
  <div>
    <div v-click="1">
      <div class="text-3xl font-bold mb-5" style="color: var(--dm-navy)">75% per trial</div>
      <div class="rounded-xl px-5 py-3 w-96" style="background: var(--dm-gray)">
        <div class="font-bold text-2xl" style="color: var(--dm-purple)">pass@3 = 98%</div>
        <div class="text-sm mt-1">at least 1 of 3 passes</div>
        <div v-click="3" class="text-sm mt-1 font-bold" style="color: var(--dm-purple)">One good answer is enough</div>
      </div>
    </div>
    <div v-click="2" class="rounded-xl px-5 py-3 w-96 mt-5" style="background: var(--dm-gray)">
      <div class="font-bold text-2xl" style="color: var(--dm-purple)">pass^3 = 42%</div>
      <div class="text-sm mt-1">all 3 pass: 0.75 × 0.75 × 0.75</div>
      <div v-click="3" class="text-sm mt-1 font-bold" style="color: var(--dm-purple)">Every time</div>
    </div>
  </div>
  <div>
    <svg class="dg" viewBox="0 0 300 260">
      <g v-click="4">
        <rect x="50" y="40" width="80" height="146" class="dg-block-soft"/>
        <rect x="170" y="138" width="80" height="48" class="dg-block"/>
        <path d="M30 186 H270" class="dg-line"/>
        <text x="90" y="30" text-anchor="middle" style="font-size:18px;font-weight:700">61%</text>
        <text x="210" y="128" text-anchor="middle" style="font-size:18px;font-weight:700">&lt;25%</text>
        <text x="90" y="208" text-anchor="middle" class="dg-cap">PASS^1</text>
        <text x="210" y="208" text-anchor="middle" class="dg-cap">PASS^8</text>
        <text x="150" y="240" text-anchor="middle" class="dg-note">gpt-4o, 2024, retail tasks</text>
      </g>
    </svg>
  </div>
</div>
