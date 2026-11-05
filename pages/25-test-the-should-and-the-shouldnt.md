---
layout: default
outline: 25
tag: Designing the test set
---

# Also test when it <span class="dm-accent">should stay out of it</span>

<!--
A test set made only of "do the thing" tasks has a trap. An agent that always searches the web would score perfectly. So some of your dots should be questions where the right move is to stay out of it. Test both sides.

[click] Cases where the behaviour should happen: the answer needs fresh information, so it must search.

[click] And cases where it should not: a question the agent can answer by itself, so searching is waste. It's a smoke alarm: one that never rings is useless, and so is one that rings when you make toast.

[click] Atlas has a task type like that: questions outside our sources. Our view is that the right behaviour is to say so, not to invent an answer, so we want that task in the set on purpose.
-->

<div class="grid grid-cols-2 gap-8 mt-6">
  <div v-click>
    <div class="dg-cap-html">SHOULD</div>
    <div class="mt-3 p-8 rounded-xl" style="background: var(--dm-surface)">
      <div class="font-bold text-2xl">Needs fresh info</div>
      <div class="mt-5 flex items-center gap-3 text-xl"><span class="i-ph-magnifying-glass-bold text-4xl" style="color: var(--dm-purple)" /> web search: yes <span class="i-ph-check-bold text-xl" style="color: var(--dm-green)" /></div>
    </div>
  </div>
  <div v-click>
    <div class="dg-cap-html">SHOULD NOT</div>
    <div class="mt-3 p-8 rounded-xl" style="background: var(--dm-surface)">
      <div class="font-bold text-2xl">Agent already knows</div>
      <div class="mt-5 flex items-center gap-3 text-xl"><span class="i-ph-magnifying-glass-bold text-4xl" style="color: var(--dm-muted)" /> web search: no <span class="i-ph-check-bold text-xl" style="color: var(--dm-green)" /></div>
    </div>
  </div>
</div>

<div v-click class="mt-8 p-6 rounded-xl text-xl" style="border: 1.5px solid var(--dm-purple)">
  <div class="dg-cap-html">ATLAS</div>
  <div class="mt-1"><span class="font-bold">Outside our sources</span>: says so, no invented answer</div>
</div>

<style>
.dg-cap-html { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
