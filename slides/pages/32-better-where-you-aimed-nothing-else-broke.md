---
layout: default
outline: 32
tag: 'Improve it'
loop: better
clicks: 3
---

# Better where you aimed, nothing else broke

<!--
You fixed the search description, and the late-load question passes now. But did you break something else? That was the analyst's second question.

[click] Keep two kinds of tasks. The **hill**: capability tasks, the ones your agent still struggles with. Low pass rate, room to climb; that's where you aim.

[click] The **gate**: regression tasks, the ones that already work. They should pass nearly every time, and every change has to get through them.

[click] When a hill task passes reliably, it graduates into the gate. Like a regression test in CI: once fixed, it stays fixed.

Source: Anthropic, Demystifying evals for AI agents, 9 Jan 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (capability evals "giving teams a hill to climb"; regression evals "should have a nearly 100% pass rate"; tasks "graduate" into the regression suite).
-->

<svg class="dg mt-2" viewBox="0 0 860 330" style="max-height: 23rem">
  <defs>
    <marker id="arr-32" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- click 1: the hill, tasks on its slope, none passing reliably yet -->
  <g v-click="1">
    <path d="M10 290 C 150 290, 220 100, 330 90 C 400 86, 420 290, 470 290 Z" style="fill:var(--dm-surface)"/>
    <path d="M10 290 C 150 290, 220 100, 330 90 C 400 86, 420 290, 470 290" style="fill:none;stroke:var(--dm-muted);stroke-width:2.5"/>
    <path d="M0 290 H470" class="dg-line"/>
    <text x="10" y="40" style="font-size:28px;font-weight:700">Hill</text>
    <text x="74" y="40" style="font-size:17px;fill:var(--dm-muted)">capability tasks</text>
    <text x="10" y="66" style="font-size:17px;fill:var(--dm-muted)">low pass rate, room to climb</text>
    <g style="fill:#fff;stroke:var(--dm-navy);stroke-width:2">
      <circle cx="120" cy="238" r="10"/>
      <circle cx="181" cy="183" r="10"/>
      <circle cx="239" cy="127" r="10"/>
    </g>
  </g>
  <!-- the task that graduates: at the top of the hill, then into the gate on click 3 -->
  <g v-click="1"><circle cx="322" cy="77" r="10"
    :style="$clicks >= 3 ? 'fill:var(--dm-purple);stroke:var(--dm-purple);stroke-width:2;transform:translate(236px, 196px)' : 'fill:#fff;stroke:var(--dm-navy);stroke-width:2'"
    style="transition: transform 0.9s, fill 0.3s"/></g>
  <!-- click 2: the gate, tasks that already work pass through it -->
  <g v-click="2">
    <path d="M490 290 H860" class="dg-line"/>
    <text x="600" y="40" style="font-size:28px;font-weight:700">Gate</text>
    <text x="672" y="40" style="font-size:17px;fill:var(--dm-muted)">regression tasks</text>
    <text x="600" y="66" style="font-size:17px;fill:var(--dm-muted)">pass nearly every time</text>
    <!-- two posts and a beam -->
    <rect x="630" y="120" width="14" height="170" style="fill:var(--dm-navy)"/>
    <rect x="734" y="120" width="14" height="170" style="fill:var(--dm-navy)"/>
    <rect x="620" y="108" width="138" height="14" style="fill:var(--dm-navy)"/>
    <!-- tasks passing through, each a navy dot with a check -->
    <g v-for="x in [600, 664, 692, 720, 784, 816, 848]" :key="x">
      <circle :cx="x" cy="273" r="10" style="fill:var(--dm-navy)"/>
      <path :d="`M${x - 5} 273 l3.5 3.5 l6 -7`" style="fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round"/>
    </g>
  </g>
  <!-- click 3: graduates -->
  <g v-click="3">
    <path d="M340 70 C 430 22, 540 80, 556 250" style="fill:none;stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:6 5" marker-end="url(#arr-32)"/>
    <text x="452" y="30" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">graduates</text>
  </g>
</svg>
