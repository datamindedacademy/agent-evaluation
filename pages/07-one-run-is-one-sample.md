---
layout: default
outline: 7
tag: 'One run'
loop: broken
clicks: 2
---

# One run is one sample

<!--
The answer is: both. One run is one sample of what your agent does, like one roll of a die.

[click] We call one run of a task a **trial**, and to know your agent you look at several trials of the same question. Even on public coding benchmarks, picking a different single run moves the score by two to six points.

[click] How many trials and how to read them comes later. For now, one rule: never judge an agent on one run, and certainly not on the demo. Asking twice after your prompt fix was two samples, not an answer.

Source: Bjarnason, Silva, Monperrus, arXiv 2602.07150, 2026, https://arxiv.org/abs/2602.07150 ("single-run pass@1 estimates vary by 2.2 to 6.0 percentage points depending on which run is selected"; about 60,000 trajectories on SWE-bench Verified, 3 models, 2 scaffolds). Anthropic, Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (a trial is one attempt at a task).
-->

<svg class="dg mt-6" viewBox="0 0 860 250" style="max-height: 17rem">
  <defs>
    <marker id="arr-07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- five runs of the same question, fanned; drawn back to front -->
  <g v-for="(ok, i) in [true, true, false, true, false]" :key="i" :transform="`translate(${110 + i * 30} ${6 + i * 44})`">
    <rect x="0" y="0" width="400" height="58" rx="4" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.2"/>
    <text x="16" y="29" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">RUN {{ i + 1 }}</text>
    <path d="M98 24 H266" class="dg-line"/>
    <rect x="90" y="16" width="16" height="16" style="fill:var(--dm-navy)"/>
    <rect x="146" y="16" width="16" height="16" style="fill:var(--dm-navy)"/>
    <rect x="202" y="16" width="16" height="16" :style="ok ? 'fill:var(--dm-navy)' : 'fill:#fff;stroke:#9b9ab0;stroke-dasharray:3 2'"/>
    <rect x="258" y="16" width="16" height="16" style="fill:var(--dm-navy)"/>
    <path :d="ok ? 'M350 24 l7 7 l13 -14' : 'M352 16 l16 16 M368 16 l-16 16'" :style="'fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke:' + (ok ? 'var(--dm-navy)' : 'var(--dm-coral)')"/>
  </g>
  <!-- click 1: one card is one trial -->
  <g v-click="1">
    <path d="M672 211 H638" style="stroke:var(--dm-purple);stroke-width:1.5;fill:none" marker-end="url(#arr-07)"/>
    <text x="680" y="219" style="font-size:24px;fill:var(--dm-purple)"><tspan style="font-weight:700">trial</tspan>: one run</text>
  </g>
</svg>

<div v-click="2" class="mt-6 text-center font-bold" style="font-size: 1.6rem; color: var(--dm-purple)">Never judge on one run, or on the demo.</div>
