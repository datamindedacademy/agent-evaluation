---
layout: default
outline: 14
tag: 'The test set'
clicks: 4
---

# Find your first tasks in the transcripts

<!--
You have the transcripts. Which of them should become tasks? Don't guess: read.

[click] Take at least 30 transcripts to start, around 100 in all, open them one by one, and for each write down only the first thing that went wrong, in your own words. The first, because one early mistake causes the later ones: that's errors compound again. You already do this with data: before you write a single quality rule on a new dataset, you profile it and look at what's really in there. Stop reading when new transcripts stop showing new kinds of failure.

[click] Next, group the notes that mean the same thing, and name each group as a symptom a user would complain about.

[click] Then count. These numbers are made up, to show the shape.

[click] The biggest groups become your first tasks: about twenty, from real failures, and you can have them this week. Anthropic calls 20 to 50 tasks drawn from real failures a great start: don't wait for two hundred. On the map, these are the places where users get hurt most. That's not yet the spread from the map. Start where users get hurt, then add a few tasks in every other cluster as you go. These groups are symptoms; the causes come later, when we trace a run. But a task needs a right answer, and most real questions come without one.
-->

<div class="grid gap-6 mt-12 items-start" style="grid-template-columns: 170px 1fr 12rem">
  <div v-click="1"><div :class="{ 'dg-dim': $clicks >= 2 }" class="relative" style="height: 200px; transition: opacity 0.3s">
    <div class="absolute rounded-lg" style="left: 18px; top: 0; width: 150px; height: 130px; background: var(--dm-lilac)" />
    <div class="absolute rounded-lg" style="left: 9px; top: 10px; width: 150px; height: 130px; background: var(--dm-surface); border: 1px solid var(--dm-lilac)" />
    <div class="absolute p-3 rounded-lg" style="left: 0; top: 20px; width: 150px; height: 130px; background: #fff; border: 1.5px solid var(--dm-purple)">
      <div class="flex items-center gap-2"><div class="i-ph-file-text-bold text-3xl" style="color: var(--dm-purple)" /><span style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-muted)">TRANSCRIPT</span></div>
      <div class="mt-2 italic" style="color: var(--dm-navy); font-size: 0.95rem; font-family: 'Comic Sans MS', 'Bradley Hand', cursive">first failure: …</div>
    </div>
    <div class="absolute font-bold" style="left: 0; top: 160px; font-size: 0.95rem; line-height: 1.25">at least 30,<br>about 100 in all</div>
  </div></div>
  <div v-click="2" class="flex flex-col gap-3">
    <div v-for="(rows, k) in [[['Incomplete answer', 150, 12], ['Made something up', 100, 8]], [['Cited the wrong section', 75, 6], ['Outside the sources', 50, 4]]]" :key="k" class="flex items-stretch">
      <div class="flex flex-col gap-3">
        <div v-for="g in rows" :key="g[0]" class="flex items-center gap-3">
          <div class="p-2 px-3 rounded-lg font-bold" style="width: 15rem; background: var(--dm-surface); font-size: 1rem">{{ g[0] }}</div>
          <div v-if="$clicks >= 3" class="flex items-center gap-2">
            <div class="h-6 rounded" :style="{ width: g[1] + 'px', background: $clicks >= 4 && k === 0 ? 'var(--dm-purple)' : 'var(--dm-lilac)', transition: 'background 0.4s' }" />
            <span class="text-base" style="width: 1.4rem">{{ g[2] }}</span>
          </div>
        </div>
      </div>
      <template v-if="k === 0 && $clicks >= 4">
        <div style="width: 12px; margin: 6px 0 6px 4px; border: 2px solid var(--dm-purple); border-left: none; border-radius: 0 8px 8px 0" />
        <div class="flex items-center" style="flex: 1; margin-right: -1.5rem"><div style="flex: 1; height: 2px; background: var(--dm-purple)" /><div class="i-ph-caret-right-fill text-xl" style="color: var(--dm-purple); margin-left: -6px" /></div>
      </template>
    </div>
    <div class="text-sm" :class="{ invisible: $clicks < 3 }" style="color: var(--dm-muted)">made-up numbers</div>
  </div>
  <div v-click="4" class="flex flex-col gap-4" style="margin-top: 0.6rem">
    <div class="p-3 rounded-xl font-bold text-white" style="background: var(--dm-purple); line-height: 1.25">Your first<br>20 tasks</div>
    <div>
      <DmTaskMap thumb="first20" style="width: 12rem" />
      <div class="text-sm" style="color: var(--dm-muted)">task map</div>
    </div>
  </div>
</div>
