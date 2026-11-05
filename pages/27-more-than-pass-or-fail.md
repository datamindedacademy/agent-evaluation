---
layout: default
outline: 27
tag: Designing the test set
atlas: true
---

# Same score, <span class="dm-accent">three times the bill</span>

<!--
One last thing to record for every task: pass or fail is not the whole story.

[click] Two versions both pass 40 of 50 tasks. Same score. Which one is better? The score can't tell you. It's like two cars that both reach the destination: arriving is not enough, you also want to know about the fuel and the hours.

[click] So next to the verdict, record what the run cost: how many turns it took, how many tokens, what it cost in money, how long it took. Now the picture changes: version B used three times as much of everything. Same score, three times the bill, and you'd only see it because you wrote it down.

[click] Atlas already does part of this: the retrieval benchmark logs total cost per run (the field is total_cost_usd) next to the scores, and a single Atlas run can be priced and timed too: nine cents, one minute ten.

[click] Before the break, let's see all of this on one real benchmark, start to finish.
-->

<div class="mt-6 grid gap-y-3 items-center" style="grid-template-columns: 9rem 6rem repeat(4, 1fr); column-gap: 1.25rem">
  <span /><span />
  <span v-for="c in ['TURNS', 'TOKENS', 'COST', 'TIME']" :key="c" class="dg-cap-html text-center" :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">{{ c }}</span>
  <template v-for="v in [{ n: 'A', w: 33, hot: false }, { n: 'B', w: 100, hot: true }]" :key="v.n">
    <b v-click="1" class="text-xl">Version {{ v.n }}</b>
    <span v-click="1" class="text-xl">40/50 <span style="color: var(--dm-green)">✓</span></span>
    <div v-for="c in 4" :key="c" class="h-5 rounded" style="background: var(--dm-surface)" :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
      <div class="h-5 rounded text-xs font-bold text-white flex items-center justify-end pr-2" :style="{ width: v.w + '%', background: v.hot ? 'var(--dm-coral)' : 'var(--dm-navy)' }"><span v-if="v.hot && c === 3">3×</span></div>
    </div>
  </template>
</div>
<div class="mt-1 text-xs" style="color: var(--dm-muted)" v-click="1">illustrative</div>

<div v-click="1" class="mt-4 text-2xl text-center" :class="$clicks > 1 ? 'dg-dim' : ''">Same score. Which one is better?</div>
<div v-click="2" class="mt-4 text-2xl text-center font-bold" style="color: var(--dm-purple)">Next to pass or fail, record what the run cost</div>

<div v-click="3" class="mt-5 flex items-center justify-center gap-6 text-lg">
  <span class="font-bold" style="color: var(--dm-purple)">cost per run</span>
  <span style="color: var(--dm-muted)">logged next to the scores in the Atlas benchmark</span>
  <span class="px-4 py-2 rounded-xl font-bold" style="background: var(--dm-authentic); color: var(--dm-purple)">one run: $0.09 · 1m10s</span>
</div>

<div v-click="4" class="mt-5 text-center text-xl" style="color: var(--dm-muted)">Next: one real benchmark, start to finish</div>

<style>
.dg-cap-html { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
