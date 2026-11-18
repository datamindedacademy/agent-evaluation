---
layout: default
outline: 9
tag: 'The test set'
clicks: 4
---

# Compare against a reference

<!--
Before the first station, the two things every station stands on: a test set and a grader. First, the test set. Whatever your agent does, you need what every benchmark needs: a reference.

[click] A reference is an input plus what counts as right for it. You know it from data: the expected rows in a dbt test, the total finance signs off before go-live.

[click] What counts as right depends on the job. For a search: which documents should come back. For an answer: the facts it must contain. For an action: how the world should look afterwards. For code: the tests it has to pass. We'll take each in turn.

[click] A set of references is your test set. Run the agent on every one, grade each run against its reference, and that's a benchmark. Tools use other words for the same thing, a golden, an expected output, ground truth: an input plus what counts as right.

[click] Sometimes there is no reference: questions in production arrive without one. Then you can only grade against a rule, like "every claim cites a source", and a rule can't tell you what's missing. So most of the work in a test set is getting good references. Where do the inputs come from?
-->

<div style="position: absolute; top: 0.3rem; right: 3.2rem; width: 14%"><EvalLoop uid="09" compact ground base="test" /></div>
<div class="grid gap-10 mt-6" style="grid-template-columns: 1.35fr 1fr">
  <div v-click="1">
    <div class="flex items-center gap-4">
      <div class="px-5 py-4 rounded-xl" style="background: #fff; border: 1.5px solid #c4c3d0">
        <div class="cap09" style="color: var(--dm-muted)">INPUT</div>
      </div>
      <div class="text-2xl" style="color: var(--dm-muted)">→</div>
      <div class="px-5 py-3 rounded-xl" style="background: #fff; border: 2px solid var(--dm-purple)">
        <div class="cap09">REFERENCE</div>
        <div class="font-bold text-lg mt-1" style="color: var(--dm-navy)">what counts as right</div>
      </div>
    </div>
    <div class="mt-2 text-sm" style="color: var(--dm-muted)">like the expected rows in a dbt test</div>
    <div v-click="2" class="grid grid-cols-2 gap-3 mt-6" :class="{ 'dg-dim': $clicks >= 3 }">
      <div v-for="c in [['i-ph-magnifying-glass-bold', 'the right documents'], ['i-ph-chat-text-bold', 'the facts it must contain'], ['i-ph-hand-pointing-bold', 'the state afterwards'], ['i-ph-code-bold', 'the tests it must pass']]" :key="c[1]" class="flex items-center gap-2 px-3 py-2 rounded-lg" style="background: var(--dm-surface)">
        <div :class="c[0]" style="font-size: 1.3rem; color: var(--dm-purple); flex: none" />
        <span class="font-bold whitespace-nowrap" style="color: var(--dm-navy); font-size: 0.95rem">{{ c[1] }}</span>
      </div>
    </div>
  </div>
  <div>
    <div v-click="3" :class="{ 'dg-dim': $clicks >= 4 }">
      <div class="cap09">TEST SET</div>
      <div class="relative mt-2" style="height: 4.2rem">
        <div v-for="i in 3" :key="i" class="absolute flex items-center gap-2 px-3 py-2 rounded-lg text-sm" :style="{ left: (3 - i) * 0.6 + 'rem', top: (3 - i) * 0.5 + 'rem', background: '#fff', border: '1.5px solid var(--dm-purple)' }">
          <span style="color: var(--dm-muted)">input</span><span style="color: var(--dm-muted)">→</span><span class="font-bold" style="color: var(--dm-navy)">reference</span>
        </div>
      </div>
      <div class="cap09 mt-4">BENCHMARK</div>
      <div class="flex items-center gap-2 mt-2 text-sm font-bold" style="color: var(--dm-navy)">
        <span class="px-3 py-2 rounded-lg" style="background: var(--dm-surface)">agent runs</span><span style="color: var(--dm-muted)">→</span>
        <span class="px-3 py-2 rounded-lg" style="background: var(--dm-surface)">grader</span><span style="color: var(--dm-muted)">→</span>
        <span class="px-3 py-2 rounded-lg" style="background: var(--dm-surface)">score</span>
      </div>
      <div class="mt-2 text-sm" style="color: var(--dm-muted)">also called: golden · expected output · ground truth</div>
    </div>
    <div v-click="4" class="mt-5 px-4 py-3 rounded-xl" style="border: 1.5px dashed #b9b8c9">
      <div class="flex items-center gap-2 font-bold" style="color: var(--dm-navy)"><span class="cap09" style="color: var(--dm-muted)">INPUT</span><span style="color: var(--dm-muted)">→</span><span style="color: var(--dm-muted)">no reference</span></div>
      <div class="font-bold mt-1" style="color: var(--dm-navy)">grade against a rule</div>
      <div class="text-sm" style="color: var(--dm-muted)">can't see what's missing</div>
    </div>
  </div>
</div>

<style>
.cap09 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
