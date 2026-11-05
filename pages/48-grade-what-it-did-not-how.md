---
layout: default
outline: 48
tag: 'Judging: code, LLM or human'
atlas: true
---

# Grade the outcome, <span class="dm-accent">not the path</span>

<!--
Two drivers get you to the airport. One takes the motorway, the other the back roads. Both arrived, so both pass. If you fail the second one for taking the wrong road, you are punishing a good answer.

[click] So by default, grade the outcome: did the agent end up where it should? We still read the trajectory to understand a failure, but we don't score every step.

[click] The exception is a step the task requires. In the Atlas trace, `fetch_document` was never called, and that was the whole problem. "Called at least once" is a one-line check, no LLM needed. And when a task has several parts, give partial credit for each part it got.
-->

<svg class="dg" viewBox="0 0 860 290">
  <defs>
    <marker id="arr-40" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g :class="$clicks >= 1 ? 'dg-dim' : ''">
    <g>
      <circle cx="60" cy="60" r="6" fill="#080635"/>
      <text x="60" y="82" text-anchor="middle" class="dg-cap">START</text>
      <path d="M800 36 V82" class="dg-line"/>
      <path d="M800 36 L826 46 L800 56 z" fill="#080635"/>
      <text x="800" y="100" text-anchor="middle" class="dg-cap">AIRPORT</text>
      <path d="M70 60 C 250 12, 610 12, 790 60" class="dg-line"/>
      <path d="M70 60 C 140 110, 200 110, 270 80 S 380 40, 450 90 S 600 118, 680 90 S 750 78, 790 60" class="dg-line"/>
      <text x="430" y="12" text-anchor="middle" class="dg-note">motorway</text>
      <text x="430" y="130" text-anchor="middle" class="dg-note">back roads</text>
    </g>
    <text x="770" y="22" style="font-size:20px;font-weight:700;fill:var(--dm-green)">✓</text>
    <text x="770" y="118" style="font-size:20px;font-weight:700;fill:var(--dm-green)">✓</text>
    <text x="430" y="152" text-anchor="middle" style="font-size:15px;font-weight:700">Both arrived: both pass</text>
  </g>
  <g v-click>
    <g class="dg-solid"><rect x="270" y="166" width="320" height="36" rx="3"/></g>
    <text x="284" y="180" class="dg-cap" style="fill:#b3a7f2">OUTCOME</text>
    <text x="284" y="196" style="font-size:14px;font-weight:700;fill:#fff">Right papers cited?</text>
  </g>
  <g v-click>
    <g class="dg-node">
      <rect x="20" y="218" width="150" height="32" rx="3"/>
      <rect x="210" y="218" width="150" height="32" rx="3"/>
      <rect x="610" y="218" width="110" height="32" rx="3"/>
    </g>
    <g class="dg-ghost"><rect x="400" y="218" width="170" height="32" rx="3"/></g>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:12px">
      <text x="95" y="239" text-anchor="middle">search_source</text>
      <text x="285" y="239" text-anchor="middle">query_source</text>
      <text x="485" y="239" text-anchor="middle" style="fill:var(--dm-muted)">fetch_document</text>
    </g>
    <text x="665" y="239" text-anchor="middle" style="font-size:12px">answer</text>
    <path d="M170 234 H208" class="dg-line" marker-end="url(#arr-40)"/>
    <path d="M360 234 H398" class="dg-line" marker-end="url(#arr-40)"/>
    <path d="M570 234 H608" class="dg-line" marker-end="url(#arr-40)"/>
    <text x="485" y="270" text-anchor="middle" style="font-size:12px">called at least once <tspan style="fill:var(--dm-coral);font-weight:700">✗ never called</tspan></text>
  </g>
</svg>
