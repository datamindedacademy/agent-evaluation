---
layout: default
outline: 54
tag: 'Better or worse?'
clicks: 4
---

# Remember: better or worse

<!--
Remember better or worse. Same snapshot, several runs, a label on every result, and nothing users liked may fail. Climb the hill where you aimed, and keep the gate green.

[click] Hold still, repeat, record: the same snapshot, a few runs per question, a label on every result.

[click] The hill: better where you aimed, for a fix or a new feature.

[click] The gate: nothing users liked may fail, pass-hat-k on every change.

[click] And that's the loop, once round: does it work, why, the fix, better or worse. Every station ticked. So what did that trip look like for us, start to finish?
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Same snapshot, several runs, a label; climb the hill, keep the gate green.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click="1" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Same snapshot</div><div style="color: var(--dm-muted)">→ runs, a label</div></div>
    <div v-click="2" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Hill</div><div style="color: var(--dm-muted)">→ better where you aimed</div></div>
    <div v-click="3" class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Gate</div><div style="color: var(--dm-muted)">→ nothing broke, pass^k</div></div>
  </div>
</div>
<EvalLoop v-else uid="54" :done="4" style="width: 72%; margin: 0 auto" />
