---
layout: default
outline: 44
tag: 'Backup'
clicks: 3
---

# Compare the cost, not only the score

<!--
Pass or fail is not the whole story.

[click] Two versions both pass 40 of 50 tasks. Same score. Which one is better? The score can't tell you. It's like two queries that return the same rows, where one scanned three times the data.

[click] So next to the verdict, record what the run cost: turns, tokens, money and time. Now the picture changes: version B used three times as much of everything. Same score, three times the bill, and you'd only see it because you wrote it down. That's why cost is one of the fields on every result's label.

[click] The team already does part of this on the knowledge agent: its retrieval benchmark logs the total cost of each run next to the scores, and a single run can be priced and timed too: nine cents, one minute ten.
-->

<div class="mt-8 grid gap-y-4 items-center" style="grid-template-columns: 9rem 6rem repeat(4, 1fr); column-gap: 1.25rem">
  <span /><span />
  <span v-for="c in ['TURNS', 'TOKENS', 'COST', 'TIME']" :key="c" class="dg-cap-61 text-center" :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">{{ c }}</span>
  <template v-for="v in [{ n: 'A', w: 33, hot: false }, { n: 'B', w: 100, hot: true }]" :key="v.n">
    <b class="text-xl" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">Version {{ v.n }}</b>
    <span class="text-xl" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">40/50 <span style="color: var(--dm-navy)">✓</span></span>
    <div v-for="c in 4" :key="c" class="h-6 rounded" style="background: var(--dm-surface)" :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
      <div class="h-6 rounded text-sm font-bold text-white flex items-center justify-end pr-2" :style="{ width: v.w + '%', background: v.hot ? (c === 3 ? 'var(--dm-coral)' : 'var(--dm-muted)') : 'var(--dm-navy)' }"><span v-if="v.hot && c === 3">3×</span></div>
    </div>
  </template>
</div>
<div class="mt-2 text-sm" style="color: var(--dm-muted)" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">illustrative</div>

<div class="mt-3 text-2xl text-center" :class="$clicks >= 2 ? 'dg-dim' : ''" :style="{ visibility: $clicks >= 1 ? 'visible' : 'hidden' }">Same score. Which one is better?</div>
<div class="mt-3 text-2xl text-center font-bold" style="color: var(--dm-purple)" :style="{ visibility: $clicks >= 2 ? 'visible' : 'hidden' }">Next to pass or fail: what the run cost</div>

<div class="mt-6 flex items-center justify-center gap-5 text-lg" :style="{ visibility: $clicks >= 3 ? 'visible' : 'hidden' }">
  <span class="dm-atlas-tag" style="font-size: 0.7rem">IN PRACTICE</span>
  <span>cost per run, logged next to the scores</span>
  <span class="px-4 py-2 rounded-xl font-bold" style="background: var(--dm-authentic); color: var(--dm-purple)">one run: $0.09 · 1m10s</span>
</div>

<style>
.dg-cap-61 { font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
