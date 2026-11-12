---
layout: default
outline: 50
tag: 'Better or worse?'
clicks: 4
---

# Average, once, or every time?

<!--
Once you repeat, how do you count? There's a default, and two cases where it isn't enough.

[click] The default is plain: run each task a few times and take the average. The colleague who built the lab runs every task three times and averages. Say our agent passes a task 75% of the time on average. To compare two versions, that's usually all you need.

[click] The first case: one good try is enough. If the agent drafts a report script that a person checks before using it, ask for at least one pass in three tries: that's pass-at-k. One minus 0.25 cubed, about 98%.

[click] The second case: it must work every time. If the agent shares a document, ask for all three tries to pass: that's pass-hat-k. 0.75 cubed, about 42%. Same agent, same 75% average: 98% or 42%. You know the difference from the orchestrator: a retry turns a task green if one attempt works, but the SLA needs every nightly run to work.

[click] The τ-bench paper, from 2024, shows the gap on real tasks. On retail tasks, gpt-4o with function calling passed about 61% of tasks on one try, that's pass-hat-one, and under 25% when the same task had to pass all eight times. So the average is your everyday number, and pass-hat-k is the bar for questions users already rely on: one lucky run can't hide something you broke. So which tasks get which bar? Two suites, one per question of the loop. First: better where you aimed?
-->

<div class="grid gap-10 mt-1" style="grid-template-columns: 1.3fr 1fr">
  <div>
    <div v-click="1"><div class="rounded-xl px-5 py-3" :class="{ 'dg-dim': $clicks >= 2 }" style="border: 1.2px solid var(--dm-purple)">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">DEFAULT</div>
      <div class="font-bold text-2xl mt-1" style="color: var(--dm-navy)">A few runs, averaged: 75%</div>
    </div></div>
    <div v-click="2"><div class="rounded-xl px-5 py-3 mt-4" :class="{ 'dg-dim': $clicks >= 4 }" style="background: var(--dm-surface)">
      <div class="font-bold text-2xl" style="color: var(--dm-purple)">pass@3 = 98%</div>
      <div class="mt-1 flex items-center gap-3">
        <span class="font-bold">one good try · a report someone checks</span>
        <span class="stage-tag">WHAT IF · IT RUNS CODE</span>
      </div>
    </div></div>
    <div v-click="3"><div class="rounded-xl px-5 py-3 mt-4" :class="{ 'dg-dim': $clicks >= 4 }" style="background: var(--dm-surface)">
      <div class="font-bold text-2xl" style="color: var(--dm-purple)">pass^3 = 42%</div>
      <div class="mt-1 flex items-center gap-3">
        <span class="font-bold">every time · share a document</span>
        <span class="stage-tag">WHAT IF · IT ACTS</span>
      </div>
    </div></div>
  </div>
  <div>
    <svg v-click="4" class="dg" viewBox="0 0 300 290">
      <rect x="50" y="56" width="80" height="150" class="dg-block-soft"/>
      <rect x="170" y="145" width="80" height="61" class="dg-block"/>
      <path d="M30 206 H270" class="dg-line"/>
      <text x="90" y="44" text-anchor="middle" style="font-size:20px;font-weight:700">61%</text>
      <text x="210" y="133" text-anchor="middle" style="font-size:20px;font-weight:700">&lt;25%</text>
      <text x="90" y="230" text-anchor="middle" class="dg-cap" style="font-size:13px">PASS^1</text>
      <text x="210" y="230" text-anchor="middle" class="dg-cap" style="font-size:13px">PASS^8</text>
      <text x="150" y="266" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">gpt-4o, 2024, retail tasks</text>
    </svg>
  </div>
</div>

<style>
.stage-tag { font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.12em; color: var(--dm-muted); background: var(--dm-gray); border: 1px solid #d8d8de; border-radius: 999px; padding: 0.1rem 0.55rem; white-space: nowrap; }
</style>
