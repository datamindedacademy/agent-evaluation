---
layout: default
outline: 51
tag: 'Better or worse?'
practice: true
clicks: 3
---

# Better where you aimed: the hill

<!--
The first of the two questions: better where you aimed? For that you keep a hill: tasks the agent mostly fails today. It starts low, and it tells you whether a change moves the agent where you wanted.

[click] For a fix, the hill holds the failure you fixed. Her question goes on it: compare the methods in our papers from 2023 to 2025. Before the skill it misses the 2023 paper; the hill tells you whether the skill fixed it, counted over several runs.

[click] For a new feature, the hill holds the new tasks. The day the agent learns to share documents, nothing in your set asks it to share: the old tasks only ever asked it to read. So you write the sharing tasks first, before the feature, and they start at zero. That's how you know the feature works, and not just that it worked once in a demo.

[click] And the hill keeps moving. A task that passes every run is done climbing. If the whole hill turns green, it's saturated: it can't tell you anything new, so you write harder tasks. Better where you aimed is half the answer. What about everything that already worked?
-->

<svg class="dg mt-2" viewBox="0 0 880 360">
  <path d="M20 300 C 250 300, 380 60, 560 60 C 700 60, 780 200, 860 300 Z" style="fill:var(--dm-authentic)"/>
  <path d="M20 300 C 250 300, 380 60, 560 60 C 700 60, 780 200, 860 300" style="fill:none;stroke:var(--dm-purple);stroke-width:3"/>
  <path d="M0 300 H880" class="dg-line"/>
  <text x="20" y="330" class="dg-cap" style="font-size:12px;font-weight:700">THE HILL · HARD TASKS, STARTS LOW</text>
  <text x="600" y="330" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">HIGHER = PASSES MORE OFTEN</text>
  <g :style="{ transform: $clicks >= 3 ? 'translate(258px, 207px)' : 'translate(176px, 253px)', transition: 'transform 1s' }"><circle r="9" style="fill:var(--dm-lilac)"/></g>
  <g :style="{ transform: $clicks >= 3 ? 'translate(358px, 135px)' : 'translate(283px, 189px)', transition: 'transform 1s' }"><circle r="9" style="fill:var(--dm-lilac)"/></g>
  <g :style="{ transform: $clicks >= 3 ? 'translate(432px, 89px)' : 'translate(334px, 153px)', transition: 'transform 1s' }"><circle r="9" style="fill:var(--dm-lilac)"/></g>
  <g :style="{ transform: $clicks >= 3 ? 'translate(482px, 66px)' : 'translate(407px, 103px)', transition: 'transform 1s' }"><circle r="9" style="fill:var(--dm-lilac)"/></g>
  <!-- a fix: the failure you fixed goes on the hill -->
  <g v-click="1">
  <g :style="{ transform: $clicks >= 3 ? 'translate(560px, 51px)' : 'translate(215px, 233px)', transition: 'transform 1s' }"><circle r="13" :style="$clicks >= 3 ? 'fill:var(--dm-navy)' : 'fill:var(--dm-purple)'" style="transition: fill 1s"/></g>
    <g :style="$clicks >= 3 ? 'opacity:0' : ''" style="transition: opacity 0.3s">
      <text x="262" y="262" class="dg-cap" style="font-size:12px;font-weight:700">A FIX</text>
      <text x="262" y="288" style="font-size:19px">‘Misses the 2023 paper’</text>
    </g>
  </g>
  <!-- a new feature: its tasks start at zero -->
  <g v-click="2">
  <g :style="{ transform: $clicks >= 3 ? 'translate(204px, 239px)' : 'translate(20px, 291px)', transition: 'transform 1s' }"><circle r="10" style="fill:#fff;stroke:var(--dm-purple);stroke-width:3"/></g>
  <g :style="{ transform: $clicks >= 3 ? 'translate(237px, 220px)' : 'translate(54px, 289px)', transition: 'transform 1s' }"><circle r="10" style="fill:#fff;stroke:var(--dm-purple);stroke-width:3"/></g>
  <g :style="{ transform: $clicks >= 3 ? 'translate(268px, 200px)' : 'translate(86px, 284px)', transition: 'transform 1s' }"><circle r="10" style="fill:#fff;stroke:var(--dm-purple);stroke-width:3"/></g>
    <path d="M40 176 V272" style="stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="20" y="104" class="dg-cap" style="font-size:12px;font-weight:700">A NEW FEATURE · WHAT IF · IT ACTS</text>
    <text x="20" y="130" style="font-size:19px">‘Share this with finance’</text>
    <text x="20" y="156" style="font-size:16px;fill:var(--dm-muted)">its tasks start at zero</text>
  </g>
  <!-- the hill keeps moving -->
  <g v-click="3">
    <text x="560" y="28" text-anchor="middle" style="font-size:16px;fill:var(--dm-navy)">passes every run: done climbing</text>
    <text x="590" y="196" style="font-size:19px;font-weight:700;fill:var(--dm-purple)">All green?</text>
    <text x="590" y="222" style="font-size:19px;font-weight:700;fill:var(--dm-purple)">Saturated:</text>
    <text x="590" y="248" style="font-size:19px;font-weight:700;fill:var(--dm-purple)">write harder tasks</text>
  </g>
</svg>
