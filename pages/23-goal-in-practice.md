---
layout: default
outline: 23
clicks: 3
practice: true
---

# How one team did it

<!--
From here on, everything is what our team really did with the knowledge agent: you'll see the IN PRACTICE label on every slide.

[click] The goal: one real complaint, once round the loop.

[click] The trade-off: we didn't build every slice at once. Start small and cheap, and add the next check when a hole asks for it.

[click] Where we stood: the first slice, automated tests, existed as a benchmark on one tool. The second, beta tester sessions with our employees, is where we learned most. The third, A/B testing in production, we don't run yet. [speaker: confirm the status of each slice] The complaint itself came out of the second slice, so first, where the team started: with the tools.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><EvalLoop uid="24" compact current="broken" /></div>
<div v-click="1" style="margin-top: 4rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">One real complaint, once round the loop.</p>
</div>
<div v-click="2" style="margin-top: 1.4rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Start small; add the check the last hole asked for.</p>
</div>

<svg v-click="3" class="dg" viewBox="0 0 860 92" style="margin-top: 1.6rem">
  <!-- the three slices of the cheese, small (callback): the slice paths and hole positions of slide 10; slice one done, slice two where we learned most, slice three not yet -->
  <g transform="translate(0 14) scale(0.4)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M46 44 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-navy);stroke-width:3"/>
    <circle cx="154" cy="28" r="9" style="fill:#fff;stroke:var(--dm-navy);stroke-width:2"/>
    <circle cx="134" cy="90" r="13" style="fill:#fff;stroke:var(--dm-navy);stroke-width:2"/>
  </g>
  <text x="92" y="26" class="dg-cap" style="font-size:14px;font-weight:700">AUTOMATED TESTS</text>
  <rect x="92" y="38" width="190" height="30" rx="15" style="fill:var(--dm-navy)"/>
  <text x="187" y="58" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fff">a benchmark on one tool</text>

  <g transform="translate(298 14) scale(0.4)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M142 44 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:3"/>
    <circle cx="30" cy="92" r="10" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2"/>
  </g>
  <text x="390" y="26" class="dg-cap" style="font-size:14px;font-weight:700;fill:var(--dm-purple)">BETA TESTER SESSIONS</text>
  <rect x="390" y="38" width="140" height="30" rx="15" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2"/>
  <text x="460" y="58" text-anchor="middle" style="font-size:14px;font-weight:700;fill:var(--dm-purple)">with employees</text>

  <g transform="translate(624 14) scale(0.4)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M20 84 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 z" fill-rule="evenodd" style="fill:#fff;stroke:#c4c3d0;stroke-width:2;stroke-dasharray:6 5"/>
    <circle cx="162" cy="28" r="11" style="fill:#fff;stroke:#c4c3d0;stroke-width:2"/>
  </g>
  <text x="716" y="26" class="dg-cap" style="font-size:14px;font-weight:700;fill:var(--dm-muted)">PRODUCTION</text>
  <rect x="716" y="38" width="140" height="30" rx="15" style="fill:var(--dm-surface)"/>
  <text x="786" y="58" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">A/B tests: not yet</text>
</svg>
