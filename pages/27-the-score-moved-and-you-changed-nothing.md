---
layout: default
outline: 27
tag: 'Many tasks'
loop: broken
clicks: 4
---

# The score moved, and you changed nothing

<!--
You run the benchmark on Monday: eight of ten. On Tuesday, without touching anything: six of ten. Same ten tasks. Two of them passed on Monday and fail now; those are marked. (Which two is illustrative: the point is that the same task can flip with nobody touching it.)

[click] Everything moves, and any of these could have flipped them, with nobody telling you. A new partition landed in the warehouse. The orchestrator's API got an update. Even a pinned model id holds only the weights still; the serving around it can shift.

[click] So decide what you vary and what you hold still. You vary what you're testing: the instructions, the tools, the model.

[click] You hold everything else still: **pin** the model version and the API version, **snapshot** the data, keep the test set fixed.

[click] What you can't freeze, you repeat; and you record everything, so later you can tell which was which.

Source: Anthropic, Claude API docs, Model IDs and versioning, https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions ("Anthropic does not update the weights or configuration of an existing model ID"; "Model weights are fixed for a given ID, but the serving infrastructure around the model can change over time").
-->

<svg class="dg" viewBox="0 0 860 196" style="margin-top: 0.2rem; width: 70%" :class="$clicks >= 2 ? 'dg-dim' : ''">
  <!-- the same ten tasks on two days; the two that flipped are marked -->
  <template v-for="(d, r) in [{ day: 'MON', score: '8/10', f: [false, false, false, false, true, false, false, false, true, false] }, { day: 'TUE', score: '6/10', f: [false, false, true, false, true, false, true, false, true, false] }]" :key="d.day">
    <text x="0" :y="r * 76 + 36" style="font-size:22px;font-weight:700">{{ d.day }}</text>
    <template v-for="(bad, j) in d.f" :key="j">
      <rect :x="80 + j * 56" :y="r * 76 + 8" width="46" height="46" rx="6" :style="'stroke-width:2;' + ((r === 1 && [2, 6].includes(j)) ? 'fill:#fff4f1;stroke:var(--dm-coral);stroke-width:2' : bad ? 'fill:#fff;stroke:var(--dm-muted)' : 'fill:#fff;stroke:var(--dm-navy)')"/>
      <path :d="bad ? `M${80 + j * 56 + 14} ${r * 76 + 22} l18 18 M${80 + j * 56 + 32} ${r * 76 + 22} l-18 18` : `M${80 + j * 56 + 12} ${r * 76 + 31} l8 8 l14 -16`" :style="'fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke:' + ((r === 1 && [2, 6].includes(j)) ? 'var(--dm-coral)' : bad ? 'var(--dm-muted)' : 'var(--dm-navy)')"/>
    </template>
    <text x="660" :y="r * 76 + 40" :style="'font-family:El Messiri,serif;font-size:36px;font-weight:700;' + (r === 1 ? 'fill:var(--dm-coral)' : '')">{{ d.score }}</text>
  </template>
  <!-- the same two tasks pass on Monday and fail on Tuesday -->
  <path v-for="j in [2, 6]" :key="j" :d="`M${80 + j * 56 + 23} 56 V 82`" style="stroke:var(--dm-coral);stroke-width:2;stroke-dasharray:4 4;fill:none"/>
  <text x="660" y="72" style="font-size:16px;fill:var(--dm-muted)">you changed nothing</text>
  <!-- click 1: what moved underneath -->
  <g v-click="1">
    <path d="M215 134 V148 M439 134 V148 M88 148 H612 M170 148 V156 M350 148 V156 M530 148 V156" style="stroke:var(--dm-coral);stroke-width:2;stroke-dasharray:4 4;fill:none"/>
    <g v-for="(m, i) in ['new partition', 'API update', 'model serving']" :key="m">
      <rect :x="88 + i * 180" y="156" width="164" height="34" rx="17" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:1.5"/>
      <text :x="88 + i * 180 + 82" y="179" text-anchor="middle" style="font-size:18px">{{ m }}</text>
    </g>
    <text x="640" y="179" style="font-size:16px;fill:var(--dm-muted)">which one flipped them?</text>
  </g>
</svg>

<div class="grid gap-10 mt-4" style="grid-template-columns: 1fr 1.4fr">
  <div v-click="2">
    <div class="cap26" style="color: var(--dm-purple)">VARY</div>
    <div v-for="v in ['Instructions', 'Tools', 'Model']" :key="v" class="row26">{{ v }}</div>
  </div>
  <div v-click="3">
    <div class="cap26" style="color: var(--dm-navy)">HOLD STILL</div>
    <div class="grid grid-cols-2 gap-x-4">
      <div v-for="h in [['Model version', 'pin'], ['API version', 'pin'], ['Data', 'snapshot'], ['Test set', '']]" :key="h[0]" class="row26">{{ h[0] }}<span v-if="h[1]" class="tag26">{{ h[1] }}</span></div>
    </div>
  </div>
</div>

<div v-click="4" class="mt-3 px-5 py-2 rounded-xl text-white font-bold text-lg text-center" style="background: var(--dm-navy)">Can't freeze it? Repeat it. Record everything.</div>

<style>
.chip26 { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 1rem; letter-spacing: 0.08em; padding: 0.35rem 0.9rem; border-radius: 999px; transition: background 0.3s; }
.chip26 b { font-family: 'DM Sans', sans-serif; font-size: 1.3rem; letter-spacing: 0; margin-left: 0.35rem; }
.move26 { display: flex; align-items: center; gap: 0.4rem; padding: 0.3rem 0.8rem; border-radius: 999px; border: 1.5px solid var(--dm-purple); background: var(--dm-authentic); color: var(--dm-navy); font-size: 0.95rem; }
.cap26 { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 0.85rem; letter-spacing: 0.08em; margin-bottom: 0.5rem; }
.row26 { display: flex; align-items: center; justify-content: space-between; margin-top: 0.4rem; padding: 0.3rem 0.8rem; border-radius: 6px; background: var(--dm-surface); font-weight: 700; color: var(--dm-navy); }
.tag26 { font-family: 'DM Sans', Arial, sans-serif; font-size: 0.75rem; letter-spacing: 0.08em; font-weight: 700; color: var(--dm-navy); border: 1px solid var(--dm-navy); border-radius: 999px; padding: 0 0.5rem; }
</style>
