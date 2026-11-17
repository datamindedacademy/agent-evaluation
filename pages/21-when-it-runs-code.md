---
layout: default
outline: 21
tag: 'The grader'
whatif: code
clicks: 4
---

# When it runs code, check what it produced

<!--
The second what if: it runs code. An employee asks for a report on the data, and the agent writes a Python script.

[click] Don't read the script and guess whether it's right. Run it, and compare its figures with a reference query on the same data. The reference query is the answer key for a report. The outcome is the numbers, not the code.

[click] The script leaves things behind: files, temporary tables. Run the same task again in the same place and the second run finds what the first one left; it may pass thanks to the leftovers. Anthropic saw it in their own evals: Claude gained an unfair advantage on some tasks by reading the git history earlier trials had left behind.

[click] So every run starts in a fresh, empty room on the same data snapshot, and the room is thrown away afterwards. A fresh test schema per CI run, dropped when the run ends.

[click] And a person reads the report before anyone uses it, so one good try out of three is enough: pass-at-k. Reads, acts, runs code: the same loop, but what you check at the end changes with what the agent can change.
-->

<DmAgents tile="code" />

<div :style="{ visibility: $clicks >= 1 ? 'visible' : 'hidden' }">
<svg class="dg mt-4" viewBox="0 0 860 50" :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s">
  <g class="dg-node"><rect x="0" y="3" width="150" height="44" rx="3" style="stroke:var(--dm-navy)"/></g>
  <text x="75" y="31" text-anchor="middle" style="font-size:15px;font-family:ui-monospace,Menlo,monospace">report.py</text>
  <text x="205" y="18" text-anchor="middle" class="dg-note" style="font-size:14px">run it</text>
  <path d="M156 25 H246" class="dg-line"/><path d="M245 19 L254 25 L245 31 z" fill="#080635"/>
  <g class="dg-node"><rect x="260" y="3" width="150" height="44" rx="3" style="stroke:var(--dm-navy)"/></g>
  <text x="335" y="31" text-anchor="middle" style="font-size:15px">its figures</text>
  <text x="450" y="35" text-anchor="middle" style="font-size:28px;font-weight:700;fill:var(--dm-purple)">=</text>
  <g class="dg-node"><rect x="490" y="3" width="300" height="44" rx="3" style="stroke:var(--dm-navy)"/></g>
  <text x="640" y="31" text-anchor="middle" style="font-size:15px">reference query · same data</text>
</svg>
</div>

<svg v-if="$clicks >= 2" class="dg mt-3" :class="{ 'dg-dim': $clicks >= 4 }" style="transition: opacity 0.3s; max-height: 12.5rem; display: block; margin-left: auto; margin-right: auto" viewBox="0 0 800 214">
  <defs>
    <marker id="arr-22c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: var(--dm-coral)"/></marker>
  </defs>
  <rect x="0" y="174" width="800" height="36" rx="4" style="fill: var(--dm-surface)"/>
  <text x="400" y="198" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">same data snapshot</text>
  <g :class="{ 'dg-dim': $clicks >= 3 }">
    <g class="dg-node"><rect x="40" y="10" width="280" height="154" rx="6"/></g>
    <text x="58" y="38" class="dg-cap" style="font-size:13px">RUN 1</text>
    <rect x="62" y="52" width="150" height="36" rx="4" style="fill: var(--dm-surface)"/>
    <text x="76" y="76" style="font-family:ui-monospace,Menlo,monospace;font-size:15px">report.py</text>
    <rect x="62" y="98" width="150" height="36" rx="4" style="fill: var(--dm-surface)"/>
    <text x="76" y="122" style="font-family:ui-monospace,Menlo,monospace;font-size:15px">tmp_sales</text>
    <g v-if="$clicks >= 3"><text x="266" y="88" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">thrown</text><text x="266" y="108" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">away</text></g>
  </g>
  <g class="dg-node"><rect x="480" y="10" width="280" height="154" rx="6"/></g>
  <text x="498" y="38" class="dg-cap" style="font-size:13px">RUN 2</text>
  <g v-if="$clicks < 3">
    <path d="M326 87 H472" class="dg-line" style="stroke: var(--dm-coral); stroke-width: 2.4" marker-end="url(#arr-22c)"/>
    <text x="400" y="75" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">leftovers</text>
    <g class="dg-danger"><rect x="502" y="52" width="150" height="36" rx="4" style="fill:#fff"/><rect x="502" y="98" width="150" height="36" rx="4" style="fill:#fff"/></g>
    <text x="516" y="76" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:var(--dm-coral)">report.py</text>
    <text x="516" y="122" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:var(--dm-coral)">tmp_sales</text>
  </g>
  <text v-else x="620" y="98" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-navy)">fresh, empty room</text>
</svg>

<div v-if="$clicks >= 4" class="mt-2 text-center"><span class="px-4 py-1 rounded-full font-bold" style="background: var(--dm-gray); color: var(--dm-navy); font-size: 1.05rem">pass@3 · a person checks the report</span></div>
