---
layout: default
tag: 'The grader'
outline: 17
clicks: 3
---

# Check the answer, then the key steps

<!--
Start on the bottom step, code, with the task from the test set: who works on topic X? What should code check?

[click] Picture one run as a route: from the question at START, through the steps the agent takes, to the answer at the flag. First, check the answer. That's the answer-key check you just saw: does it name everyone in the key? When you can check the answer, that is the main grade.

[click] But often code can't judge the whole answer. It names everyone in the key, fine, but does it say right what each of them works on? That takes an expert. So also check the key steps, the ones the task can't skip. To know who works on a topic, the agent has to look people up, so `search_people`, the people-directory lookup, must be called. A run that never looked anyone up was guessing, so a missing `search_people` is a fail even when the answer looks right. You write these key steps into the task, next to the answer key.

[click] Only those, not the whole route: same input, different output, so two good runs can take different routes and both be right. Same as a data test: two different queries that return the same rows both pass. Count the calls, the seconds and the tokens too, next to the verdict: two right answers can differ a lot in cost. And when a run fails, the whole route is where you look for why; you'll see that in the second part. But what about the things code can't check at all?
-->

<svg class="dg" viewBox="0 0 860 250" style="margin-top: 1rem">
  <g v-click="1">
    <circle cx="90" cy="110" r="6" fill="#080635"/>
    <text x="74" y="115" text-anchor="end" class="dg-cap" style="font-size:13px">START</text>
    <path d="M98 110 C 151 60, 203 60, 256 100 S 343 160, 414 110 S 519 60, 571 100 S 640 128, 660 112" class="dg-line" style="stroke-width:2"/>
    <circle cx="256" cy="100" r="5" style="fill:var(--dm-muted)"/>
    <circle cx="571" cy="100" r="5" style="fill:var(--dm-muted)"/>
    <path d="M660 64 V112" class="dg-line" style="stroke-width:2"/>
    <path d="M660 64 L686 74 L660 84 z" fill="#080635"/>
    <text x="704" y="84" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">Right answer?</text>
    <text x="704" y="108" class="dg-cap" style="font-size:13px">ANSWER</text>
  </g>
  <g v-click="3">
    <path d="M98 112 C 140 200, 260 220, 330 180 S 400 130, 414 110 C 430 150, 480 214, 550 206 S 644 150, 660 113" style="fill:none;stroke:var(--dm-muted);stroke-width:2;stroke-dasharray:6 5"/>
    <circle cx="296" cy="194" r="5" style="fill:var(--dm-muted)"/>
    <circle cx="493" cy="196" r="5" style="fill:var(--dm-muted)"/>
  </g>
  <g v-click="2">
    <circle cx="414" cy="110" r="10" style="fill:var(--dm-purple)"/>
    <text x="414" y="22" text-anchor="middle" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 2 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">Key step done?</text>
    <text x="414" y="48" text-anchor="middle" :style="'font-size:15px;font-family:ui-monospace,Menlo,monospace;fill:' + ($clicks === 2 ? 'var(--dm-purple)' : 'var(--dm-navy)')">search_people</text>
  </g>
</svg>

<div v-click="3" class="flex justify-center" style="margin-top: 0.4rem"><DmHard kind="answers" grey /></div>
