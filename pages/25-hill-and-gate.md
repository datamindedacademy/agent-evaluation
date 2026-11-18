---
layout: default
outline: 25
tag: 'Better or worse?'
clicks: 4
---

# Better where you aimed, nothing else broke

<!--
Better or worse is two questions, and two kinds of test. Hill and gate are the two halves of the first slice of the cheese, the automated tests: the hill for what doesn't work yet, the gate for what does.

[click] Better where you aimed: the hill. These are capability tasks, the ones the agent doesn't pass every run yet. Height is how often a task passes: at the foot it never does, at the top it passes every run. Every change aimed at them should move them up.

[click] Nothing else broke: the gate. These are regression tasks, everything that already works, re-run on the same snapshot after every change and counted with pass-hat-k: every run must pass, so one lucky run can't hide what you broke. You've had one of those: the backfill fix that breaks yesterday's partition.

[click] A task that passes every run graduates from the hill to the gate.

[click] And the gate runs like your tests: a pytest suite in CI, one test per task, and a red build stops the change from merging. A red build tells you that something broke, not why; for that you read the trace.
-->

<svg class="dg mt-2" viewBox="0 0 880 300" style="max-height: 20rem">
  <defs>
    <marker id="arr-25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the hill: capability tasks, not yet every run -->
  <g v-click="1">
    <text x="10" y="24" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">THE HILL · CAPABILITY TASKS</text>
    <path d="M10 270 C 180 270, 260 100, 390 90 C 428 90, 432 270, 468 270 Z" style="fill:var(--dm-surface)"/>
    <path d="M10 270 C 180 270, 260 100, 390 90 C 428 90, 432 270, 468 270" style="fill:none;stroke:var(--dm-muted);stroke-width:2.5"/>
    <path d="M10 270 H468" class="dg-line"/>
    <!-- what height means -->
    <path d="M10 90 H380" style="fill:none;stroke:var(--dm-muted);stroke-width:1;stroke-dasharray:3 4"/>
    <text x="10" y="80" class="dg-note" style="font-size:14px;fill:var(--dm-muted)">passes every run</text>
    <text x="10" y="292" class="dg-note" style="font-size:14px;fill:var(--dm-muted)">never passes</text>
    <g style="fill:var(--dm-muted);opacity:0.5">
      <circle cx="232" cy="171" r="8"/>
      <circle cx="283" cy="133" r="8"/>
      <circle cx="334" cy="104" r="8"/>
    </g>
    <!-- the task you're fixing: low, then up the hill on click 3 (dot and label move separately so the label clears "graduates") -->
    <circle cx="123" cy="243" r="10" style="fill:var(--dm-purple);transition: transform 0.8s" :style="$clicks >= 3 ? 'transform: translate(267px, -153px)' : ''"/>
    <text x="20" y="200" style="font-size:16px;font-weight:700;fill:var(--dm-purple);transition: transform 0.8s" :style="$clicks >= 3 ? 'transform: translate(245px, -142px)' : ''"><tspan x="20">the task</tspan><tspan x="20" dy="18">you're fixing</tspan></text>
  </g>
  <!-- the gate: regression tasks, everything that already works -->
  <g v-click="2">
    <text x="480" y="24" class="dg-cap" style="font-size:13px;fill:var(--dm-navy)">THE GATE · REGRESSION TASKS</text>
    <rect x="488" y="40" width="392" height="230" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.2"/>
    <rect x="480" y="40" width="8" height="230" style="fill:var(--dm-navy)"/>
    <rect v-for="i in 20" :key="i" :x="569 + ((i - 1) % 7) * 34" :y="68 + Math.floor((i - 1) / 7) * 34" width="24" height="24" rx="3" style="fill:var(--dm-navy)"/>
    <text x="684" y="210" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;font-weight:700;letter-spacing:0.14em;fill:var(--dm-navy)">PASS^K</text>
    <text x="684" y="240" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">everything that already works</text>
  </g>
  <!-- graduates: from the top of the hill into the gate -->
  <g v-click="3">
    <path d="M404 92 C 432 92, 452 110, 476 122" style="fill:none;stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:5 4" marker-end="url(#arr-25)"/>
    <text x="434" y="66" text-anchor="middle" style="font-size:16px;font-weight:700;fill:var(--dm-purple)">graduates</text>
    <!-- it joins the gate as one more square -->
    <rect x="773" y="136" width="24" height="24" rx="3" style="fill:var(--dm-purple)"/>
  </g>
</svg>

<div class="grid gap-x-16 mt-2 items-center" style="grid-template-columns: 1fr 1fr">
  <div />
  <div v-click="4" class="flex items-center gap-2 px-3 py-2 text-lg" style="border: 1.5px solid var(--dm-navy); border-radius: 6px; color: var(--dm-navy)">
    <span class="i-ph-x-circle-bold" style="color: var(--dm-coral)" />
    <span>pytest in CI · a red build blocks the merge</span>
  </div>
</div>
