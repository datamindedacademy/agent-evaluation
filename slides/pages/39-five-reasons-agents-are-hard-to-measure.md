---
layout: default
outline: 39
tag: 'Zoom-out'
clicks: 5
---

# Five reasons agents are hard to measure

<!--
Why so many pieces? Because agents are hard to measure for five reasons, and you've felt every one this morning.

[click] Only an expert can tell: the dashboard answer only the data owner could judge.

[click] You don't know the tasks: the EU backfill nobody wrote down.

[click] Same input, different output: two runs, one reran the job.

[click] Everything moves: the score that changed overnight.

[click] Errors compound: one wrong runbook page, and the whole run followed it.
-->

<div class="r36">
  <div v-for="(r, i) in [
      { icon: 'i-ph-graduation-cap-bold', t: 'Only an expert can tell', pi: 'i-ph-user-bold', p: 'the data owner' },
      { icon: 'i-ph-question-bold', t: 'You don\'t know the tasks', pi: 'i-ph-chat-text-bold', p: 'the EU backfill' },
      { icon: 'i-ph-arrows-split-bold', t: 'Same input, different output', pi: 'i-ph-copy-bold', p: 'two runs' },
      { icon: 'i-ph-shuffle-bold', t: 'Everything moves', pi: 'i-ph-calendar-blank-bold', p: 'Monday 8, Tuesday 6' },
      { icon: 'i-ph-steps-bold', t: 'Errors compound', pi: 'i-ph-file-text-bold', p: 'the wrong runbook page' },
    ]" :key="i" class="r36-row" :class="{ 'r36-on': $clicks === i + 1, 'r36-done': $clicks > i + 1 }" :style="{ opacity: $clicks > i ? 1 : 0 }">
    <div class="r36-disc"><div :class="r.icon" /></div>
    <div class="r36-t">{{ r.t }}</div>
    <div class="r36-lead" />
    <div class="r36-p"><div :class="r.pi" />{{ r.p }}</div>
  </div>
</div>

<style>
.r36 { display: flex; flex-direction: column; gap: 0.85rem; margin-top: 1.6rem; padding: 0 1.5rem; }
.r36-row { display: flex; align-items: center; gap: 1.1rem; transition: opacity 0.3s; }
.r36-disc { flex: none; width: 52px; height: 52px; border-radius: 9999px; background: var(--dm-purple); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 28px; transition: background 0.3s; }
.r36-t { font-size: 1.55rem; font-weight: 700; color: var(--dm-purple); white-space: nowrap; transition: color 0.3s; }
.r36-lead { flex: 1; min-width: 2rem; border-top: 2px dotted var(--dm-lilac); }
.r36-p { flex: none; display: flex; align-items: center; gap: 0.5rem; padding: 0.3rem 0.9rem; border-radius: 9999px; background: var(--dm-surface); color: var(--dm-muted); font-size: 1.05rem; white-space: nowrap; }
.r36-done .r36-disc { background: var(--dm-navy); }
.r36-done .r36-t { color: var(--dm-navy); }
</style>
