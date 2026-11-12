---
layout: default
tag: 'Does it work? · the test set'
outline: 25
clicks: 4
---

# Remember: the test set

<!--
Remember the test set. Start with twenty tasks from real failures, each with an answer key two experts agree on. That's the trade-off from the start of this part, settled: users choose the questions, experts write the answers once.

[click] Where the tasks come from: users, not you.

[click] What each task needs: an answer key, so code can check it.

[click] And both sides: what it should do, and what it shouldn't.

[click] That’s the first part of "does it work?": we have tasks. Back to the loop. Next, the second part: who decides an answer is right?
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Twenty tasks from real failures, each with an agreed answer key.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click="1" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">From users</div><div style="color: var(--dm-muted)">→ not you</div></div>
    <div v-click="2" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Answer key</div><div style="color: var(--dm-muted)">→ code checks</div></div>
    <div v-click="3" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Both sides</div><div style="color: var(--dm-muted)">→ should, shouldn't</div></div>
  </div>
</div>
<EvalLoop v-else uid="22" compact next="grader" style="width: 72%; margin: 1.5rem auto 0" />
