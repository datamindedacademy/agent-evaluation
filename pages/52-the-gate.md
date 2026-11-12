---
layout: default
outline: 52
tag: 'Better or worse?'
practice: true
clicks: 3
---

# Nothing broke: the gate

<!--
The second question: does everything that worked still work? That's the gate: tasks the agent already does well.

[click] It should stay green, and any drop is a regression: something that used to work and now doesn't, because of a change somewhere else. You've had one: the backfill fix that breaks yesterday's partition. A skill for comparing papers could break a plain lookup; sharing could break reading. So the gate is counted with pass-hat-k: every run must pass, so one lucky run can't hide what you broke.

[click] Where do gate tasks come from? From the hill. A task that passes reliably graduates. The 2023-paper question started on the hill; after the "compare papers" fix, once it passed every one of its runs, [speaker: how many runs], it joined the 41 questions users were happy with: that's the team's gate, re-run on the same snapshot after every change. On the task map from the test-set part, those are the dots now in navy.

[click] And the gate only grows. The day sharing ships, the 41 reading questions stay, and once the sharing tasks pass reliably, they graduate too. So you ship the feature knowing it's better where you aimed, and that reading still works. That's the trade-off from the start of this part: 41 questions, several runs each, on every change. [speaker: what one gate run costs and how long it takes]. The gate has to run on every change, with nobody watching. How?
-->

<div class="grid items-center mt-4" style="grid-template-columns: 17rem 1fr; gap: 1rem">
<svg v-click="2" class="dg" viewBox="0 0 300 260">
  <path d="M0 230 C 90 230, 140 70, 210 70 C 260 70, 285 160, 300 230 Z" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:2"/>
  <text x="10" y="254" class="dg-cap" style="font-size:12px;font-weight:700;fill:var(--dm-muted)">THE HILL</text>
  <circle cx="210" cy="58" r="11" style="fill:var(--dm-purple)"/>
  <path d="M224 54 C 260 30, 290 40, 320 70" style="fill:none;stroke:var(--dm-purple);stroke-width:2.5;stroke-dasharray:6 4" marker-end="url(#arr-52)"/>
  <defs><marker id="arr-52" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
  <text x="150" y="20" text-anchor="middle" style="font-size:17px;font-weight:700;fill:var(--dm-purple)">graduates</text>
  <text x="190" y="140" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-purple)">2023-paper question</text>
  <text v-click="3" x="190" y="162" text-anchor="middle" style="font-size:15px;fill:var(--dm-purple)">+ sharing tasks</text>
</svg>
<div class="gt-gate">
  <div class="flex items-baseline justify-between"><div class="gt-cap">THE GATE</div><div class="text-lg font-bold" style="color: var(--dm-navy)">stays green · pass^k</div></div>
  <div class="flex items-center gap-5 mt-2">
<svg class="dg" viewBox="0 0 300 180" style="width: 17rem; flex: none">
  <rect x="20" y="20" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="50" y="20" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="80" y="20" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="110" y="20" width="22" height="22" rx="5" :style="$clicks === 1 ? 'fill:var(--dm-coral)' : 'fill:var(--dm-navy)'" style="transition: fill 0.3s"/>
  <rect x="140" y="20" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="170" y="20" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="200" y="20" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="230" y="20" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="260" y="20" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="20" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="50" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="80" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="110" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="140" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="170" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="200" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="230" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="260" y="50" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="20" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="50" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="80" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="110" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="140" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="170" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="200" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="230" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="260" y="80" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="20" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="50" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="80" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="110" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="140" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="170" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="200" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="230" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="260" y="110" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="20" y="140" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="50" y="140" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="80" y="140" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="110" y="140" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect x="140" y="140" width="22" height="22" rx="5" style="fill:var(--dm-navy)"/>
  <rect v-click="2" x="170" y="140" width="22" height="22" rx="5" style="fill:var(--dm-purple)"/>
  <rect v-click="3" x="200" y="140" width="22" height="22" rx="5" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.5"/>
  <rect v-click="3" x="230" y="140" width="22" height="22" rx="5" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.5"/>
  <rect v-click="3" x="260" y="140" width="22" height="22" rx="5" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.5"/>
</svg>
    <div>
      <div class="text-lg font-bold" style="color: var(--dm-navy)">41 questions users were happy with</div>
      <div v-click="2" class="mt-2"><DmTaskMap thumb="gate" style="width: 10rem" /></div>
    </div>
  </div>
</div>
</div>

<div v-click="1"><div class="mt-4 flex flex-wrap items-center justify-center gap-x-4 gap-y-1 text-lg whitespace-nowrap" :class="{ 'dg-dim': $clicks >= 2 }">
  <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">find a paper <span style="color: var(--dm-navy)">✓</span></span>
  <span style="color: var(--dm-muted)">→ after a fix →</span>
  <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">find a paper <span style="color: var(--dm-coral)">✗</span></span>
  <span class="font-bold" style="color: var(--dm-coral)">a regression</span>
  <span class="text-sm" style="color: var(--dm-muted)">illustrative</span>
</div></div>

<div v-click="3" class="mt-3 text-center text-xl font-bold" style="color: var(--dm-purple)">Better where you aimed, and reading still works.</div>

<style>
.gt-gate { padding: 1rem 1.3rem; border-radius: 0.9rem; border: 2.5px solid var(--dm-navy); border-left-width: 10px; }
.gt-cap { font-family: ui-monospace, Menlo, monospace; font-size: 0.9rem; letter-spacing: 0.14em; color: var(--dm-navy); font-weight: 700; }
</style>
