---
layout: default
outline: 64
tag: What's underneath, and the tools
agent: analyst
---

# The room is a variable too

<!--
A clean room is not a neutral room.

[click] Anthropic ran the same benchmark, Terminal-Bench 2.0, with different container limits: memory and CPU. The most and least generous setups differed by 6 points. Same model, same tasks.

[click] So write the limits down next to the score, like the model id. And be careful with leaderboard gaps under 3 points: they may just be a bigger machine.
-->

<div v-click><svg class="dg" viewBox="0 0 860 300">
  <defs>
    <marker id="arr-55" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-node">
    <rect x="60" y="150" width="140" height="90" rx="6"/>
    <rect x="570" y="40" width="250" height="200" rx="6"/>
  </g>
  <text x="130" y="266" text-anchor="middle" class="dg-cap">TIGHT LIMITS</text>
  <text x="130" y="284" text-anchor="middle" class="dg-note">memory + CPU</text>
  <text x="695" y="266" text-anchor="middle" class="dg-cap">GENEROUS LIMITS</text>
  <text x="695" y="284" text-anchor="middle" class="dg-note">memory + CPU</text>
  <path d="M215 195 H555" class="dg-line" marker-start="url(#arr-55)" marker-end="url(#arr-55)"/>
  <text x="385" y="175" text-anchor="middle" style="font-size:44px;font-weight:700;fill:var(--dm-purple)">6 points</text>
  <text x="385" y="222" text-anchor="middle" class="dg-note" style="font-size:13px">Terminal-Bench 2.0 · same model, same tasks</text>
</svg></div>

<div v-click class="mt-2 text-center text-xl">
  <div class="font-bold">Report the limits</div>
  <div class="mt-2" style="color: var(--dm-muted)">Gaps under <span v-mark.underline.purple="2">3 points</span>: be suspicious</div>
</div>
