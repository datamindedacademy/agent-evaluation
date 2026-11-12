---
layout: default
tag: 'Does it work? · the grader'
outline: 33
clicks: 3
---

# Who checks the judge?

<!--
A judge is another model, so who checks the judge? Remember the smoke alarm: useless if it never rings, useless if it rings at toast, so you test it before you trust it. A judge is a classifier, pass or fail, so you test it like one: take answers that people already graded, about 100 for each thing you want it to judge, like grounded, with plenty of passes and fails, run the judge on them, and compare. For us, those labels would be the employees' verdicts from the beta tester sessions.

[click] But not with one accuracy number. Say 90 of the 100 are passes. A judge that says pass to everything agrees 90% of the time and catches nothing.

[click] So measure two things, separately: fails caught, how many of the real fails it catches, and passes passed, how many of the real passes it lets through. The always-pass judge catches 0% of the fails and passes 100% of the passes: an alarm that never rings. And measure again whenever something material changes, the judge's model or its prompt.

[click] What should you compare the judge with? Remember the two employees who gave the same answer a tick and a cross. We fixed that task, but even on a clear task people don't agree on every answer, so people's agreement is the baseline to compare the judge with, not a hard ceiling. That's the top step of the ladder: people set the bar for the judge. That's the top step of the ladder: people set the bar for the judge. In the MT-Bench study of chat answers, with 2023 models, GPT-4 agreed with people 85% of the time, more than people agreed with each other, 81%.
-->

<svg class="dg" viewBox="0 0 860 200" :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
  <defs>
    <marker id="arr-30" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-solid"><rect x="520" y="22" width="170" height="64" rx="3"/></g>
  <text x="536" y="44" class="dg-cap" style="font-size:11px;fill:#b3a7f2">JUDGE</text>
  <text x="0" y="12" class="dg-cap" style="font-size:11px">100 ANSWERS PEOPLE GRADED</text>
  <text x="425" y="12" text-anchor="end" class="dg-note" style="font-size:12px">example</text>
  <rect v-for="i in 100" :key="i" :x="((i - 1) % 25) * 17" :y="22 + Math.floor((i - 1) / 25) * 17" width="14" height="14" :style="$clicks < 1 ? 'fill:#fff;stroke:var(--dm-muted)' : (i <= 90 ? 'fill:var(--dm-navy)' : 'fill:var(--dm-coral)')"/>
  <path d="M440 54 H514" class="dg-line" marker-end="url(#arr-30)"/>
  <g v-click="1">
    <text x="536" y="72" style="font-size:16px;font-weight:700;fill:#fff">says "pass" to all</text>
    <rect x="0" y="99" width="12" height="12" style="fill:var(--dm-navy)"/><text x="18" y="110" style="font-size:13px">pass</text>
    <rect x="62" y="99" width="12" height="12" style="fill:var(--dm-coral)"/><text x="80" y="110" style="font-size:13px">fail</text>
    <text x="712" y="64" style="font-family:'El Messiri',serif;font-size:40px;font-weight:700;fill:var(--dm-purple)">90%</text>
    <text x="712" y="84" class="dg-note" style="font-size:13px">agree</text>
  </g>
  <g v-click="2">
    <text x="0" y="138" style="font-size:16px;font-weight:700">Passes passed</text>
    <rect x="160" y="125" width="300" height="16" rx="2" fill="var(--dm-gray)"/>
    <rect x="160" y="125" width="300" height="16" rx="2" style="fill:var(--dm-navy)"/>
    <text x="476" y="139" style="font-size:17px;font-weight:700">100%</text>
    <text x="0" y="180" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">Fails caught</text>
    <rect x="160" y="167" width="300" height="16" rx="2" fill="var(--dm-gray)" style="stroke:var(--dm-coral)"/>
    <text x="476" y="181" style="font-size:17px;font-weight:700;fill:var(--dm-coral)">0%</text>
  </g>
</svg>

<div v-click="3" class="mt-4">
  <div class="grid grid-cols-2 gap-6" style="max-width: 44rem; color: var(--dm-muted)">
    <div class="flex items-start gap-3 px-4 py-2 rounded-xl" style="background: var(--dm-surface)">
      <svg viewBox="-13 -16 26 28" style="width: 1.3rem; height: 1.4rem; flex: none; margin-top: 0.2rem"><g style="fill:var(--dm-muted)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
      <div><div class="font-bold">Employee ✓ good</div><div class="text-sm">I just need the method we use today</div></div>
    </div>
    <div class="flex items-start gap-3 px-4 py-2 rounded-xl" style="background: var(--dm-surface)">
      <svg viewBox="-13 -16 26 28" style="width: 1.3rem; height: 1.4rem; flex: none; margin-top: 0.2rem"><g style="fill:var(--dm-muted)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
      <div><div class="font-bold">Employee ✗ not good</div><div class="text-sm">Misses the 2023 paper</div></div>
    </div>
  </div>
  <div class="mt-3 font-bold" style="font-size: 1.3rem; color: var(--dm-purple)">People's agreement = the baseline</div>
</div>
