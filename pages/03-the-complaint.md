---
layout: default
outline: 3
tag: 'Intro'
practice: true
---

# "Misses the 2023 paper"

<!--
First, one answer it gave, and this really happened. An employee asks the knowledge agent to compare the methods in our papers from 2023 to 2025.

[click] It answers with one method, from a 2024 paper, and says no others exist. It sounds sure of itself.

[click] She co-wrote the 2023 paper, so she knows better. Her verdict: "Misses the 2023 paper".

[click] Nobody on the engineering team could have caught that: we don't know their papers. Only an expert can tell. That's the first of four things that make an agent hard to judge, and I'll tag each one as we meet it. So how did we find out? Hold that question. That's one reason to change an agent: something is wrong. The second reason is us.
-->

<svg class="dg" viewBox="0 0 860 372" style="max-height: 24rem; margin-top: 0.2rem">
  <!-- the employee and her question -->
  <g transform="translate(46 60) scale(2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="46" y="114" text-anchor="middle" class="dg-note" style="font-size:15px">Employee</text>
  <path d="M110 24 h640 a14 14 0 0 1 14 14 v44 a14 14 0 0 1 -14 14 h-640 a14 14 0 0 1 -14 -14 v-20 l-16 -6 l16 -6 v-12 a14 14 0 0 1 14 -14 z" style="fill:var(--dm-purple)"/>
  <text x="120" y="68" style="font-size:21px;fill:#fff">Compare the methods in our papers from 2023 to 2025</text>
  <!-- click 1: the agent's answer, on the right -->
  <g v-click>
    <path d="M234 136 h486 a14 14 0 0 1 14 14 v12 l16 6 l-16 6 v20 a14 14 0 0 1 -14 14 h-486 a14 14 0 0 1 -14 -14 v-44 a14 14 0 0 1 14 -14 z" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2"/>
    <text x="244" y="180" style="font-size:21px">One method, from a 2024 paper. No others exist.</text>
    <foreignObject x="784" y="140" width="56" height="56"><div style="display:flex;align-items:center;justify-content:center;width:56px;height:56px;font-size:44px;color:var(--dm-navy)"><i class="i-ph-robot-bold"/></div></foreignObject>
    <text x="812" y="226" text-anchor="middle" class="dg-note" style="font-size:15px">Knowledge agent</text>
  </g>
  <!-- click 2: her verdict -->
  <g v-click>
    <g transform="translate(46 278) scale(2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="46" y="324" text-anchor="middle" class="dg-note" style="font-size:15px">Employee</text>
    <path d="M110 242 h290 a14 14 0 0 1 14 14 v44 a14 14 0 0 1 -14 14 h-290 a14 14 0 0 1 -14 -14 v-20 l-16 -6 l16 -6 v-12 a14 14 0 0 1 14 -14 z" style="fill:#fff;stroke:var(--dm-coral);stroke-width:3"/>
    <path d="M122 268 L140 286 M140 268 L122 286" style="stroke:var(--dm-coral);stroke-width:4;stroke-linecap:round"/>
    <text x="154" y="286" style="font-size:22px;font-weight:700">Misses the 2023 paper</text>
  </g>
  <!-- click 3: the first of the four tags is born here -->
  <g v-click>
    <foreignObject x="96" y="326" width="320" height="44"><div style="display:flex;align-items:center;height:44px"><DmHard kind="expert" style="font-size:19px" /></div></foreignObject>
  </g>
</svg>
