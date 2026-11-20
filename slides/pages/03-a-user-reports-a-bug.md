---
layout: default
outline: 3
tag: 'The question'
clicks: 5
---

# A user reports a bug

<!--
Monday morning, a message from the analyst. "Your agent told me the dashboard refresh had failed and that it reran it. The dashboard is still empty." It was the load, not the refresh.

[click] So you fix it. You add a line to the prompt, "check the loads before the dashboard", ask the question twice, the answers look fine.

[click] Did it work? Or did you get lucky twice? And did your line break something else, a question that used to work?

[click] It's the same when nothing broke and you want more: a new tool, say, to restart stuck streams. Same two questions.

[click] That's what this module is about. **Evaluation** means knowing whether a change to your agent worked, bug fix or feature, before your users tell you.

[click] It has a price. Measuring costs time and experts. Not measuring costs users. How much measuring you need, we answer at the end.

Source: Anthropic, Demystifying evals for AI agents, 2026-01-09, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ("Teams can't distinguish real regressions from noise", as a limit of building without evals).
-->

<svg class="dg" viewBox="0 0 860 250" style="margin-top: 0.6rem">
  <defs>
    <marker id="arr-03" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- state 01: the bug report, a user message with a coral bug badge -->
  <g :class="{ 'dg-dim': $clicks >= 2 }">
    <g transform="translate(18 60) scale(1.2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <path d="M64 8 h242 a10 10 0 0 1 10 10 v80 a10 10 0 0 1 -10 10 h-242 a10 10 0 0 1 -10 -10 v-38 l-10 -6 l10 -2 v-34 a10 10 0 0 1 10 -10 z" style="fill:#fff;stroke:var(--dm-navy);stroke-width:2"/>
    <text x="68" y="40" class="ub3-msg">It said the dashboard refresh</text>
    <text x="68" y="64" class="ub3-msg">failed and reran it.</text>
    <text x="68" y="88" class="ub3-msg">The dashboard is still empty.</text>
    <circle cx="314" cy="12" r="18" style="fill:var(--dm-coral)"/>
    <foreignObject x="300" y="-2" width="28" height="28"><div class="ub3-fo" style="color:#fff"><i class="i-ph-bug-bold"/></div></foreignObject>
  </g>
  <!-- click 1: the quick fix, a line added to the prompt, tried twice -->
  <g v-click="1">
    <g :class="{ 'dg-dim': $clicks >= 2 }">
      <path d="M320 58 H364" class="dg-line" style="stroke-width:2" marker-end="url(#arr-03)"/>
      <rect x="370" y="8" width="250" height="100" rx="8" style="fill:#fff;stroke:var(--dm-navy);stroke-width:2"/>
      <text x="386" y="32" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">PROMPT</text>
      <rect x="386" y="42" width="180" height="6" rx="3" style="fill:var(--dm-lilac)"/>
      <text x="386" y="74" class="ub3-add">+ check the loads</text>
      <text x="402" y="96" class="ub3-add">before the dashboard</text>
      <g v-for="x in [370, 500]" :key="x">
        <rect :x="x" y="120" width="120" height="30" rx="15" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2"/>
        <path :d="`M${x + 14} 135 l4 4 l8 -9`" style="fill:none;stroke:var(--dm-muted);stroke-width:2;stroke-linecap:round;stroke-linejoin:round"/>
        <text :x="x + 72" y="141" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">looks fine</text>
      </g>
    </g>
  </g>
  <!-- click 2: the two questions -->
  <g v-click="2">
    <path d="M622 58 C 644 58, 640 92, 658 92" class="dg-line" style="stroke-width:2" marker-end="url(#arr-03)"/>
    <g :class="$clicks >= 4 ? 'ub3-q-done' : 'ub3-q-now'">
      <text x="668" y="100" class="ub3-q">Did it work?</text>
      <text x="668" y="148" class="ub3-q">Did anything</text>
      <text x="668" y="176" class="ub3-q">else break?</text>
    </g>
  </g>
  <!-- click 3: the other way in, a new feature, into the same two questions -->
  <g v-click="3">
    <g :class="{ 'dg-dim': $clicks >= 4 }">
      <rect x="44" y="164" width="272" height="78" rx="8" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.4"/>
      <foreignObject x="58" y="186" width="34" height="34"><div class="ub3-fo" style="color:var(--dm-purple);font-size:30px"><i class="i-ph-plus-circle-bold"/></div></foreignObject>
      <text x="104" y="194" class="dg-cap" style="font-size:13px">NEW FEATURE</text>
      <text x="104" y="222" style="font-size:18px;font-weight:700">restart stuck streams</text>
      <path d="M318 203 H600 C 636 203, 636 168, 658 166" class="dg-line" style="stroke-width:2" marker-end="url(#arr-03)"/>
    </g>
  </g>
</svg>

<div class="ub3-row">
  <div v-click="4" class="ub3-band"><span class="ub3-term">Evaluation</span>: knowing a change worked before your users tell you.</div>
  <div v-click="5" class="ub3-chips">
    <div class="ub3-chip">measuring: time, experts</div>
    <div class="ub3-chip ub3-coral">not measuring: users</div>
  </div>
</div>

<style>
.ub3-fo { display: flex; align-items: center; justify-content: center; width: 100%; height: 100%; font-size: 22px; }
.dg .ub3-msg { font-size: 17px; }
.dg .ub3-add { font-size: 17px; font-weight: 700; fill: var(--dm-purple); }
.dg .ub3-q { font-size: 26px; font-weight: 700; transition: fill 0.3s; }
.dg .ub3-q-now .ub3-q { fill: var(--dm-purple); }
.dg .ub3-q-done .ub3-q { fill: var(--dm-navy); }
.ub3-row { display: flex; align-items: center; gap: 1.2rem; margin-top: 1.1rem; }
.ub3-band { flex: 1; padding: 0.9rem 1.2rem; border-radius: 8px; background: var(--dm-surface); font-size: 1.15rem; color: var(--dm-navy); }
.ub3-term { font-weight: 700; color: var(--dm-purple); }
.ub3-chips { display: flex; flex-direction: column; gap: 0.45rem; }
.ub3-chip { padding: 0.3rem 0.9rem; border-radius: 999px; border: 2px solid var(--dm-lilac); color: var(--dm-navy); font-size: 0.95rem; white-space: nowrap; }
.ub3-coral { border-color: var(--dm-coral); color: var(--dm-coral); font-weight: 700; }
</style>
