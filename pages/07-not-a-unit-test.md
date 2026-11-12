---
layout: default
outline: 7
tag: 'Can we measure it?'
---

# A taxi, not a vending machine

<!--
You test pipelines every week. Surely an agent is the same? Not quite.

[click] A unit test is a vending machine: press B4, chips come out, every time. You check one expected value.

[click] An agent is a taxi ride. Ask it twice and it may take a different route, and both can be fine. So the main grade is where you got dropped off; a few stops the trip can't skip count too, as a diagnostic, not as the pass mark. Your data tests already point this way: a rule on the table, not on the SQL that built it. And it's why each stage had its own place to look at the end: that's the drop-off.

[click] Anthropic writes that agents regularly find valid approaches the people writing the tests didn't anticipate. That's the second tag: many right answers. Many right routes, and often many right drop-offs too: two good summaries of the same methods use different words and are both right. So you can't grade against one expected string; you check the answer against what a right one must contain. So what is the thing taking the ride?
-->

<svg class="dg" viewBox="0 0 860 370" style="max-height: 24rem; margin-top: 1rem">
  <!-- click 1: the vending machine, one input, one output -->
  <g v-click><g :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s">
    <g transform="translate(96 30) scale(2.6)" style="fill:none;stroke:var(--dm-navy);stroke-width:2.4;stroke-linejoin:round"><rect x="2" y="2" width="36" height="48" rx="3"/><rect x="7" y="8" width="8" height="7"/><rect x="18" y="8" width="8" height="7"/><rect x="7" y="19" width="8" height="7"/><rect x="18" y="19" width="8" height="7"/><rect x="7" y="30" width="8" height="7"/><rect x="18" y="30" width="8" height="7"/><path d="M32 10 V20"/><rect x="7" y="41" width="26" height="5"/></g>
    <text x="148" y="200" text-anchor="middle" style="font-size:24px;font-weight:700;fill:var(--dm-navy)">B4 → chips</text>
    <text x="148" y="270" text-anchor="middle" style="font-size:18px">Same input, same output</text>
    <text x="148" y="298" text-anchor="middle" style="font-size:18px;font-weight:700">Check one value</text>
  </g></g>
  <!-- click 2: the taxi, three routes to one drop-off -->
  <g v-click>
    <g style="fill:none;stroke:var(--dm-purple);stroke-width:3;stroke-dasharray:8 6;stroke-linecap:round">
      <path d="M420 120 C500 30 640 30 760 112"/>
      <path d="M420 120 H760"/>
      <path d="M420 120 C470 180 560 130 620 166 C670 196 720 160 760 128"/>
    </g>
    <circle cx="420" cy="120" r="9" style="fill:var(--dm-navy)"/>
    <text x="420" y="160" text-anchor="middle" class="dg-cap" style="font-size:14px">START</text>
    <foreignObject x="388" y="52" width="64" height="56"><div style="display:flex;align-items:center;justify-content:center;width:64px;height:56px;font-size:48px;color:var(--dm-navy)"><i class="i-ph-taxi-bold"/></div></foreignObject>
    <path d="M766 120 V54" style="stroke:var(--dm-navy);stroke-width:3"/>
    <path d="M766 54 L806 66 L766 78 Z" style="fill:var(--dm-purple)"/>
    <circle cx="766" cy="120" r="9" style="fill:var(--dm-purple)"/>
    <text x="786" y="40" text-anchor="middle" class="dg-cap" style="font-size:14px;fill:var(--dm-purple)">DROP-OFF</text>
    <text x="590" y="270" text-anchor="middle" style="font-size:18px">Different route, same drop-off</text>
    <text x="590" y="298" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">Grade where it ended up</text>
  </g>
  <!-- click 3: the second tag, under the caption, clear of the routes -->
  <g v-click>
    <foreignObject x="440" y="322" width="300" height="44"><div style="display:flex;justify-content:center;align-items:center;height:44px"><DmHard kind="answers" style="font-size:18px" /></div></foreignObject>
  </g>
</svg>
