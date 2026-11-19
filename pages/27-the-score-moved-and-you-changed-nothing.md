---
layout: default
outline: 27
tag: 'Many tasks'
loop: broken
clicks: 1
---

# The score moved, and you changed nothing

<!--
You run the benchmark on Monday: eight of ten. On Tuesday, without touching anything: six of ten. Same ten tasks. Two of them passed on Monday and fail now; those are marked. (Which two is illustrative: the point is that the same task can flip with nobody touching it.)

[click] Everything moves, and any of these could have flipped them, with nobody telling you. A new partition landed in the warehouse. The orchestrator's API got an update. Even a pinned model id holds only the weights still; the serving around it can shift.

Source: Anthropic, Claude API docs, Model IDs and versioning, https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions ("Anthropic does not update the weights or configuration of an existing model ID"; "Model weights are fixed for a given ID, but the serving infrastructure around the model can change over time").
-->

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.4rem">
  <!-- the same ten tasks on two days; the two that flipped are marked -->
  <template v-for="(d, r) in [{ day: 'MON', score: '8/10', f: [false, false, false, false, true, false, false, false, true, false] }, { day: 'TUE', score: '6/10', f: [false, false, true, false, true, false, true, false, true, false] }]" :key="d.day">
    <text x="0" :y="r * 100 + 38" style="font-size:26px;font-weight:700">{{ d.day }}</text>
    <template v-for="(bad, j) in d.f" :key="j">
      <rect :x="80 + j * 66" :y="r * 100 + 4" width="56" height="56" rx="7" :style="'stroke-width:2;' + ((r === 1 && [2, 6].includes(j)) ? 'fill:#fff4f1;stroke:var(--dm-coral)' : bad ? 'fill:#fff;stroke:var(--dm-muted)' : 'fill:#fff;stroke:var(--dm-navy)')"/>
      <path :d="bad ? `M${80 + j * 66 + 17} ${r * 100 + 21} l22 22 M${80 + j * 66 + 39} ${r * 100 + 21} l-22 22` : `M${80 + j * 66 + 14} ${r * 100 + 33} l10 10 l18 -20`" :style="'fill:none;stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round;stroke:' + ((r === 1 && [2, 6].includes(j)) ? 'var(--dm-coral)' : bad ? 'var(--dm-muted)' : 'var(--dm-navy)')"/>
    </template>
    <text x="745" :y="r * 100 + 46" :style="'font-family:El Messiri,serif;font-size:40px;font-weight:700;' + (r === 1 ? 'fill:var(--dm-coral)' : '')">{{ d.score }}</text>
  </template>
  <!-- the same two tasks pass on Monday and fail on Tuesday -->
  <path v-for="j in [2, 6]" :key="j" :d="`M${80 + j * 66 + 28} 64 V 98`" style="stroke:var(--dm-coral);stroke-width:2;stroke-dasharray:4 4;fill:none"/>
  <text x="860" y="86" text-anchor="end" style="font-size:20px;fill:var(--dm-muted)">you changed nothing</text>
  <!-- click 1: what moved underneath -->
  <g v-click="1">
    <path d="M240 168 V186 M504 168 V186 M172 186 H556 M172 186 V198 M364 186 V198 M556 186 V198" style="stroke:var(--dm-coral);stroke-width:2;stroke-dasharray:4 4;fill:none"/>
    <g v-for="(m, i) in ['new partition', 'API update', 'model serving']" :key="m">
      <rect :x="80 + i * 192" y="198" width="184" height="44" rx="22" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:1.5"/>
      <text :x="80 + i * 192 + 92" y="228" text-anchor="middle" style="font-size:24px">{{ m }}</text>
    </g>
    <text x="430" y="304" text-anchor="middle" style="font-size:32px;font-weight:700">which one flipped them?</text>
  </g>
</svg>
