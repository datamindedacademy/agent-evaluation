---
layout: default
outline: 32
tag: Designing the test set
agent: coding
---

# Same models, <span class="dm-accent">a different ranking</span>

<!--
Now we can run the setup from before on our own 25 tasks and compare it with the leaderboard. Two models, Gemma4 31B and Qwen3.5 122B.

[click] On LiveCodeBench they were almost tied.

[click] On our own benchmark they ended up 12 points apart. Same models, a different test, a different ranking.

[click] The transcripts told us why. Qwen3.5 stopped too early and produced about half the output Gemma did on identical tasks. A puzzle benchmark never asks for the long, patient work our tasks need. This is why you read transcripts: the score tells you that, the transcript tells you why.

[click] So a leaderboard is good for a shortlist, and the decision belongs to tasks that look like your work. One more thing the benchmark taught us: the model was never the only thing being scored.
-->

<div class="grid grid-cols-2 gap-8 mt-4 items-center">
  <div class="flex flex-col gap-8">
    <div v-click="1" class="flex items-center gap-5 p-4 rounded-xl" style="background: var(--dm-surface)">
      <div class="flex-1"><div class="dg-cap-html">LIVECODEBENCH</div><div class="text-lg mt-1">Gemma4 vs Qwen3.5</div></div>
      <div class="text-6xl font-bold">≈</div>
    </div>
    <div v-click="2" class="flex items-center gap-5 p-4 rounded-xl" style="background: var(--dm-surface)">
      <div class="flex-1"><div class="dg-cap-html">OUR BENCHMARK</div><div class="text-lg mt-1">Gemma4 vs Qwen3.5</div></div>
      <div class="text-5xl font-bold" style="color: var(--dm-purple)">12 pts</div>
    </div>
  </div>
  <div class="flex flex-col gap-5">
    <div v-click="3" :class="$clicks > 3 ? 'dg-dim' : ''" class="p-4 rounded-xl" style="background: var(--dm-surface)">
      <div class="dg-cap-html">THE TRANSCRIPTS SAY WHY</div>
      <div class="mt-1 font-bold">Qwen3.5 stopped early: about half of Gemma's output</div>
    </div>
    <div v-click="4"><DmBanner tone="navy"><span class="text-lg font-bold">Leaderboard → shortlist. Your tasks → decision.</span></DmBanner></div>
  </div>
</div>

<style>
.dg-cap-html { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
