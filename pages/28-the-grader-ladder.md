---
layout: default
tag: 'Does it work? · the grader'
outline: 28
---

# Cheapest grader first

<!--
So who grades the runs she can't? Back to the teacher with 6,000 essays. Multiple choice gets an answer sheet anyone can check. Essays go to markers she hires. And she sets the pass mark and spot-checks the markers. Graders come in the same three kinds.

[click] First, code. A script checks the result: is the right chunk near the top, does the answer cite every paper in the answer key, is there a row in a table. It's fast, it's free, and it gives the same verdict every time. You've seen one already: the retrieval benchmark knew which chunk each question came from, so the right chunk at rank 2 scored exactly 0.5.

[click] Second, a model judge, the hired marker, for what code can't check: is the answer grounded in the papers it cites? Grounded means every claim comes from those papers, and nothing is made up. It's flexible, but it costs money on every run, its verdict can change between runs, and it has to be checked.

[click] Third, people, like the teacher herself. Slow and expensive, so they don't grade every run: they set the bar and spot-check the other two. The employee who asked sits here.

[click] That's the trade-off from the start of this part: climb a step only when the step below can't judge it.
-->

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.4rem">
  <g v-click="3">
    <g class="dg-node"><rect x="140" y="0" width="420" height="82" rx="3"/></g>
    <text x="158" y="26" class="dg-cap" style="font-size:12px">PEOPLE</text>
    <text x="158" y="60" style="font-size:19px;font-weight:700">Slow, expensive: set the bar</text>
    <g transform="translate(690 34)" style="fill:var(--dm-muted)"><g transform="scale(1.3)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></g>
    <text x="690" y="74" text-anchor="middle" class="dg-note" style="font-size:14px">the employee who asked</text>
  </g>
  <g v-click="2">
    <g class="dg-node"><rect x="70" y="108" width="420" height="82" rx="3"/></g>
    <text x="88" y="134" class="dg-cap" style="font-size:12px">MODEL JUDGE</text>
    <text x="88" y="168" style="font-size:19px;font-weight:700">Flexible, costs per run, must be checked</text>
  </g>
  <g v-click="1">
    <g class="dg-node"><rect x="0" y="216" width="420" height="82" rx="3"/></g>
    <text x="18" y="242" class="dg-cap" style="font-size:12px">CODE</text>
    <text x="18" y="276" style="font-size:19px;font-weight:700">Fast, free, same verdict every time</text>
    <g class="card25">
      <g style="font-family:ui-monospace,Menlo,monospace">
        <rect x="450" y="222" width="68" height="34" rx="3"/><text x="484" y="244" text-anchor="middle">#398</text>
        <rect x="524" y="222" width="68" height="34" rx="3" style="fill:var(--dm-gray);stroke-width:2"/><text x="558" y="244" text-anchor="middle" style="font-weight:700">#412</text>
        <rect x="598" y="222" width="68" height="34" rx="3"/><text x="632" y="244" text-anchor="middle">#413</text>
        <rect x="672" y="222" width="68" height="34" rx="3"/><text x="706" y="244" text-anchor="middle">#57</text>
        <rect x="746" y="222" width="68" height="34" rx="3"/><text x="780" y="244" text-anchor="middle">#1203</text>
      </g>
      <text x="558" y="276" text-anchor="middle" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">RANK 2</text>
      <text x="450" y="298" style="font-size:17px;font-weight:700;fill:var(--dm-muted)">reciprocal rank = 0.5</text>
    </g>
  </g>
</svg>

<div v-click="4" class="mt-4 font-bold" style="font-size: 1.3rem; color: var(--dm-purple)">Climb only when the step below can't judge it.</div>

<style>
.dg .card25 rect { fill: #fff; stroke: var(--dm-muted); stroke-width: 1.2; }
.dg .card25 text { fill: var(--dm-muted); }
</style>
