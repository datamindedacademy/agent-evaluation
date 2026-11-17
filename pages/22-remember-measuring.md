---
layout: default
outline: 22
tag: 'Measuring'
clicks: 4
---

# Remember: measuring any agent

<!--
One sentence for the first part: an agent is hard to measure for five reasons, so you stack checks, and every check is a test set and a grader, run several times and counted.

[click] Sample the tasks your users really have, each with an answer key.

[click] Grade with the cheapest grader that works.

[click] Count: one run proves nothing.

[click] That's the theory. Now one real team takes one real complaint once round the loop, starting again at does it work?
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Five reasons it's hard, so stack the checks.<br>Each check: a test set, a grader, several runs.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click="1" class="px-4 py-3 rounded-lg font-bold" style="background: var(--dm-surface)">Real tasks, with answer keys</div>
    <div v-click="2" class="px-4 py-3 rounded-lg font-bold" style="background: var(--dm-surface)">Cheapest grader that works</div>
    <div v-click="3" class="px-4 py-3 rounded-lg font-bold" style="background: var(--dm-surface)">One run proves nothing</div>
  </div>
</div>
<EvalLoop v-else uid="23" compact next="broken" style="width: 62%; margin: 1.5rem auto 0" />
