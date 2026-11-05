---
layout: default
outline: 18
tag: Designing the test set
clicks: 3
atlas: true
---

# You don't know where your users are

<!--
Here's the uncomfortable part: you pick the dots, but you don't know where your users are.

[click] The tests you write yourself land on the left: one lookup, a question you can imagine and an answer you already know.

[click] The users ask what they need, and in Atlas a lot of what matters to users sits on the right: compare conditions across papers. The sessions with researchers brought tasks like that, and only they knew what a right answer was. Our researcher's question, the 2023 paper, lives right here, far from the tests you'd have written.

[click] Notice the gap. The tests you'd write sit where you already know the answer, and the users ask somewhere else. That's why the most important thing in this section is also the hardest: what your users want isn't written in any spec. You have to go and find it.
-->

<svg class="dg mt-2" viewBox="0 0 860 360" style="max-height: 26rem">
  <g transform="translate(4 30)">
    <TaskMap labels :lit="$clicks >= 1 ? 'yours' : []" :halo="$clicks >= 1" />
    <g v-if="$clicks >= 2">
      <ellipse cx="500" cy="34" rx="96" ry="28" style="fill:none;stroke:var(--dm-navy);stroke-width:1.8" />
      <circle cx="510" cy="41" r="8" style="fill:none;stroke:var(--dm-coral);stroke-width:2" />
      <text x="510" y="-10" text-anchor="middle" style="font-size:13px;fill:var(--dm-coral)">the 2023-paper question ↓</text>
    </g>
  </g>
  <g v-if="$clicks >= 1">
    <circle cx="676" cy="56" r="5.5" style="fill:var(--dm-purple)" />
    <text x="690" y="61" class="dg-cap" style="font-size:12px;fill:var(--dm-purple)">TESTS YOU'D WRITE</text>
    <text x="690" y="81" class="dg-note" style="font-size:13px">where you know the answer</text>
  </g>
  <g v-if="$clicks >= 2">
    <ellipse cx="676" cy="120" rx="9" ry="6" style="fill:none;stroke:var(--dm-navy);stroke-width:1.6" />
    <text x="690" y="125" class="dg-cap" style="font-size:12px;fill:var(--dm-navy)">WHAT MATTERS TO USERS</text>
    <text x="690" y="145" class="dg-note" style="font-size:13px">compare across papers</text>
  </g>
  <text v-if="$clicks >= 3" x="672" y="215" style="font-size:20px;font-weight:700;fill:var(--dm-purple)"><tspan x="672">Not in any spec.</tspan><tspan x="672" dy="26">Go and find it.</tspan></text>
  <text x="852" y="300" text-anchor="end" class="dg-note" style="font-size:11px">illustrative</text>
</svg>
