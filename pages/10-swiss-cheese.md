---
layout: default
outline: 10
tag: 'Measuring'
clicks: 5
---

# Stack checks like slices of Swiss cheese

<!--
Five reasons, and no single check handles all five. So we do what safety engineers do: Swiss cheese. Each check is a slice, and every slice has holes. You already do this with data: dbt tests in CI, the finance team checking a new dashboard before go-live, and the finance user who emails that a number looks off.

[click] The first slice: automated tests, a program that checks every task on every change. Fast and repeatable, and it covers the three reasons under it, but it only checks what someone thought to ask.

[click] The second: beta tester sessions, where a few people who know the field use the new version on their own questions and judge every answer. They bring the real tasks and the expert eye, but they're few, slow, and don't always agree.

[click] The third: production: monitoring, feedback buttons, A/B tests on real users. It sees real use at real scale, but it's late: when it fires, someone already got a wrong answer, as when a support bot invented a login policy and users found it on Reddit before the company did.

[click] Stack them, and a problem only reaches a user if it slips through a hole in every slice at once. Here it slipped past the tests and the beta testers, and production caught it.

[click] Between them, every one of the five reasons is covered by at least one slice, and none by all three. That's the trade-off from the start of this part: the cheap slice sees only what you asked, the expert slice costs time, and the free slice is late. So you keep all three. And when one of them finds a hole, what do you do with it?
-->

<svg class="dg" viewBox="0 0 860 384" style="max-height: 25rem; margin-top: 0.5rem">
  <defs>
    <marker id="arr-10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <!-- click 4: a problem, drawn behind the slices so it shows solid only in the gaps -->
  <g v-click="4">
    <path d="M0 70.6 H594" style="stroke:var(--dm-coral);stroke-width:5;fill:none" marker-end="url(#arr-10)"/>
  </g>
  <!-- three slices in a row, grey from state 01; each violet on its own click. Same slice shapes as 12 -->
  <g transform="translate(40 20) scale(1.15)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M46 44 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" :style="$clicks === 1 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:1.8' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4'"/>
    <circle cx="154" cy="28" r="9" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <circle cx="134" cy="90" r="13" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <circle v-click="4" cx="58" cy="44" r="12" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2.4"/>
  </g>
  <g transform="translate(320 20) scale(1.15)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M142 44 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" :style="$clicks === 2 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:1.8' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4'"/>
    <circle cx="30" cy="92" r="10" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <circle v-click="4" cx="155" cy="44" r="13" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2.4"/>
  </g>
  <g transform="translate(600 20) scale(1.15)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M20 84 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 z" fill-rule="evenodd" :style="$clicks === 3 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:1.8' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4'"/>
    <circle cx="162" cy="28" r="11" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
  </g>
 <!-- click 4: the problem's path across the faces, dashed (it runs behind them, through the holes) -->
  <path v-click="4" d="M40 70.6 H92 M121 70.6 H261 M320 70.6 H483 M514 70.6 H541" style="stroke:var(--dm-coral);stroke-width:2;stroke-dasharray:6 6;fill:none"/>
  <text v-click="4" x="618" y="82" style="font-size:30px;font-weight:700;fill:var(--dm-coral)">✗</text>
  <!-- the labels, one per click, each with the grey tags of the reasons its slice covers -->
  <g v-click="1">
    <text x="150" y="200" text-anchor="middle" class="dg-cap" :style="$clicks === 1 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">AUTOMATED TESTS</text>
    <text x="150" y="228" text-anchor="middle" style="font-size:18px;fill:var(--dm-muted)">fast · only what you asked</text>
    <foreignObject x="20" y="242" width="260" height="100"><div style="display:flex;flex-direction:column;align-items:center;gap:5px"><DmHard kind="answers" grey style="font-size:14px" /><DmHard kind="moves" grey style="font-size:14px" /><DmHard kind="steps" grey style="font-size:14px" /></div></foreignObject>
  </g>
  <g v-click="2">
    <text x="430" y="200" text-anchor="middle" class="dg-cap" :style="$clicks === 2 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">BETA TESTER SESSIONS</text>
    <text x="430" y="228" text-anchor="middle" style="font-size:18px;fill:var(--dm-muted)">real tasks · few, slow</text>
    <foreignObject x="300" y="242" width="260" height="100"><div style="display:flex;flex-direction:column;align-items:center;gap:5px"><DmHard kind="expert" grey style="font-size:14px" /><DmHard kind="tasks" grey style="font-size:14px" /></div></foreignObject>
  </g>
  <g v-click="3">
    <text x="710" y="200" text-anchor="middle" class="dg-cap" :style="$clicks === 3 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">PRODUCTION</text>
    <text x="710" y="228" text-anchor="middle" style="font-size:18px;fill:var(--dm-muted)">real use · late</text>
    <foreignObject x="580" y="242" width="260" height="100"><div style="display:flex;flex-direction:column;align-items:center;gap:5px"><DmHard kind="tasks" grey style="font-size:14px" /><DmHard kind="moves" grey style="font-size:14px" /></div></foreignObject>
  </g>
  <text v-click="5" x="430" y="374" text-anchor="middle" style="font-size:24px;font-weight:700;fill:var(--dm-purple)">Every reason, at least one slice</text>
</svg>
