---
layout: default
outline: 11
tag: 'Measuring'
clicks: 4
---

# Every hole becomes a test

<!--
Three slices, and they're not three separate jobs: they feed each other, from the last slice back to the first.

[click] Production finds a hole nobody expected: a wrong answer that got past the tests.

[click] The beta tester sessions say what right looks like: what the answer should have been.

[click] And the hole becomes a task in the automated tests, with its expected answer, so next time a test catches it, not a user. Every hole becomes a test. The more you do this, the fewer holes are left for users.

[click] And that's the loop from the start, around the agent in production. "Does it work?" is the automated tests, built from what the other two slices found. "Why?" is an engineer reading the transcript of that run, step by step; that's not a slice, it's how you find the step. "Better or worse?" is the automated tests on every change, in two kinds: the hill, tasks you are climbing, and the gate, tasks that must keep passing. Two of the three stations run on the automated tests, so that's the slice to build first. The rest of this part builds it: a test set, then a grader.
-->

<div class="grid" style="margin-top: 0.5rem">
<!-- the cheese of the Swiss cheese slide, grey (a callback): same order, geometry, holes and labels; only the named slice's label lights. Fades out on click 4 -->
<svg class="dg" viewBox="0 0 860 300" style="grid-area: 1 / 1; max-height: 25rem; transition: opacity 0.4s" :style="{ opacity: $clicks >= 4 ? 0 : 1 }">
  <defs>
    <marker id="arr-11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g transform="translate(40 20) scale(1.15)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M46 44 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4"/>
    <circle cx="154" cy="28" r="9" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <circle cx="134" cy="90" r="13" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <!-- the hole the wrong answer got through: coral on click 1, closed (violet ring) on click 3 -->
    <circle cx="58" cy="44" r="12" :style="$clicks >= 3 ? 'fill:var(--dm-surface);stroke:var(--dm-purple);stroke-width:2.4' : $clicks >= 1 ? 'fill:#fff;stroke:var(--dm-coral);stroke-width:2.4' : 'fill:none;stroke:none'"/>
  </g>
  <g transform="translate(320 20) scale(1.15)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M142 44 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4"/>
    <circle cx="30" cy="92" r="10" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
  </g>
  <g transform="translate(600 20) scale(1.15)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M20 84 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4"/>
    <circle cx="162" cy="28" r="11" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
  </g>
  <text x="150" y="200" text-anchor="middle" class="dg-cap" :style="$clicks === 3 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">AUTOMATED TESTS</text>
  <text x="430" y="200" text-anchor="middle" class="dg-cap" :style="$clicks === 2 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">BETA TESTER SESSIONS</text>
  <text x="710" y="200" text-anchor="middle" class="dg-cap" :style="$clicks === 1 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">PRODUCTION</text>
  <!-- the feed runs right to left: production, then beta tester sessions, then the tests -->
  <g v-click="1">
    <rect x="635" y="222" width="150" height="34" rx="17" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2"/>
    <text x="710" y="245" text-anchor="middle" style="font-size:16px;fill:var(--dm-coral)">a wrong answer</text>
  </g>
  <g v-click="2">
    <path d="M629 239 H537" style="stroke:var(--dm-purple);stroke-width:2.4;fill:none" marker-end="url(#arr-11)"/>
    <rect x="335" y="222" width="190" height="34" rx="17" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2"/>
    <text x="430" y="245" text-anchor="middle" style="font-size:16px;font-weight:700;fill:var(--dm-purple)">what right looks like</text>
  </g>
  <g v-click="3">
    <path d="M329 239 H222" style="stroke:var(--dm-purple);stroke-width:2.4;fill:none" marker-end="url(#arr-11)"/>
    <rect x="90" y="222" width="120" height="34" rx="17" style="fill:var(--dm-navy)"/>
    <text x="150" y="245" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">+1 task ✓</text>
    <text x="150" y="288" text-anchor="middle" style="font-size:16px;fill:var(--dm-muted)">fewer holes left for users</text>
  </g>
</svg>
<!-- click 4: the loop from the start, grey, with what each station runs on -->
<div v-click="4" class="flex items-center gap-10" style="grid-area: 1 / 1">
  <EvalLoop uid="11" compact grey style="width: 24rem; flex: none" />
  <div>
    <div v-for="t in [['i-ph-list-checks-bold', 'Does it work?', 'build the tests'], ['i-ph-tree-structure-bold', 'Why?', 'read the transcript'], ['i-ph-scales-bold', 'Better or worse?', 'tests as the gate']]" :key="t[1]" class="flex items-center gap-2 mt-3" style="font-size: 1.1rem; color: var(--dm-navy)">
      <div :class="t[0]" style="font-size: 1.3rem; color: var(--dm-purple)" />
      <span>{{ t[1] }} → {{ t[2] }}</span>
    </div>
  </div>
</div>
</div>
