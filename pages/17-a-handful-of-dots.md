---
layout: default
outline: 17
tag: Designing the test set
clicks: 4
atlas: true
---

# Your test set is a handful of dots

<!--
Let's draw every question Atlas's users could ask on one map. Left to right: how much the answer needs, one lookup or many sources combined. Top to bottom: what it's about, papers, slide decks or people. For your own agent, pick the two things that best tell its questions apart.

[click] Each dot is one question. They aren't spread evenly. There are crowded places, questions people ask all day, like "find a paper", and empty stretches in between. And nobody hands you this map: you draw it from what users actually ask.

[click] You can't test every dot. A test set is a handful of dots you pick, and each dot is a task: a question plus what counts as right.

[click] Your score only tells you about the patches your dots cover. It's an election poll: a thousand people tell you about a whole country, if you asked the right thousand. Ask only your colleagues and you learn about your colleagues.

[click] So the question for this section is: which dots?
-->

<svg class="dg mt-2" viewBox="0 0 860 360" style="max-height: 26rem">
  <g transform="translate(4 30)">
    <TaskMap :dots="$clicks >= 1" :labels="$clicks >= 1" :lit="$clicks >= 2 ? 'test' : []" :halo="$clicks >= 3" />
  </g>
  <g v-if="$clicks >= 2">
    <circle cx="676" cy="96" r="5.5" style="fill:var(--dm-purple)" />
    <text x="690" y="101" class="dg-cap" style="font-size:12px">YOUR TEST SET</text>
    <text x="690" y="124" style="font-size:14px">each dot a task:</text>
    <text x="690" y="143" class="dg-note" style="font-size:13px">a question + what's right</text>
  </g>
  <g v-if="$clicks >= 3">
    <circle cx="676" cy="190" r="10" style="fill:var(--dm-lavender);opacity:0.8" />
    <text x="690" y="186" style="font-size:14px;fill:var(--dm-purple)">what your</text>
    <text x="690" y="205" style="font-size:14px;fill:var(--dm-purple)">score covers</text>
  </g>
  <text v-if="$clicks >= 4" x="670" y="280" style="font-size:26px;font-weight:700;fill:var(--dm-purple)">Which dots?</text>
  <text x="850" y="352" text-anchor="end" class="dg-note" style="font-size:11px">illustrative</text>
</svg>
