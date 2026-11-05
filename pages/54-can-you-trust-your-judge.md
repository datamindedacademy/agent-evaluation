---
layout: default
outline: 54
tag: 'Judging: code, LLM or human'
---

# A judge is just a <span class="dm-accent">classifier</span>

<!--
You wouldn't trust a smoke detector nobody has tested. A judge is the same: it is a classifier, so we test it. Take about 100 answers that a human expert has already labelled pass or fail, run the judge on them, and see how often they agree. Those labels come from people, which is the next two slides.

[click] But do not use one overall number. Say 90 of the 100 are passes. A judge that says "pass" to everything is right 90% of the time and catches nothing.

[click] So we measure two things. How many of the real passes does it call pass? And how many of the real fails does it catch? Those are the TPR and the TNR. The always-pass judge scores 100% on the first and 0% on the second.

[click] A judge you haven't measured is an opinion, so measure again whenever you change the judge model or its prompt.

[click] And a grader can be wrong in the other direction too. In τ2-bench, one task counted Opus 4.5 as failing because it found a loophole in the policy that was better for the customer. The checks were stricter than the policy. So when something fails, read the trace before you blame the agent.
-->

<svg class="dg" viewBox="0 0 860 190">
  <defs>
    <marker id="arr-45" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <text x="0" y="12" class="dg-cap">100 HUMAN LABELS</text>
    <rect v-for="i in 100" :key="i" :x="((i - 1) % 25) * 17" :y="24 + Math.floor((i - 1) / 25) * 17" width="14" height="14" :style="i <= 90 ? 'fill:var(--dm-green)' : 'fill:var(--dm-coral)'"/>
    <path d="M440 56 H508" class="dg-line" marker-end="url(#arr-45)"/>
    <g class="dg-solid"><rect x="512" y="26" width="190" height="62" rx="3"/></g>
    <text x="526" y="46" class="dg-cap" style="fill:#b3a7f2">JUDGE</text>
    <text x="526" y="72" style="font-size:15px;font-weight:700;fill:#fff">says "pass" to all</text>
    <text x="722" y="68" style="font-family:'El Messiri',serif;font-size:40px;font-weight:700;fill:var(--dm-purple)">90%</text>
    <text x="722" y="86" class="dg-note">agree</text>
  </g>
  <g v-click>
    <text x="0" y="132" class="dg-note">Real passes called pass</text>
    <rect x="200" y="120" width="300" height="14" rx="2" fill="var(--dm-gray)"/>
    <rect x="200" y="120" width="300" height="14" rx="2" fill="var(--dm-navy)"/>
    <text x="516" y="132" style="font-size:15px;font-weight:700">100%</text>
    <text x="0" y="168" class="dg-note">Real fails caught</text>
    <rect x="200" y="156" width="300" height="14" rx="2" fill="var(--dm-gray)" style="stroke:var(--dm-coral)"/>
    <text x="516" y="168" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">0%</text>
  </g>
</svg>

<div v-click class="text-center mt-1" style="font-size: 1.05rem">
Always pass looks 90% accurate. Re-check when the judge changes
</div>

<div v-click class="mt-3 mx-auto p-3 rounded-xl" style="background: var(--dm-gray); max-width: 36rem">
  <div class="font-bold text-sm">A grader can be wrong too: read the trace</div>
  <div class="text-sm" style="color: var(--dm-muted)">τ2-bench: Opus 4.5 "failed" by finding a better deal for the user</div>
</div>
