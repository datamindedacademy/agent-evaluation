---
layout: default
outline: 43
tag: 'Zoom-out'
clicks: 5
---

# Your turn

<div class="font-bold" style="font-size: 1.5rem; color: var(--dm-purple); margin-top: -0.6rem">You changed your agent. Did it work?</div>

<!--
In the lab you go round this loop once yourself. This is where we started: you changed your agent, did it work? By the end of the lab you can answer that for your own agent.

[click] You read traces.

[click] You judge runs by hand, and feel how slow that is.

[click] You build a small benchmark.

[click] You improve the agent.

[click] And you measure again.
-->

<!-- state 01: the empty track, one round; a step lands on it per click, the newest violet, the earlier ones navy -->
<svg class="dg" viewBox="0 0 860 330" style="max-height: 23rem; margin: 1rem auto 0; display: block">
  <defs>
    <marker id="arr-43" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#cacdf9"/></marker>
  </defs>
  <path d="M90 160 H770 C850 160 850 280 770 280 H90 C10 280 10 160 82 160" style="fill:none;stroke:var(--dm-lilac);stroke-width:6;stroke-linecap:round" marker-end="url(#arr-43)"/>
  <g v-for="(s, i) in [
      { icon: 'i-ph-tree-structure-bold', l: ['Read', 'traces'] },
      { icon: 'i-ph-hand-bold', l: ['Judge runs', 'by hand'] },
      { icon: 'i-ph-list-checks-bold', l: ['Build a small', 'benchmark'] },
      { icon: 'i-ph-wrench-bold', l: ['Improve', 'the agent'] },
      { icon: 'i-ph-scales-bold', l: ['Measure', 'again'] },
    ]" :key="i" :transform="`translate(${110 + i * 160} 160)`" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.3s' }">
    <circle r="36" :style="{ fill: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)', transition: 'fill 0.3s' }"/>
    <foreignObject x="-18" y="-18" width="36" height="36"><div :class="s.icon" style="font-size:36px;color:#fff" /></foreignObject>
    <text v-for="(t, j) in s.l" :key="j" :y="-82 + j * 26" text-anchor="middle" :style="{ fontSize: '21px', fontWeight: 700, fill: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">{{ t }}</text>
  </g>
</svg>
