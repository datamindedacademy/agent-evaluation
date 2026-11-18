---
layout: default
outline: 19
tag: 'Does it work?'
clicks: 4
---

# When it runs code, check what it produced

<!--
The fourth kind: the agent writes code and runs it. A script, a migration, a report on the data.

[click] Don't read the code and guess whether it's right. Run it. The reference is tests it has to pass: coding benchmarks keep two kinds, tests that fail before the change and must pass after, and tests that passed before and must still pass. For a report, the reference is a query you trust: run both on the same data and compare the figures. The outcome is what the code produced, not the code.

[click] The code leaves things behind: files, temporary tables. Run the same task again in the same place and the second run finds what the first one left; it may pass thanks to the leftovers. Anthropic saw it in their own evals: Claude gained an unfair advantage on some tasks by reading the git history earlier trials had left behind.

[click] So every run starts in a fresh, empty room on the same data snapshot, and the room is thrown away afterwards. A fresh test schema per CI run, dropped when the run ends.

[click] And when a person reviews the result before anyone uses it, one good try out of three is enough: pass-at-k. Search, answer, act, run code: same station, but the reference, the grader and the count change with what the agent does. Now say a task fails. Why?
-->

<div class="tk-body">
<div class="tk-chip"><span class="i-ph-code-bold tk-icon" />Runs code<span class="tk-n">TASK 4 OF 4</span></div>

<div :style="{ visibility: $clicks >= 1 ? 'visible' : 'hidden' }" :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s">
<svg class="dg mt-5" viewBox="0 0 860 50">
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
<div class="mt-3"><span class="tk-ref"><span class="tk-cap">REFERENCE</span> tests that must pass, or a query you trust</span></div>
</div>

<svg v-if="$clicks >= 2" class="dg mt-3" :class="{ 'dg-dim': $clicks >= 4 }" style="transition: opacity 0.3s; max-height: 9.6rem; display: block; margin-left: auto; margin-right: auto" viewBox="0 0 800 214">
  <defs>
    <marker id="arr-19c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: var(--dm-coral)"/></marker>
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
    <path d="M326 87 H472" class="dg-line" style="stroke: var(--dm-coral); stroke-width: 2.4" marker-end="url(#arr-19c)"/>
    <text x="400" y="75" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">leftovers</text>
    <g class="dg-danger"><rect x="502" y="52" width="150" height="36" rx="4" style="fill:#fff"/><rect x="502" y="98" width="150" height="36" rx="4" style="fill:#fff"/></g>
    <text x="516" y="76" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:var(--dm-coral)">report.py</text>
    <text x="516" y="122" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:var(--dm-coral)">tmp_sales</text>
  </g>
  <text v-else x="620" y="98" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-navy)">fresh, empty room</text>
</svg>

<div v-if="$clicks >= 4" class="tk-take">pass@3: one good try in three is enough when a person reviews it</div>
</div>

<style>
.tk-body { display: flex; flex-direction: column; height: 22.6rem; }
.tk-chip { display: inline-flex; align-self: flex-start; align-items: center; gap: 0.55rem; padding: 0.35rem 0.9rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.05rem; color: var(--dm-navy); white-space: nowrap; }
.tk-icon { font-size: 1.4rem; color: var(--dm-purple); }
.tk-n { margin-left: 0.4rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; font-weight: 400; letter-spacing: 0.14em; color: var(--dm-muted); }
.tk-cap { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.tk-ref { display: inline-flex; align-items: center; gap: 0.6rem; padding: 0.3rem 1rem; border-radius: 999px; border: 1.5px solid var(--dm-purple); color: var(--dm-purple); font-weight: 700; font-size: 1.05rem; background: #fff; }
.tk-take { margin-top: auto; font-weight: 700; font-size: 1.3rem; color: var(--dm-purple); }
</style>
