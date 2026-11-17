---
layout: default
outline: 26
tag: 'Does it work?'
clicks: 3
practice: true
---

# The agent missed a paper

<!--
Here's that row. In one session, an employee asked the knowledge agent to compare the methods in our papers from 2023 to 2025: the biggest kind of question from the sessions.

[click] It answered with one method, from a 2024 paper, and said no others exist. It sounded sure of itself.

[click] She co-wrote the 2023 paper, so she knows better. Her verdict: "Misses the 2023 paper".

[click] Who else could have caught this? Not us, the engineers: we don't know their papers. Not a model judge: it can't see a paper the agent never found. Not our benchmark: it never had this question. Only her. That's the first reason, only an expert can tell, as it happens. So the first question of the loop: does it really fail, or was she unlucky?
-->

<svg class="dg" viewBox="0 0 860 372" style="max-height: 24rem; margin-top: 0.2rem">
  <!-- the employee and her question -->
  <g transform="translate(46 60) scale(2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="46" y="114" text-anchor="middle" class="dg-note" style="font-size:15px">Employee</text>
  <path d="M110 24 h640 a14 14 0 0 1 14 14 v44 a14 14 0 0 1 -14 14 h-640 a14 14 0 0 1 -14 -14 v-20 l-16 -6 l16 -6 v-12 a14 14 0 0 1 14 -14 z" style="fill:var(--dm-purple)"/>
  <text x="120" y="68" style="font-size:21px;fill:#fff">Compare the methods in our papers from 2023 to 2025</text>
  <!-- click 1: the agent's answer, on the right -->
  <g v-click="1">
    <path d="M234 136 h486 a14 14 0 0 1 14 14 v12 l16 6 l-16 6 v20 a14 14 0 0 1 -14 14 h-486 a14 14 0 0 1 -14 -14 v-44 a14 14 0 0 1 14 -14 z" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2"/>
    <text x="244" y="180" style="font-size:21px">One method, from a 2024 paper. No others exist.</text>
    <foreignObject x="784" y="140" width="56" height="56"><div style="display:flex;align-items:center;justify-content:center;width:56px;height:56px;font-size:44px;color:var(--dm-navy)"><i class="i-ph-books-bold"/></div></foreignObject>
    <text x="812" y="226" text-anchor="middle" class="dg-note" style="font-size:15px">Knowledge agent</text>
  </g>
  <!-- click 2: her verdict -->
  <g v-click="2">
    <g transform="translate(46 258) scale(2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="0" y="302" class="dg-note" style="font-size:15px">she co-wrote</text>
    <text x="0" y="320" class="dg-note" style="font-size:15px">the 2023 paper</text>
    <path d="M110 222 h290 a14 14 0 0 1 14 14 v44 a14 14 0 0 1 -14 14 h-290 a14 14 0 0 1 -14 -14 v-20 l-16 -6 l16 -6 v-12 a14 14 0 0 1 14 -14 z" style="fill:#fff;stroke:var(--dm-coral);stroke-width:3"/>
    <path d="M122 248 L140 266 M140 248 L122 266" style="stroke:var(--dm-coral);stroke-width:4;stroke-linecap:round"/>
    <text x="154" y="266" style="font-size:22px;font-weight:700">Misses the 2023 paper</text>
  </g>
  <!-- click 3: who else could have caught it, and the expert tag (grey: a callback to the five reasons) -->
  <g v-click="3">
    <g v-for="(w, i) in ['Engineers', 'Model judge', 'Benchmark']" :key="w">
      <text x="500" :y="250 + i * 24" style="font-size:17px;fill:var(--dm-muted)">{{ w }}</text>
      <text x="650" :y="250 + i * 24" style="font-size:17px;font-weight:700;fill:var(--dm-muted)">✗</text>
    </g>
    <line x1="500" y1="309" x2="680" y2="309" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
    <text x="500" y="332" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">The employee</text>
    <text x="650" y="332" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">✓</text>
    <foreignObject x="124" y="304" width="320" height="44"><div style="display:flex;align-items:center;height:44px"><DmHard kind="expert" grey /></div></foreignObject>
  </g>
</svg>
