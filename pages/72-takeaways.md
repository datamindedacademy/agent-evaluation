---
layout: values
outline: 72
tag: 'Backup'
clicks: 5
---

# Five things to keep

<!--
If you remember five things, they are the five you have already heard. First, can we measure it at all?

[click] "One run is one sample: hold still what you can, repeat what you can't, record everything." Then, does it work? The test set:

[click] "Start with twenty tasks from real failures, each with an answer key two experts agree on." And the grader:

[click] "Grade what it left behind, with the cheapest grader that works, and test the judge too." Why?

[click] "The score says it failed; the trace says why. Read first, then automate what you found." Better or worse?

[click] "Same snapshot, several runs, a label on every result, and nothing users liked may fail." Most of this you already do for pipelines: a test case, a pinned version, a run log, a red build. What's new is that the thing under test takes a different route every time, so you count instead of comparing once. And counting is exactly what you'll do in the lab.
-->

::badges::

<div class="tk56">
  <div v-click="1" class="tk56-cap">Can we measure it?</div>
  <div v-click="2" class="tk56-cap" style="grid-column: span 2">Does it work?</div>
  <div v-click="4" class="tk56-cap">Why?</div>
  <div v-click="5" class="tk56-cap">Better or worse?</div>
  <div v-click="1"><div :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s"><DmIconBadge icon="i-ph-ruler-bold" label="One run is one sample" /></div></div>
  <div v-click="2"><div :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s"><DmIconBadge icon="i-ph-list-checks-bold" label="Twenty tasks from real failures" /></div></div>
  <div v-click="3"><div :class="$clicks > 3 ? 'dg-dim' : ''" style="transition: opacity 0.3s"><DmIconBadge icon="i-ph-seal-check-bold" label="Grade what it left behind" /></div></div>
  <div v-click="4"><div :class="$clicks > 4 ? 'dg-dim' : ''" style="transition: opacity 0.3s"><DmIconBadge icon="i-ph-tree-structure-bold" label="The trace says why" /></div></div>
  <div v-click="5"><DmIconBadge icon="i-ph-git-diff-bold" label="Same snapshot, several runs" /></div>
</div>

<style>
.tk56 { width: 100%; display: grid; grid-template-columns: repeat(5, 1fr); column-gap: 28px; row-gap: 40px; margin-top: 1rem; }
.tk56-cap { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.06em; white-space: nowrap; text-transform: uppercase; color: var(--dm-muted); text-align: center; padding-bottom: 0.5rem; border-bottom: 1px solid var(--dm-lilac); }
.tk56 .dm-badge-label { font-size: 20px; }
</style>
