---
layout: default
outline: 26
tag: 'Better or worse?'
clicks: 3
---

# Every hole becomes a test

<!--
Where do new tasks come from? From the holes. The three slices of the cheese aren't three separate jobs: they feed each other, from the last slice back to the first.

[click] A hole shows up in a beta session or in production: a wrong answer nobody expected, one that got past the tests.

[click] The beta tester sessions say what right looks like: the reference.

[click] And the hole becomes a task with its reference in the automated tests: on the hill first, and in the gate once it passes every run. Next time a test catches it, not a user. Every hole becomes a test, and the more you do this, the fewer holes are left for users.
-->

<!-- the cheese of slide 8, merged and grey (a callback): same order, geometry, holes and labels; only the named slice's label lights. The feed runs right to left in violet, the reverse of 8's problem -->
<DmCheese uid="26" merged :ring="$clicks >= 1 && $clicks < 3 ? [1] : []" :closed="$clicks >= 3 ? [1] : []" view="0 -10 860 350" style="max-height: 24rem; margin-top: 0.2rem">
  <defs>
    <marker id="arr-26" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <text x="145" y="240" text-anchor="middle" class="dg-cap" :style="$clicks === 3 ? 'font-size:16px;font-weight:700' : 'font-size:16px;fill:var(--dm-muted)'">AUTOMATED TESTS</text>
  <text x="430" y="240" text-anchor="middle" class="dg-cap" :style="$clicks === 1 || $clicks === 2 ? 'font-size:16px;font-weight:700' : 'font-size:16px;fill:var(--dm-muted)'">BETA TESTER SESSIONS</text>
  <text x="715" y="240" text-anchor="middle" class="dg-cap" :style="$clicks === 1 ? 'font-size:16px;font-weight:700' : 'font-size:16px;fill:var(--dm-muted)'">PRODUCTION</text>
  <g v-click="1">
    <rect x="640" y="260" width="150" height="34" rx="17" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2"/>
    <text x="715" y="283" text-anchor="middle" style="font-size:16px;fill:var(--dm-coral)">a wrong answer</text>
    <text x="715" y="316" text-anchor="middle" style="font-size:16px;fill:var(--dm-muted)">in a beta session or in production</text>
  </g>
  <g v-click="2">
    <path d="M634 277 H537" style="stroke:var(--dm-purple);stroke-width:2.4;fill:none" marker-end="url(#arr-26)"/>
    <rect x="335" y="260" width="190" height="34" rx="17" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2"/>
    <text x="430" y="283" text-anchor="middle" style="font-size:16px;font-weight:700;fill:var(--dm-purple)">what right looks like</text>
  </g>
  <g v-click="3">
    <path d="M329 277 H262" style="stroke:var(--dm-purple);stroke-width:2.4;fill:none" marker-end="url(#arr-26)"/>
    <rect x="40" y="260" width="210" height="34" rx="17" style="fill:var(--dm-navy)"/>
    <text x="145" y="283" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">+1 task · its reference</text>
    <text x="145" y="324" text-anchor="middle" style="font-size:16px;fill:var(--dm-muted)">fewer holes left for users</text>
  </g>
</DmCheese>
