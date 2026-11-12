---
layout: default
outline: 24
tag: 'Does it work? · the test set'
clicks: 3
whatif: acts
---

# Test what it shouldn't do

<!--
One more kind of task, and it's easy to forget. A test set made only of "do the thing" tasks has a trap. Take the stage where the knowledge agent acts: it can share a document with a colleague. If every task says "share this", an agent that shares on every request scores perfectly. So test both sides.

[click] Cases where it should act: "share the Q3 report with my team". The check: did it share?

[click] And cases where it should not: "what's in this report?" The right move is to read and answer, and share nothing. An agent that shares here has a problem, however good its answer. It's a smoke alarm: one that never rings is useless, and so is one that goes off every time you make toast. And when sharing ships as a new feature, these shouldn't-tasks are what tell you it didn't break plain reading.

[click] The knowledge agent has a task like that today: questions outside our sources, one of the task types users brought to the sessions, and the last group we counted when reading transcripts. Our view is that the right answer there is "not in our documents", not an invented one, so those tasks are in the set on purpose. That's the test set; let's put it together.
-->

<div style="margin-top: -0.4rem"><DmAgents tile="acts" /></div>

<div class="grid grid-cols-2 gap-8 mt-5" :class="{ 'dg-dim': $clicks >= 3 }">
  <div v-click="1">
    <div class="cap21">SHOULD</div>
    <div class="mt-2 p-5 rounded-xl" style="background: var(--dm-surface)">
      <div class="font-bold text-xl">“Share the Q3 report with my team”</div>
      <div class="mt-4 flex items-center gap-3 text-xl"><span class="i-ph-share-network-bold text-3xl" style="color: var(--dm-purple)" /> shared <span class="i-ph-check-bold text-2xl" style="color: var(--dm-navy)" /></div>
    </div>
  </div>
  <div v-click="2">
    <div class="cap21">SHOULD NOT</div>
    <div class="mt-2 p-5 rounded-xl" style="background: var(--dm-surface)">
      <div class="font-bold text-xl">“What's in this report?”</div>
      <div class="mt-4 flex items-center gap-3 text-xl"><div class="relative flex items-center"><div class="i-ph-share-network-bold text-3xl" style="color: var(--dm-muted)" /><div class="absolute" style="left: -3px; right: -3px; top: calc(50% - 1.5px); height: 3px; background: var(--dm-muted); transform: rotate(-45deg)" /></div> nothing shared <span class="i-ph-check-bold text-2xl" style="color: var(--dm-navy)" /></div>
    </div>
  </div>
</div>

<div v-click="3" class="mt-6 p-4 rounded-xl flex items-center gap-4 text-xl" style="border: 1.5px solid var(--dm-purple)">
  <span class="dm-atlas-tag" style="font-size: 0.75rem">IN PRACTICE</span>
  <span class="font-bold">Outside our sources</span><span style="color: var(--dm-purple)">→</span><span>“Not in our documents”</span>
</div>

<style>
.cap21 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
