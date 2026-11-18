---
layout: default
outline: 15
tag: 'The grader'
clicks: 4
---

# One run proves nothing

<!--
Remember the third reason: same input, different output. So one run is one sample. If a task fails once, is the agent broken, or was it unlucky?

[click] Run it several times and count. A flaky test: one red run might be bad luck; red run after red run is a real bug. Say you run it four times and three pass: it isn't broken, it fails about one time in four, and that rate is what you measure.

[click] That rate is the default measure: run each task a few times and take the average. Three out of four: the agent passes this task 75% of the time. To compare two versions, that's usually all you need.

[click] Now take that 75% and ask about three fresh tries. When one good try is enough, say a script a person checks before using it, ask for at least one pass in three tries: that's pass-at-k, where k is the number of tries, here three. One minus 0.25 cubed, about 98%.

[click] When it must work every time, say sharing a document, ask for all three tries to pass: that's pass-hat-k. 0.75 cubed, about 42%. Same agent, same 75%: 98% or 42%. Be honest about the sample: four runs is tiny, so the 75% is a rough guess, and 98% and 42% are what you would get if it held. It's retries versus the SLA: a retry turns a task green if one attempt works, but the SLA needs every run. Which one you use depends on the task, and so do the reference and the grader. Four kinds of task, one slide each.
-->

<div class="mt-1"><DmHard kind="answers" grey /></div>

<div class="flex items-start gap-5 mt-6">
  <div v-for="(ok, i) in ($clicks >= 1 ? [false, true, true, true] : [false])" :key="i" class="text-center">
    <div class="run20" :style="ok ? 'border-color: var(--dm-navy); color: var(--dm-navy)' : 'border-color: var(--dm-coral); color: var(--dm-coral)'">{{ ok ? '✓' : '✗' }}</div>
    <div class="cap20 mt-1" style="color: var(--dm-muted)">run {{ i + 1 }}</div>
  </div>
  <div v-if="$clicks < 1" class="font-bold" style="font-size: 2.6rem; line-height: 3.6rem; color: var(--dm-muted)">?</div>
  <div v-else class="font-bold" style="font-size: 1.4rem; line-height: 3.6rem; color: var(--dm-navy); margin-left: 0.6rem">3 of 4 passed</div>
</div>

<div class="grid grid-cols-3 gap-5 mt-8">
  <div v-for="(c, i) in [['AVERAGE', '75%', 'the default', '', '3 ÷ 4'], ['PASS@3', '≈ 98%', 'one good try', 'when it runs code', '1 − 0.25³'], ['PASS^3', '≈ 42%', 'every time', 'when it acts', '0.75³']]" :key="i" :style="{ opacity: $clicks >= i + 2 ? 1 : 0 }">
    <div class="px-5 py-3 rounded-xl" :style="{ background: 'var(--dm-surface)', border: '1.5px solid', borderColor: $clicks === i + 2 ? 'var(--dm-purple)' : '#d8d8de', transition: 'border-color 0.3s' }">
      <div class="cap20" :style="{ color: $clicks === i + 2 ? 'var(--dm-purple)' : 'var(--dm-muted)' }">{{ c[0] }}</div>
      <div class="font-bold text-4xl mt-1" style="color: var(--dm-navy)">{{ c[1] }}</div>
      <div class="mt-1" style="color: var(--dm-muted)">{{ c[2] }}</div>
      <div class="mt-2" :style="{ visibility: c[3] ? 'visible' : 'hidden' }"><span class="stage-tag">{{ c[3] || '–' }}</span></div>
    </div>
    <div class="formula20 mt-2 text-center">{{ c[4] }}</div>
  </div>
</div>

<style>
.run20 { width: 3.6rem; height: 3.6rem; border: 2px solid; border-radius: 6px; display: flex; align-items: center; justify-content: center; font-size: 1.8rem; font-weight: 700; background: #fff; }
.cap20 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; }
.formula20 { font-family: ui-monospace, Menlo, monospace; font-size: 1rem; color: var(--dm-muted); }
.stage-tag { font-size: 0.8rem; color: var(--dm-muted); background: var(--dm-gray); border: 1px solid #d8d8de; border-radius: 999px; padding: 0.1rem 0.55rem; white-space: nowrap; }
</style>
