---
layout: default
outline: 40
tag: 'Zoom-out'
clicks: 4
---

# No single check catches everything

<!--
No single check handles all five. So you stack them like slices of Swiss cheese: each has holes, and the holes don't line up.

[click] Take one slip from our agent: it reruns the ingest job twice, not once. The benchmark handles same input different output, everything moves because it's frozen, and errors compound because you have traces. Its hole: it only knows the tasks you thought of. Nobody wrote a task for a double rerun, so the slip goes straight through.

[click] Beta testers handle only an expert can tell and you don't know the tasks, with depth: each one tells you what's missing and why. Their hole: a few people, slow, not every change. This time one of them reads the trace and sees two reruns. Caught.

[click] Production handles you don't know the tasks at full scale, all your users. Its hole: users find it first. For this slip it's only the last net. It's made up, but you know slips like it.

[click] How many slices you need depends on what the agent can break. One that only reads runbooks needs fewer than one that reruns jobs. That's the price from the start, now with an answer.
-->

<!-- state 01: the three slices dashed, not there yet; one per click it becomes real (violet while spoken about, navy after), its hole ringed coral -->
<div class="c37-slip"><div class="i-ph-flow-arrow-bold" />The slip: the agent reruns the ingest job twice, not once</div>

<DmCheese uid="40" view="0 -4 860 326" :tones="[1, 2, 3].map(i => $clicks === i ? 'violet' : $clicks > i ? 'navy' : 'dashed')" :ring="[1, 2, 3].filter(i => $clicks >= i)" style="max-height: 18.5rem; margin: 0.2rem auto 0; display: block">
  <g v-for="(s, i) in [
      { x: 145, name: 'BENCHMARK', hole: 'only the tasks you thought of', verdict: 'misses it: no such task' },
      { x: 430, name: 'BETA TESTERS', hole: 'a few people, slow', verdict: 'catches it: sees 2 reruns' },
      { x: 715, name: 'PRODUCTION', hole: 'users find it first', verdict: 'the last net' },
    ]" :key="s.name" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.4s' }">
    <text :x="s.x" y="246" text-anchor="middle" class="dg-cap" :style="$clicks === i + 1 ? 'font-size:18px;font-weight:700' : 'font-size:18px;fill:var(--dm-navy)'">{{ s.name }}</text>
    <text :x="s.x" y="276" text-anchor="middle" :style="$clicks === i + 1 ? 'font-size:18px;font-weight:700;fill:var(--dm-purple)' : 'font-size:18px;font-weight:700;fill:var(--dm-navy)'">{{ s.verdict }}</text>
    <text :x="s.x" y="306" text-anchor="middle" style="font-size:18px;fill:var(--dm-coral)">hole: {{ s.hole }}</text>
  </g>
</DmCheese>

<div v-click="4" class="c37-chips">
  <div class="c37-chip"><div class="i-ph-book-open-text-bold" />reads runbooks: fewer slices</div>
  <div class="c37-chip"><div class="i-ph-arrows-clockwise-bold" />reruns jobs: more slices</div>
</div>

<style>
.c37-slip { display: flex; align-items: center; justify-content: center; gap: 0.5rem; width: fit-content; margin: 0.6rem auto 0; padding: 0.3rem 1.1rem; border-radius: 9999px; border: 2px solid var(--dm-coral); color: var(--dm-coral); font-weight: 700; font-size: 1.1rem; }
.c37-slip > div { font-size: 1.3rem; }
.c37-chips { display: flex; justify-content: center; gap: 1.5rem; margin-top: 0.6rem; }
.c37-chip { display: flex; align-items: center; gap: 0.5rem; padding: 0.35rem 1.1rem; border-radius: 9999px; border: 2px solid var(--dm-purple); color: var(--dm-purple); font-weight: 700; font-size: 1.1rem; }
.c37-chip > div { font-size: 1.3rem; }
</style>
