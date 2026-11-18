---
layout: default
outline: 40
tag: 'Zoom-out'
clicks: 4
---

# No single check catches everything

<!--
No single check handles all five. So you stack them like slices of Swiss cheese: each has holes, and the holes don't line up.

[click] The benchmark handles same input different output, everything moves because it's frozen, and errors compound because you have traces. Its hole: it only knows the tasks you thought of.

[click] Beta testers handle only an expert can tell and you don't know the tasks, with depth: each one tells you what's missing and why. Their hole: a few people, slow, not every change.

[click] Production handles you don't know the tasks at full scale, all your users. Its hole: users find it first.

[click] How many slices you need depends on what the agent can break. One that only reads runbooks needs fewer than one that reruns jobs. That's the price from the start, now with an answer.
-->

<!-- state 01: the three slices dashed, not there yet; one per click it becomes real (violet while spoken about, navy after), its hole ringed coral -->
<DmCheese uid="40" view="0 -4 860 316" :tones="[1, 2, 3].map(i => $clicks === i ? 'violet' : $clicks > i ? 'navy' : 'dashed')" :ring="[1, 2, 3].filter(i => $clicks >= i)" style="max-height: 19.5rem; margin: 0.4rem auto 0; display: block">
  <g v-for="(s, i) in [
      { x: 145, name: 'BENCHMARK', hole: 'only the tasks you thought of' },
      { x: 430, name: 'BETA TESTERS', hole: 'a few people, slow' },
      { x: 715, name: 'PRODUCTION', hole: 'users find it first' },
    ]" :key="s.name" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.4s' }">
    <text :x="s.x" y="252" text-anchor="middle" class="dg-cap" :style="$clicks === i + 1 ? 'font-size:18px;font-weight:700' : 'font-size:18px;fill:var(--dm-navy)'">{{ s.name }}</text>
    <text :x="s.x" y="282" text-anchor="middle" style="font-size:18px;fill:var(--dm-coral)">hole: {{ s.hole }}</text>
  </g>
</DmCheese>

<div v-click="4" class="c37-chips">
  <div class="c37-chip"><div class="i-ph-book-open-text-bold" />reads runbooks: fewer slices</div>
  <div class="c37-chip"><div class="i-ph-arrows-clockwise-bold" />reruns jobs: more slices</div>
</div>

<style>
.c37-chips { display: flex; justify-content: center; gap: 1.5rem; margin-top: 0.6rem; }
.c37-chip { display: flex; align-items: center; gap: 0.5rem; padding: 0.35rem 1.1rem; border-radius: 9999px; border: 2px solid var(--dm-purple); color: var(--dm-purple); font-weight: 700; font-size: 1.1rem; }
.c37-chip > div { font-size: 1.3rem; }
</style>
