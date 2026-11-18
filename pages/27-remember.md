---
layout: default
outline: 27
tag: 'Better or worse?'
clicks: 4
---

# Remember: every station needs a measurement

<!--
One sentence for the first part: every station of the loop stands on a test set and a grader. Real tasks, each with a reference, graded by the cheapest grader that works, over several runs.

[click] Does it work? Pick the reference, the grader and the count that fit the task.

[click] Why? Read the traces, name the mistake.

[click] Better or worse? Same snapshot, the hill and the gate, and every hole becomes a test.

[click] That's the theory, for any agent. Now one real team goes round it once, with one real complaint.
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Every station stands on a test set and a grader.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click="1" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)">
      <div class="flex items-center gap-2 font-bold"><span class="i-ph-list-checks-bold" style="color: var(--dm-purple)" />Does it work?</div>
      <div class="mt-1" style="color: var(--dm-muted)">the check that fits the task</div>
    </div>
    <div v-click="2" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)">
      <div class="flex items-center gap-2 font-bold"><span class="i-ph-tree-structure-bold" style="color: var(--dm-purple)" />Why?</div>
      <div class="mt-1" style="color: var(--dm-muted)">read the trace, name the mistake</div>
    </div>
    <div v-click="3" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)">
      <div class="flex items-center gap-2 font-bold"><span class="i-ph-scales-bold" style="color: var(--dm-purple)" />Better or worse?</div>
      <div class="mt-1" style="color: var(--dm-muted)">same snapshot, hill and gate</div>
    </div>
  </div>
</div>
<EvalLoop v-else uid="27" compact next="broken" style="width: 62%; margin: 1.5rem auto 0" />
