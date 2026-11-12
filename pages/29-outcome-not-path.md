---
layout: default
tag: 'Does it work? · the grader'
outline: 29
clicks: 4
---

# Check the answer, then the key steps

<!--
Start on the bottom step, code. What should it check? Remember the taxi from the start of the module: the trip, and where it drops you off.

[click] First, the answer: did it drop you where you asked to go? For the comparison, a few lines of code check that the answer cites every paper in the answer key. Same as a data test: two different queries that return the same rows both pass. When you can check the answer, that is the main grade.

[click] But often code can't judge the whole answer. It cites both papers, fine, but is the comparison right? That takes an expert. So also check the steps the test set says must happen. To compare papers, the agent has to read them: `fetch_document`, the tool that reads a whole paper, must be called for each paper in the answer key. You write these key steps into the task, next to the answer key. Not every turn the driver takes, only the stops the trip can't skip.

[click] The route tells you one more thing: what the trip cost. Like the taxi meter: two drivers can both get you there, one in ten minutes, one in forty, at twice the fare. Count the calls, the seconds and the tokens on every run, next to the verdict.

[click] So check the answer first, then the key steps, and keep an eye on the meter. And when a run fails, the whole route is where you look for why: that's the part after the break.
-->

<div class="flex items-start gap-3 mt-2">
  <div class="text-center" style="width: 4rem; flex: none; padding-top: 2.6rem">
    <div class="i-ph-taxi-bold text-4xl mx-auto" style="color: var(--dm-muted)" />
  </div>
  <svg class="dg" viewBox="0 0 780 280" style="flex: 1; min-width: 0">
    <g v-click="1">
      <circle cx="12" cy="80" r="6" fill="#080635"/>
      <text x="12" y="108" text-anchor="middle" class="dg-cap" style="font-size:11px">START</text>
      <path d="M20 80 C 80 30, 140 30, 200 70 S 300 130, 380 80 S 500 30, 560 70 S 630 96, 652 80" class="dg-line" style="stroke-width:2"/>
      <circle cx="200" cy="70" r="5" style="fill:var(--dm-muted)"/>
      <circle cx="560" cy="70" r="5" style="fill:var(--dm-muted)"/>
      <path d="M660 34 V82" class="dg-line" style="stroke-width:2"/>
      <path d="M660 34 L686 44 L660 54 z" fill="#080635"/>
      <text x="660" y="108" text-anchor="middle" class="dg-cap" style="font-size:11px">ANSWER</text>
      <text x="660" y="140" text-anchor="middle" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">Right answer?</text>
    </g>
    <g v-click="2">
      <circle cx="380" cy="80" r="10" style="fill:var(--dm-purple)"/>
      <text x="380" y="40" text-anchor="middle" style="font-size:15px;font-family:ui-monospace,Menlo,monospace;fill:var(--dm-purple)">fetch_document</text>
      <text x="380" y="140" text-anchor="middle" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 2 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">Key step done?</text>
    </g>
    <g v-click="3">
      <rect x="0" y="180" width="300" height="76" rx="3" style="fill:none;stroke:var(--dm-muted);stroke-width:1.2;stroke-dasharray:5 4"/>
      <text x="18" y="206" class="dg-cap" style="font-size:12px">THE METER</text>
      <text x="18" y="238" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 3 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">calls · seconds · tokens</text>
    </g>
  </svg>
</div>

<div v-click="4" class="mt-2 font-bold" style="font-size: 1.3rem; color: var(--dm-purple)">Check the answer, then the key steps.</div>
