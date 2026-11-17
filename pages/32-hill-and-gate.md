---
layout: default
outline: 32
tag: 'Better or worse?'
practice: true
clicks: 4
---

# Better where we aimed, nothing else broke

<!--
Better or worse is two questions.

[click] Better where we aimed: the hill. Height is how often a task passes: at the foot it never does, at the top it passes every run. We call it the hill because you climb it: every change aimed at these tasks should move them up. The hill holds the tasks that don't pass every run yet. Her question went on it, low.

[click] Nothing else broke: the gate. The 41 from the beta tester sessions, the questions users were happy with, re-run on the same snapshot after every change, counted with pass-hat-k: every run must pass, so one lucky run can't hide what you broke. A compare-papers skill could break a plain lookup. You've had one of those: the backfill fix that breaks yesterday's partition.

[click] With the skill, her question climbed. A task that passes every run graduates from the hill to the gate, and hers did [speaker: how many runs]: the gate is now the 41 plus hers.

[click] And the gate runs like your tests: a pytest suite in CI, one test per task, and a red build stops the change from merging [speaker: how the team runs its gate in CI]. A red build tells you that something broke, not why; for that you read the trace.
-->

<svg class="dg mt-2" viewBox="0 0 880 300" style="max-height: 20rem">
  <defs>
    <marker id="arr-33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the hill: tasks it fails today -->
  <g v-click="1">
    <text x="10" y="24" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">THE HILL · NOT YET EVERY RUN</text>
    <path d="M10 270 C 180 270, 260 100, 390 90 C 428 90, 432 270, 468 270 Z" style="fill:var(--dm-surface)"/>
    <path d="M10 270 C 180 270, 260 100, 390 90 C 428 90, 432 270, 468 270" style="fill:none;stroke:var(--dm-muted);stroke-width:2.5"/>
    <path d="M10 270 H468" class="dg-line"/>
    <!-- what height means -->
    <path d="M10 90 H380" style="fill:none;stroke:var(--dm-muted);stroke-width:1;stroke-dasharray:3 4"/>
    <text x="10" y="80" class="dg-note" style="font-size:14px;fill:var(--dm-muted)">passes every run</text>
    <text x="10" y="292" class="dg-note" style="font-size:14px;fill:var(--dm-muted)">never passes</text>
    <g style="fill:var(--dm-muted);opacity:0.5">
      <circle cx="180" cy="210" r="8"/>
      <circle cx="232" cy="171" r="8"/>
      <circle cx="283" cy="133" r="8"/>
    </g>
    <!-- her question: low, then up the hill on click 3 -->
    <g :style="$clicks >= 3 ? 'transform: translate(267px, -153px)' : ''" style="transition: transform 0.8s">
      <circle cx="123" cy="243" r="10" style="fill:var(--dm-purple)"/>
      <text x="20" y="225" style="font-size:16px;font-weight:700;fill:var(--dm-purple)">her question</text>
    </g>
  </g>
  <!-- the gate: what already works -->
  <g v-click="2">
    <text x="480" y="24" class="dg-cap" style="font-size:13px;fill:var(--dm-navy)">THE GATE · STILL PASSES</text>
    <rect x="488" y="40" width="392" height="230" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.2"/>
    <rect x="480" y="40" width="8" height="230" style="fill:var(--dm-navy)"/>
    <rect v-for="i in 41" :key="i" :x="563 + ((i - 1) % 9) * 28" :y="72 + Math.floor((i - 1) / 9) * 28" width="18" height="18" rx="3" style="fill:var(--dm-navy)"/>
    <text x="684" y="232" text-anchor="middle" style="font-size:15px;font-weight:700">41 from the sessions · <tspan style="font-family:ui-monospace,Menlo,monospace;font-size:13px;letter-spacing:0.14em;fill:var(--dm-navy)">PASS^K</tspan></text>
    <text x="684" y="256" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">questions users were happy with</text>
  </g>
  <!-- graduates: from the top of the hill into the gate -->
  <g v-click="3">
    <path d="M404 92 C 432 92, 452 110, 476 122" style="fill:none;stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:5 4" marker-end="url(#arr-33)"/>
    <text x="434" y="66" text-anchor="middle" style="font-size:16px;font-weight:700;fill:var(--dm-purple)">graduates</text>
    <!-- hers joins the gate as the 42nd square -->
    <rect x="703" y="184" width="18" height="18" rx="3" style="fill:var(--dm-purple)"/>
  </g>
</svg>

<div class="grid gap-x-16 mt-2 items-center" style="grid-template-columns: 1fr 1fr">
  <div />
  <div v-click="4" class="flex items-center gap-2 px-3 py-2 text-lg" style="border: 1.5px solid var(--dm-navy); border-radius: 6px; color: var(--dm-navy)">
    <span class="i-ph-x-circle-bold" style="color: var(--dm-coral)" />
    <span>pytest in CI · a red build blocks the merge</span>
  </div>
</div>
