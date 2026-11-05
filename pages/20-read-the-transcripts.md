---
layout: default
outline: 20
tag: Designing the test set
---

# Read 50 transcripts <span class="dm-accent">before you write 50 tasks</span>

<!--
But which failures should become tasks? Don't guess, read.

[click] Take 30 to 100 transcripts, open them one by one, and for each write down only the first thing that went wrong, in your own words. The first, because one early mistake causes the later ones. It's what a doctor does with a pile of patient notes: nobody starts with a theory, they read the notes.

[click] Next, group the notes that mean the same thing and name each group, in symptoms a user would complain about. The method has a name: open coding, then axial coding. Open coding is the free notes, axial coding is the grouping.

[click] Then count.

[click] The biggest groups are your first tasks: on the map, they are the places where users get hurt most. This is the most useful hour you'll spend on an eval, and nobody can do it for you, because only you know what counts as wrong. It's the second slice of the cheese, a person reading, and what they find becomes tasks in the first. Stop when new transcripts stop showing new kinds of failure. The counts are made up, to show the shape. And these are symptoms. The next section names the causes behind these.
-->

<div class="grid gap-6 mt-6 items-center" style="grid-template-columns: 180px 1fr 190px">
  <div v-click="1" class="relative" style="height: 190px">
    <div class="absolute p-2 rounded-lg" style="left: 18px; top: 0; width: 150px; height: 130px; background: var(--dm-lilac)" />
    <div class="absolute p-2 rounded-lg" style="left: 9px; top: 10px; width: 150px; height: 130px; background: var(--dm-authentic); border: 1px solid var(--dm-lilac)" />
    <div class="absolute p-2 rounded-lg" style="left: 0; top: 20px; width: 150px; height: 130px; background: #fff; border: 1.5px solid var(--dm-purple)">
      <div class="i-ph-file-text-bold text-2xl" style="color: var(--dm-purple)" />
      <div class="text-xs mt-1 italic" style="color: var(--dm-muted)">first failure: ...</div>
    </div>
    <div class="absolute text-sm font-bold" style="left: 0; top: 162px">50 transcripts</div>
  </div>
  <div v-click="2" class="flex flex-col gap-3">
    <div class="text-sm" style="color: var(--dm-muted)">open coding, then axial coding</div>
    <div class="flex items-center gap-3"><div class="w-56 p-3 rounded-lg text-base font-bold" style="background: var(--dm-surface)">Missed a key paper</div><div v-click="3" class="flex items-center gap-2"><div class="h-6 rounded" :style="{ width: '200px', background: $clicks >= 4 ? 'var(--dm-purple)' : 'var(--dm-lilac)', transition: 'background 0.4s' }" /><span class="text-base">14</span></div></div>
    <div class="flex items-center gap-3"><div class="w-56 p-3 rounded-lg text-base font-bold" style="background: var(--dm-surface)">Wrong time range</div><div v-click="3" class="flex items-center gap-2"><div class="h-6 rounded" :style="{ width: '130px', background: $clicks >= 4 ? 'var(--dm-purple)' : 'var(--dm-lilac)', transition: 'background 0.4s' }" /><span class="text-base">9</span></div></div>
    <div class="flex items-center gap-3"><div class="w-56 p-3 rounded-lg text-base font-bold" style="background: var(--dm-surface)">Cited the wrong section</div><div v-click="3" class="flex items-center gap-2"><div class="h-6 rounded" :style="{ width: '75px', background: 'var(--dm-lilac)', transition: 'background 0.4s' }" /><span class="text-base">5</span></div></div>
    <div class="flex items-center gap-3"><div class="w-56 p-3 rounded-lg text-base font-bold" style="background: var(--dm-surface)">Answered from outside the sources</div><div v-click="3" class="flex items-center gap-2"><div class="h-6 rounded" :style="{ width: '40px', background: 'var(--dm-lilac)', transition: 'background 0.4s' }" /><span class="text-base">3</span></div></div>
    <div v-click="3" class="text-xs" style="color: var(--dm-muted)">EXAMPLE, made-up numbers</div>
  </div>
  <div v-click="4" class="flex flex-col gap-3">
    <div class="flex items-center gap-2">
      <div class="text-3xl" style="color: var(--dm-purple)">→</div>
      <div class="p-3 rounded-xl font-bold text-white" style="background: var(--dm-purple)">Your first tasks</div>
    </div>
    <svg class="dg" viewBox="104 0 532 276" style="width:100%"><TaskMap bare lit="hurt" /></svg>
    <div class="text-xs" style="color: var(--dm-muted)">the crowded places</div>
  </div>
</div>
