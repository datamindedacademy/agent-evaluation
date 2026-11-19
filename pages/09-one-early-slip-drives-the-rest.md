---
layout: default
outline: 9
tag: 'One run'
loop: broken
clicks: 4
---

# One early slip drives the rest

<!--
Here is that wrong run as a trace.

[click] The first span is the search. It came back with the runbook page on dashboard refresh failures, not the one on late loads.

[click] From there, every step is reasonable. Given that page, checking the dashboard refresh job is the right thing to do.

[click] Rerunning it is the right thing to do.

[click] And the answer is a confident summary of the wrong story. Errors compound: one early slip, and the whole run follows it. That's not just our example. In a study of almost 1,800 coding-agent runs, failures usually began in the first few steps and stayed hidden until it was too late to recover. Grade only the answer and you'd go and fix the answer. The trace tells you to fix the search.

Source: Zhao et al., Failure as a Process: An Anatomy of CLI Coding Agent Trajectories, arXiv 2607.09510, 2026-07-10, https://arxiv.org/abs/2607.09510 (failures "typically begin within the first few execution steps, and often remain hidden until recovery is no longer possible"; 1,794 annotated runs of CLI coding agents).
-->

<svg class="dg mt-4" viewBox="0 0 860 330" style="max-height: 24rem">
  <defs>
    <marker id="arr-09" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>

  <!-- state 01: the root span -->
  <g class="dg-node"><rect x="0" y="0" width="560" height="46" rx="3"/></g>
  <text x="16" y="28" class="dg-cap" style="font-size:12px">RUN</text>
  <text x="66" y="29" style="font-size:17px;font-weight:700">Why is the sales dashboard empty?</text>

  <!-- click 1: the search, the first slip -->
  <g v-click="1">
    <path d="M24 46 V91 H48" class="dg-line"/>
    <rect x="48" y="66" width="500" height="50" rx="3" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2"/>
    <text x="62" y="86" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">SEARCH RUNBOOKS</text>
    <text x="62" y="107" style="font-size:16px">found: <tspan style="font-weight:700;fill:var(--dm-coral)">dashboard refresh fails</tspan></text>
    <text x="612" y="98" style="font-size:22px;font-weight:700;fill:var(--dm-purple)">first slip</text>
  </g>

  <!-- click 2: status of the wrong job, reasonable given that page -->
  <g v-click="2">
    <path d="M24 91 V155 H48" class="dg-line"/>
    <rect x="48" y="130" width="500" height="50" rx="3" style="fill:#fff;stroke:#b9b8c9;stroke-width:1.2"/>
    <text x="62" y="150" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">ORCHESTRATOR</text>
    <text x="62" y="171" style="font-size:16px;fill:var(--dm-muted)">status of dashboard refresh</text>
    <path d="M552 91 C 588 91, 588 155, 556 155" style="stroke:var(--dm-coral);stroke-width:2;fill:none" marker-end="url(#arr-09)"/>
  </g>

  <!-- click 3: rerun of the wrong job -->
  <g v-click="3">
    <path d="M24 155 V219 H48" class="dg-line"/>
    <rect x="48" y="194" width="500" height="50" rx="3" style="fill:#fff;stroke:#b9b8c9;stroke-width:1.2"/>
    <text x="62" y="214" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">ORCHESTRATOR</text>
    <text x="62" y="235" style="font-size:16px;fill:var(--dm-muted)">rerun dashboard refresh</text>
    <path d="M552 155 C 588 155, 588 219, 556 219" style="stroke:var(--dm-coral);stroke-width:2;fill:none" marker-end="url(#arr-09)"/>
  </g>

  <!-- click 4: the answer, a confident summary of the wrong story -->
  <g v-click="4">
    <path d="M24 219 V283 H48" class="dg-line"/>
    <rect x="48" y="258" width="500" height="50" rx="3" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2"/>
    <text x="62" y="278" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">ANSWER</text>
    <text x="62" y="299" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">“The dashboard refresh had failed, I reran it.”</text>
    <path d="M552 219 C 588 219, 588 283, 556 283" style="stroke:var(--dm-coral);stroke-width:2;fill:none" marker-end="url(#arr-09)"/>
    <text x="612" y="290" style="font-size:26px;font-weight:700;fill:var(--dm-purple)">Errors compound</text>
  </g>
</svg>
