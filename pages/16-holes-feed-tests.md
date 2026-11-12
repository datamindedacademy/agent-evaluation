---
layout: default
outline: 16
tag: 'Can we measure it?'
clicks: 4
---

# The holes feed the tests

<!--
Three slices, and they're not three separate jobs: they feed each other.

[click] Production finds a hole nobody expected.

[click] Beta testers say what's right: what the answer should have been.

[click] And the hole becomes a task in the automated tests, with its answer key, so next time a test catches it, not a colleague. Every hole becomes a test. The more you do this, the fewer holes are left for users. Her case went the short way: one session found the hole and an expert said what's right in one go.

[click] And that's the loop of this module, around the agent in production. "Does it work?" builds the first slice from what the other two found: her complaint becomes tasks and a grader. "Why?" is an engineer reading the trace of that run, after the break; that's not a slice, it's how you find the step. "Better or worse?" is the automated tests as a gate on every change. This module builds the first slice, and uses the other two to feed it.
-->

<div class="flex items-start gap-6 mt-4">
<svg class="dg" viewBox="0 0 590 370" style="width: 60%; flex: none" :class="{ 'dg-dim': $clicks >= 4 }">
  <defs>
    <marker id="arr-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arr-16v" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the three slices, grey from the start (a callback); each turns violet on its click -->
  <g transform="translate(10 40) scale(0.72)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M78 74 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 z" fill-rule="evenodd" :style="$clicks === 1 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:3' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:2'"/>
    <circle cx="162" cy="28" r="11" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2"/>
  </g>
  <g transform="translate(215 40) scale(0.72)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M142 42 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" :style="$clicks === 2 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:3' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:2'"/>
    <circle cx="30" cy="92" r="10" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2"/>
  </g>
  <g transform="translate(420 40) scale(0.72)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M46 44 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" :style="$clicks >= 3 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:3' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:2'"/>
    <circle cx="154" cy="28" r="9" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2"/>
    <circle cx="134" cy="90" r="13" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2"/>
  </g>
  <!-- production: the third slice of the stack -->
  <g v-click="1">
    <text x="79" y="160" text-anchor="middle" class="dg-cap" :style="$clicks === 1 ? 'font-size:15px;font-weight:700' : 'font-size:15px;font-weight:700;fill:var(--dm-muted)'">PRODUCTION</text>
    <text x="79" y="186" text-anchor="middle" style="font-size:18px">finds a hole</text>
    <rect x="-8" y="202" width="174" height="30" rx="15" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2"/>
    <text x="79" y="222" text-anchor="middle" style="font-size:14px;fill:var(--dm-coral)">“Misses the 2023 paper”</text>
  </g>
  <!-- beta testers: the second slice -->
  <g v-click="2">
    <path d="M154 83 H209" class="dg-line" style="stroke-width:2" marker-end="url(#arr-16)"/>
    <text x="284" y="160" text-anchor="middle" class="dg-cap" :style="$clicks === 2 ? 'font-size:15px;font-weight:700' : 'font-size:15px;font-weight:700;fill:var(--dm-muted)'">BETA TESTERS</text>
    <text x="284" y="186" text-anchor="middle" style="font-size:18px">say what's right</text>
    <rect x="207" y="202" width="154" height="30" rx="15" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2"/>
    <text x="284" y="222" text-anchor="middle" style="font-size:14px;font-weight:700;fill:var(--dm-purple)">right: both papers</text>
    <path d="M168 217 H201" class="dg-line" style="stroke-width:1.5;stroke-dasharray:3 3" marker-end="url(#arr-16)"/>
  </g>
  <!-- automated tests: the first slice, and the arrow back -->
  <g v-click="3">
    <path d="M359 83 H414" class="dg-line" style="stroke-width:2" marker-end="url(#arr-16)"/>
    <text x="489" y="160" text-anchor="middle" class="dg-cap" style="font-size:15px;font-weight:700">AUTOMATED TESTS</text>
    <text x="489" y="186" text-anchor="middle" style="font-size:18px">catch it next time</text>
    <rect x="414" y="202" width="150" height="30" rx="15" style="fill:var(--dm-navy)"/>
    <text x="489" y="222" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fff">+1 task in the suite ✓</text>
    <path d="M363 217 H408" class="dg-line" style="stroke-width:1.5;stroke-dasharray:3 3" marker-end="url(#arr-16)"/>
    <path d="M489 248 C 489 302, 79 302, 79 250" style="stroke:var(--dm-purple);stroke-width:4;fill:none" marker-end="url(#arr-16v)"/>
    <text x="284" y="318" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">fewer holes left for users</text>
    <text x="284" y="354" text-anchor="middle" style="font-size:21px;font-weight:700;fill:var(--dm-purple)">Every hole becomes a test</text>
  </g>
</svg>
<div v-click="4" class="flex-1">
  <EvalLoop uid="16" compact grey />
  <div>
    <div v-for="t in [['i-ph-list-checks-bold', 'Does it work?', 'build the tests'], ['i-ph-tree-structure-bold', 'Why?', 'read the trace'], ['i-ph-scales-bold', 'Better or worse?', 'tests as the gate']]" :key="t[1]" class="flex items-center gap-2 mt-2" style="font-size: 1rem; color: var(--dm-navy)">
      <div :class="t[0]" style="font-size: 1.2rem; color: var(--dm-purple)" />
      <span>{{ t[1] }} → {{ t[2] }}</span>
    </div>
  </div>
</div>
</div>
