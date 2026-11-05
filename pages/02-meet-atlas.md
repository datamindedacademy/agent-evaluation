---
layout: default
outline: 2
tag: Intro
atlas: true
---

# Meet Atlas, 6,000 readers and no marking day

<!--
First, the agent this whole module hangs on. A research organisation had a problem you may recognise: what they know is buried, and the answer to "who works on EUV?" exists somewhere, in a deck nobody remembers. So we built an agent you can talk to about all of it, and named it Atlas, after the titan who holds up the world. Some weeks it felt the other way round.

[click] The researchers want to find relevant information, easily.

[click] About 6,000 of them use it, and it searches around 100,000 documents, and counting. This is not a demo anymore. Nobody has time to read every answer, like a teacher with 6,000 essays and no marking day.

[click] So two things matter: did it do the job, and how do we make it better? That's what the next two hours are about. One note on the little label in the corner: violet means what we did in Atlas, grey means something borrowed, and no label means the idea applies to any agent, including yours.
-->

<div class="col4">
<div class="grid gap-8 mt-2 items-center" style="grid-template-columns:0.9fr 1.5fr">
  <div v-click class="text-center">
    <div class="flex justify-center items-center gap-3" style="color:var(--dm-purple)">
      <div class="i-ph-user-bold text-5xl" /><div class="i-ph-magnifying-glass-bold text-4xl" /><div class="i-ph-files-bold text-5xl" />
    </div>
    <div class="dg-cap-s mt-3">RESEARCHERS</div>
    <div class="mt-1 font-bold">Find relevant information, easily</div>
  </div>
  <div v-click class="grid grid-cols-2 gap-4">
    <Stat value="6,000" label="users" />
    <Stat value="100,000+" label="documents and counting" />
  </div>
</div>

<div v-click class="mt-8 text-center text-3xl font-bold dm-accent">Did it do the job? How do we make it better?</div>

<div class="chips">
  <span>Slide decks</span><span>Publications</span><span>Project reports</span><span>HR data</span>
</div>
</div>

<style>
.col4 { display:flex; flex-direction:column; height:23.5rem }
.chips { margin-top:auto; display:flex; gap:0.7rem; justify-content:center }
.chips span { background:var(--dm-surface); color:var(--dm-muted); border-radius:999px; padding:0.3rem 0.9rem; font-size:0.8rem }
.dg-cap-s { font-family: ui-monospace, Menlo, monospace; font-size: 0.6rem; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
