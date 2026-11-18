---
layout: default
outline: 13
tag: 'The grader'
clicks: 5
---

# Cheapest grader first

<!--
The second thing under every station: the grader. A test set is half the job: something has to grade every run against its reference. Back to the teacher with 6,000 essays. Multiple choice gets an answer sheet anyone can check. Essays go to markers she hires. And she sets the pass mark and spot-checks the markers. Graders come in the same three kinds.

[click] First, code. A script checks the run against the reference: are the right documents in the results, did the tests pass, is there a row in the table. It's fast, it's free, and it gives the same verdict every time.

[click] Second, a model judge, the hired marker, for what code can't check, like whether every claim in an answer comes from the sources it cites. It's flexible, but it costs money on every run, its verdict can change between runs, and it has to be checked itself. More on that in a moment.

[click] Third, people, like the teacher herself: the experts. Slow and expensive, so they don't grade every run: they set the bar and spot-check the other two.

[click] Each step up costs more time and more experts. So climb a step only when the step below can't judge it.

[click] And whichever step: grade the outcome, what the run left behind. Check the path only at the key steps the task can't skip. Two good runs can take different routes and both be right, like two queries that return the same rows.
-->

<div style="position: absolute; top: 0.3rem; right: 3.2rem; width: 14%"><EvalLoop uid="13" compact ground base="grader" /></div>
<div class="g13">
<div :class="{ 'dg-dim': $clicks >= 5 }">
<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.2rem; max-height: 16.5rem">
  <defs>
    <marker id="arr-13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-muted)"/></marker>
  </defs>
  <g v-click="4">
    <path d="M14 196 V14" style="stroke:var(--dm-muted);stroke-width:1.5;fill:none" marker-end="url(#arr-13)"/>
    <text transform="translate(40 105) rotate(-90)" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">more time · more experts</text>
  </g>
  <g v-click="3">
    <g class="dg-node"><rect x="140" y="0" width="420" height="82" rx="3" :style="$clicks > 3 ? 'stroke:var(--dm-navy)' : ''"/></g>
    <text x="158" y="26" class="dg-cap" :style="'font-size:12px' + ($clicks > 3 ? ';fill:var(--dm-navy)' : '')">PEOPLE</text>
    <text x="158" y="60" style="font-size:19px;font-weight:700">Slow, expensive: set the bar</text>
    <g transform="translate(640 34) scale(1.3)" style="fill:var(--dm-muted)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="640" y="74" text-anchor="middle" class="dg-note" style="font-size:14px">the experts</text>
  </g>
  <g v-click="2">
    <g class="dg-node"><rect x="70" y="108" width="420" height="82" rx="3" :style="$clicks > 2 ? 'stroke:var(--dm-navy)' : ''"/></g>
    <text x="88" y="134" class="dg-cap" :style="'font-size:12px' + ($clicks > 2 ? ';fill:var(--dm-navy)' : '')">MODEL JUDGE</text>
    <text x="88" y="168" style="font-size:19px;font-weight:700">Flexible, costs per run, must be checked</text>
  </g>
  <g v-click="1">
    <g class="dg-node"><rect x="0" y="216" width="420" height="82" rx="3" :style="$clicks > 1 ? 'stroke:var(--dm-navy)' : ''"/></g>
    <text x="18" y="242" class="dg-cap" :style="'font-size:12px' + ($clicks > 1 ? ';fill:var(--dm-navy)' : '')">CODE</text>
    <text x="18" y="276" style="font-size:19px;font-weight:700">Fast, free, same verdict every time</text>
    <rect x="450" y="236" width="300" height="42" rx="21" style="fill:var(--dm-navy)"/>
    <text x="600" y="263" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">matches the reference? ✓</text>
  </g>
</svg>

</div>

<div v-if="$clicks >= 4" class="g13-take">{{ $clicks >= 5 ? 'Grade the outcome; check the path only at key steps' : "Climb only when the step below can't judge it." }}</div>
</div>

<style>
.g13 { display: flex; flex-direction: column; height: 22.6rem; }
.g13-take { margin-top: auto; font-weight: 700; font-size: 1.3rem; color: var(--dm-purple); }
</style>
