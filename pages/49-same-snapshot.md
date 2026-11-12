---
layout: default
outline: 49
tag: 'Better or worse?'
practice: true
clicks: 4
---

# Same snapshot, only the agent changed

<!--
How do we tell the two apart? You already know the answer from the first hour: hold still what you can, repeat what you can't, record everything. Here it is for one real comparison.

[click] Hold still. The agent is code, so every run records its commit. The sources are data, so both versions run on the same snapshot: a dated copy, the table you query as of a date.

[click] Repeat. One run proves nothing: re-run the same version and the pass count moves. A 2026 study collected 60,000 runs on a public coding benchmark, SWE-bench Verified: depending only on which single run you pick, the pass rate shifts by 2.2 to 6.0 points. So each question runs a few times, and the rule is: if you can get the gap by re-running the same version, it's noise.

[click] Record. Every result carries a label: the question, the agent commit, the sources snapshot, the trace, the verdict. You keep the same for every pipeline run. Put two labels side by side and the diff points at what changed. The full label, and a fresh room for an agent that runs code, are in the backups.

[click] So: old agent and new agent, same snapshot, several runs each. The old one misses the 2023 paper, the new one finds it. Only the agent changed, so the fix did it. And once you repeat, how do you count?
-->

<div class="mt-1 text-lg" style="color: var(--dm-muted)">From the first hour: hold still · repeat · record</div>

<svg class="dg mt-4" viewBox="0 0 880 320">
  <!-- two agents, one question -->
  <g v-for="(l, i) in [['OLD AGENT', 'a3f9c21'], ['NEW AGENT', 'e71b04d']]" :key="l[0]">
    <rect x="30" :y="72 + i * 90" width="220" height="50" rx="10" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.5"/>
    <text x="48" :y="93 + i * 90" class="dg-cap" style="font-size:12px;font-weight:700;fill:var(--dm-navy)">{{ l[0] }}</text>
    <text v-if="$clicks >= 1" x="48" :y="113 + i * 90" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;fill:var(--dm-purple)">agent@{{ l[1] }}</text>
    <path :d="'M250 ' + (97 + i * 90) + ' H545'" style="stroke:var(--dm-lilac);stroke-width:2"/>
  </g>
  <!-- HOLD STILL: one snapshot under both -->
  <g v-click="1">
    <text x="30" y="56" class="dg-cap" style="font-size:12px;font-weight:700">HOLD STILL</text>
    <path d="M545 97 V252" style="stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:4 4"/>
    <circle cx="545" cy="97" r="4" style="fill:var(--dm-purple)"/><circle cx="545" cy="187" r="4" style="fill:var(--dm-purple)"/>
    <rect x="30" y="252" width="560" height="46" rx="23" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="310" y="281" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:var(--dm-purple)">sources@snapshot-20260910 · the same for both</text>
  </g>
  <!-- REPEAT: several runs per agent -->
  <g v-click="2">
    <text x="285" y="56" class="dg-cap" style="font-size:12px;font-weight:700">REPEAT · 5 RUNS EACH</text>
    <circle cx="300" cy="97" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-coral);stroke:var(--dm-coral)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="300" y="103" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✗</text>
    <circle cx="345" cy="97" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-coral);stroke:var(--dm-coral)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="345" y="103" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✗</text>
    <circle cx="390" cy="97" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-navy);stroke:var(--dm-navy)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="390" y="103" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✓</text>
    <circle cx="435" cy="97" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-coral);stroke:var(--dm-coral)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="435" y="103" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✗</text>
    <circle cx="480" cy="97" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-coral);stroke:var(--dm-coral)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="480" y="103" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✗</text>
    <circle cx="300" cy="187" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-navy);stroke:var(--dm-navy)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="300" y="193" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✓</text>
    <circle cx="345" cy="187" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-navy);stroke:var(--dm-navy)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="345" y="193" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✓</text>
    <circle cx="390" cy="187" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-navy);stroke:var(--dm-navy)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="390" y="193" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✓</text>
    <circle cx="435" cy="187" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-navy);stroke:var(--dm-navy)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="435" y="193" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✓</text>
    <circle cx="480" cy="187" r="15" :style="$clicks >= 4 ? 'fill:var(--dm-navy);stroke:var(--dm-navy)' : 'fill:#fff;stroke:var(--dm-purple)'" style="stroke-width:2;transition: fill 0.4s"/>
    <text v-if="$clicks >= 4" x="480" y="193" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✓</text>
    <text x="285" y="232" :style="$clicks >= 4 ? 'opacity:0' : ''" style="font-size:14px;fill:var(--dm-muted)">same version, different count: noise</text>
  </g>
  <!-- RECORD: every run carries a label -->
  <g v-click="3" :class="{ 'dg-dim': $clicks >= 4 }">
    <path d="M490 86 L552 50" style="stroke:var(--dm-purple);stroke-width:1.5"/>
    <rect x="552" y="8" width="328" height="72" rx="10" style="fill:var(--dm-card);stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="568" y="32" class="dg-cap" style="font-size:12px;font-weight:700">RECORD · EVERY RUN'S LABEL</text>
    <text x="568" y="62" style="font-size:14px;fill:var(--dm-navy)">question · commit · snapshot · trace · verdict</text>
  </g>
  <!-- the verdict: only the agent changed -->
  <g v-click="4">
    <text x="610" y="104" style="font-size:22px;font-weight:700;fill:var(--dm-coral)">misses the 2023 paper</text>
    <text x="610" y="194" style="font-size:22px;font-weight:700;fill:var(--dm-navy)">finds it, every run</text>
  </g>
</svg>

<div v-click="4" class="text-center text-xl font-bold" style="color: var(--dm-purple)">Same snapshot, several runs. Only the agent changed.</div>
