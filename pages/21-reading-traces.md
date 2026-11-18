---
layout: default
outline: 21
tag: 'Why?'
clicks: 5
---

# Read the traces, count the first mistakes

<!--
One trace explains one run. To know what to fix first, read many.

[click] Take at least 30 traces to start, around 100 in all, open them one by one, and for each write down only the first thing that went wrong, in your own words. The first, because one early mistake causes the later ones: errors compound. You already do this with data: before you write a single quality rule on a new dataset, you profile it and look at what's really in there. Stop reading when new traces stop showing new kinds of failure.

[click] Next, group the notes that mean the same thing, and name each group as a symptom a user would complain about.

[click] Then count. These numbers are made up, to show the shape.

[click] The biggest groups are where you aim the fix first. These are symptoms; for the cause, open the traces in the biggest group and look for the step that went wrong.

[click] And each of them gives you new tasks, with their references, for the test set: the twenty from real failures. Some mistakes come back so often they have names.
-->

<div class="grid gap-6 mt-12 items-start" style="grid-template-columns: 170px 1fr 12rem">
  <div v-click="1"><div :class="{ 'dg-dim': $clicks >= 2 }" class="relative" style="height: 200px; transition: opacity 0.3s">
    <div class="absolute rounded-lg" style="left: 18px; top: 0; width: 150px; height: 130px; background: var(--dm-lilac)" />
    <div class="absolute rounded-lg" style="left: 9px; top: 10px; width: 150px; height: 130px; background: var(--dm-surface); border: 1px solid var(--dm-lilac)" />
    <div class="absolute p-3 rounded-lg" style="left: 0; top: 20px; width: 150px; height: 130px; background: #fff; border: 1.5px solid var(--dm-purple)">
      <div class="flex items-center gap-2"><div class="i-ph-tree-structure-bold text-3xl" style="color: var(--dm-purple)" /><span style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-muted)">TRACE</span></div>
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
  <div class="flex flex-col gap-3">
    <div v-click="4" class="p-3 rounded-xl font-bold text-white" style="background: var(--dm-purple); line-height: 1.25">Fix these first</div>
    <div v-click="5" class="p-3 rounded-xl font-bold text-white" style="background: var(--dm-navy); line-height: 1.25">New tasks for the test set</div>
  </div>
</div>
