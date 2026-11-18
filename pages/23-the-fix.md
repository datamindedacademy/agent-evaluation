---
layout: default
outline: 23
tag: 'Fix it'
clicks: 4
---

# The trace points to the fix

<!--
Third station: fix it. How to fix belongs to other modules of the academy. Here, the trace tells you which kind of fix to reach for. Four questions.

[click] Does it have the right tools? A tool that's missing, too coarse or badly described, and the model calls the wrong one, or none: the skipped call.

[click] Does it get the right context? Too little, too much, or the wrong piece: poor context. That's context management.

[click] Is the data there at all? If the document was never ingested, or was chunked badly, meaning split into the wrong pieces before the search ran, no prompt will find it. That's a data fix, and you know those.

[click] Is the model the limit? Run a stronger model on the failing tasks. If it passes, it's the model; if not, it's everything around it. Whatever you change, it goes back round the loop: better or worse?
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><EvalLoop uid="23" compact current="fix" fix="other modules" /></div>

<div class="grid grid-cols-4 gap-4 fix23" style="margin-top: 9.5rem">
  <div v-for="(q, i) in [['i-ph-wrench-bold', 'Better tools?', 'missing, coarse, badly described'], ['i-ph-stack-bold', 'Better context?', 'too little, too much, the wrong piece'], ['i-ph-database-bold', 'Is the data missing?', 'never ingested, badly chunked'], ['i-ph-cpu-bold', 'A better model?', 'try a stronger one on the failing tasks']]" :key="q[1]" v-click="i + 1">
    <div class="card23" :style="{ borderColor: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)', color: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">
      <div :class="q[0]" class="text-3xl" />
      <div class="font-bold mt-2" style="font-size: 1.05rem; line-height: 1.25">{{ q[1] }}</div>
      <div class="mt-2" style="color: var(--dm-muted); font-size: 0.85rem; line-height: 1.3">{{ q[2] }}</div>
    </div>
  </div>
</div>

<style>
.fix23 .card23 { height: 10rem; padding: 0.9rem; border: 2px solid; border-radius: 0.75rem; background: #fff; transition: border-color 0.3s, color 0.3s; }
</style>
