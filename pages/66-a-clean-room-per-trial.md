---
layout: default
outline: 66
tag: 'Backup'
whatif: code
clicks: 3
---

# Every run starts clean

<!--
The knowledge agent only reads, so freezing its sources is enough to hold its world still. Now picture its next stage.

[click] What if it runs code? An employee asks for a report, and the agent writes a Python script and runs it. The script leaves things behind: files, temporary tables.

[click] Run the same task again in the same place, and the second run finds what the first one left. It may pass thanks to the leftovers, or fail because of them; either way you measure the leftovers, not the agent. Anthropic saw it in their own evals: Claude gained an unfair advantage on some tasks by reading the git history that earlier trials had left behind.

[click] So every run starts in a fresh, empty room on the same data snapshot, and the room is thrown away afterwards. You already do this: a fresh test schema for every CI run, dropped when the run ends. No leftovers between runs. Now we hold still everything we can: the agent, the sources, the room. But a month from now, how do you know which agent and which snapshot gave a result?
-->

<div v-click="1" class="flex items-center gap-3 mt-1"><DmAgents tile="code" /><span style="color: var(--dm-muted)">leaves files and tables behind</span></div>

<svg class="dg mt-3" style="max-height: 19rem; display: block; margin-left: auto; margin-right: auto" viewBox="0 0 800 214">
  <defs>
    <marker id="arr-48c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: var(--dm-coral)"/></marker>
  </defs>
  <rect x="0" y="174" width="800" height="36" rx="4" style="fill: var(--dm-surface)"/>
  <text x="400" y="198" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:var(--dm-muted)">sources@snapshot-20260910</text>
  <g v-click="1">
    <g :class="{ 'dg-dim': $clicks >= 3 }">
      <g class="dg-node"><rect x="40" y="10" width="280" height="154" rx="6"/></g>
      <text x="58" y="38" class="dg-cap" style="font-size:13px">RUN 1</text>
      <rect x="62" y="52" width="150" height="36" rx="4" style="fill: var(--dm-surface)"/>
      <text x="76" y="76" style="font-family:ui-monospace,Menlo,monospace;font-size:15px">report.py</text>
      <rect x="62" y="98" width="150" height="36" rx="4" style="fill: var(--dm-surface)"/>
      <text x="76" y="122" style="font-family:ui-monospace,Menlo,monospace;font-size:15px">tmp_sales</text>
    </g>
    <g v-if="$clicks >= 3"><text x="266" y="88" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">thrown</text><text x="266" y="108" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">away</text></g>
  </g>
  <g v-click="2">
    <g class="dg-node"><rect x="480" y="10" width="280" height="154" rx="6"/></g>
    <text x="498" y="38" class="dg-cap" style="font-size:13px">RUN 2</text>
    <g v-if="$clicks < 3">
      <path d="M326 87 H472" class="dg-line" style="stroke: var(--dm-coral); stroke-width: 2.4" marker-end="url(#arr-48c)"/>
      <text x="400" y="75" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">leftovers</text>
      <g class="dg-danger"><rect x="502" y="52" width="150" height="36" rx="4" style="fill:#fff"/><rect x="502" y="98" width="150" height="36" rx="4" style="fill:#fff"/></g>
      <text x="516" y="76" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:var(--dm-coral)">report.py</text>
      <text x="516" y="122" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:var(--dm-coral)">tmp_sales</text>
    </g>
    <g v-else>
      <text x="620" y="98" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-navy)">fresh, empty room</text>
    </g>
  </g>
</svg>

<div v-click="3" class="text-center mt-2">
  <div class="text-2xl font-bold" style="color: var(--dm-purple)">No leftovers between runs.</div>
  <div class="mt-1" style="color: var(--dm-muted)">like a fresh test schema per CI run</div>
</div>
