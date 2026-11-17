---
layout: default
outline: 18
tag: 'The grader'
clicks: 4
---

# A model as judge, and who checks it

<!--
The middle step. Some things code can't check. Is the answer grounded in the papers it cites, or did it add a method none of them describes? For that you use a model judge: a second model that reads the answer and the sources and gives a verdict. It works if you ask it the right way.

[click] Ask for pass or fail, not a score from 1 to 5: ask the hired marker for 1 to 5 and you get the safe 3, and Monday's 3 is not Friday's 3. One judge per thing you check, so you know which one failed. And let it say "unknown", and send the unknowns to a person.

[click] A judge is another model, so who checks the judge? Test it like any classifier: take about 100 answers that people already graded, with plenty of passes and fails, run the judge on them, and compare.

[click] Not with one accuracy number. If 90 of the 100 are passes, a judge that says pass to everything agrees 90% of the time and catches nothing: a smoke alarm that never rings.

[click] So measure two things: fails caught and passes passed. And measure again whenever the judge's model or prompt changes. The human labels come from your beta tester sessions: the second slice feeding the first. Code, judge or people, every grader has the same blind spot: it grades one run.
-->

<div class="grid gap-10 mt-3" style="grid-template-columns: 1fr 1.35fr">
  <div :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s">
    <div class="px-5 py-4 rounded" style="background: var(--dm-navy); color: #fff">
      <div class="font-bold" style="font-size: 1.3rem">Grounded in its sources?</div>
    </div>
    <div v-click="1" class="mt-5">
      <div v-for="r in [['i-ph-check-bold', 'Pass or fail, not 1–5'], ['i-ph-gavel-bold', 'One judge per check'], ['i-ph-question-bold', 'Allow “unknown”']]" :key="r[1]" class="flex items-center gap-3 mt-3" style="font-size: 1.15rem; font-weight: 700; color: var(--dm-navy)">
        <div :class="r[0]" style="font-size: 1.4rem; color: var(--dm-purple); flex: none" />
        <span>{{ r[1] }}</span>
      </div>
    </div>
  </div>
  <svg v-click="2" class="dg" viewBox="0 0 470 320">
    <defs>
      <marker id="arr-19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    </defs>
    <text x="0" y="12" class="dg-cap" style="font-size:12px">100 ANSWERS PEOPLE GRADED</text>
    <rect v-for="i in 100" :key="i" :x="((i - 1) % 10) * 17" :y="24 + Math.floor((i - 1) / 10) * 17" width="14" height="14" :style="$clicks < 3 ? 'fill:#fff;stroke:var(--dm-muted)' : (i <= 90 ? 'fill:var(--dm-navy)' : 'fill:var(--dm-coral)')"/>
    <text x="228" y="98" text-anchor="middle" class="dg-note" style="font-size:14px">judge grades</text>
    <path d="M184 108 H270" class="dg-line" marker-end="url(#arr-19)"/>
    <g class="dg-solid"><rect x="278" y="72" width="180" height="72" rx="3"/></g>
    <text x="294" y="94" class="dg-cap" style="font-size:12px;fill:#b3a7f2">JUDGE</text>
    <g v-if="$clicks >= 3">
      <text x="294" y="126" style="font-size:16px;font-weight:700;fill:#fff">says “pass” to all</text>
      <rect x="0" y="206" width="12" height="12" style="fill:var(--dm-navy)"/><text x="18" y="217" style="font-size:13px">pass</text>
      <rect x="62" y="206" width="12" height="12" style="fill:var(--dm-coral)"/><text x="80" y="217" style="font-size:13px">fail</text>
      <g :style="{ opacity: $clicks >= 4 ? 0.35 : 1, transition: 'opacity 0.3s' }">
        <text x="278" y="190" style="font-family:'El Messiri',serif;font-size:34px;font-weight:700;fill:var(--dm-muted)">90% agree</text>
        <text x="278" y="216" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">catches 0 fails</text>
      </g>
    </g>
    <g v-if="$clicks >= 4">
      <text x="0" y="266" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">Fails caught</text>
      <rect x="140" y="253" width="250" height="16" rx="2" fill="var(--dm-gray)" style="stroke:var(--dm-coral)"/>
      <text x="402" y="267" style="font-size:17px;font-weight:700;fill:var(--dm-coral)">0%</text>
      <text x="0" y="306" style="font-size:16px;font-weight:700">Passes passed</text>
      <rect x="140" y="293" width="250" height="16" rx="2" style="fill:var(--dm-navy)"/>
      <text x="402" y="307" style="font-size:17px;font-weight:700">100%</text>
    </g>
  </svg>
</div>
