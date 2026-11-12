---
layout: default
outline: 11
tag: 'Can we measure it?'
clicks: 4
---

# Freeze what you can, repeat the rest

<!--
So how do you measure something that keeps moving? Say you change the prompt on Monday, and on Tuesday the score is up. Your change, the new documents, or luck? The answer is old: change one thing, keep the rest still, repeat, and write it down. So go box by box and ask: can I hold this still?

[click] The agent, yes. It's code: pin it to a commit and an exact model version, the way you pin a package version.

[click] The environment depends on the stage. Reading: a snapshot of the documents, like a table you query as of a date. Acting: a test copy of the document system, so a test never shares a real document. Running code: a fresh room for its code on every run.

[click] What you can't hold still, like the model's randomness or an API you don't own, you repeat and count. The more it moves, the more runs. And the input? You choose it: that's the test set, the next part.

[click] And record everything: the transcript of every run and what it ran on, so afterwards you can tell what changed. Skip any of these and a number means nothing: you can't tell a fix from luck. That makes a test number trustworthy, but only about the tasks we wrote, graded against answers we knew. Freeze harder and you drift further from real use: the trade-off from the start of this part. Nobody on the team would have written her question.
-->

<DmSystem uid="12" grey :hi="$clicks === 3 ? ['loop'] : []" style="max-height: 22rem">
  <text x="-24" y="-28" style="font-size:24px;font-weight:700">Can I hold it still?</text>
  <g v-click="1">
    <text x="280" y="164" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 1 ? 'purple' : 'navy'});font-weight:700`">PIN</text>
    <text x="280" y="188" style="font-size:17px">commit + model version</text>
  </g>
  <g v-click="2">
    <text x="564" y="200" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 2 ? 'purple' : 'navy'});font-weight:700`">FREEZE</text>
    <g v-for="(l, i) in [['i-ph-magnifying-glass-bold', 'a snapshot of the documents'], ['i-ph-share-network-bold', 'a test copy of the document system'], ['i-ph-terminal-window-bold', 'a fresh room for its code']]" :key="l[0]">
      <foreignObject x="562" :y="214 + i * 34" width="26" height="26"><div style="display:flex;align-items:center;justify-content:center;width:26px;height:26px;font-size:22px;color:var(--dm-navy)"><i :class="l[0]"/></div></foreignObject>
      <text x="596" :y="233 + i * 34" style="font-size:17px">{{ l[1] }}</text>
    </g>
  </g>
  <g v-click="3">
    <text x="486" y="18" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 3 ? 'purple' : 'navy'});font-weight:700`">REPEAT</text>
    <text x="486" y="42" style="font-size:17px">and count</text>
    <text x="0" y="164" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 3 ? 'purple' : 'navy'});font-weight:700`">CHOOSE</text>
    <text x="0" y="188" style="font-size:17px">the test set</text>
  </g>
  <g v-click="4">
    <rect x="0" y="334" width="860" height="40" rx="8" :style="`fill:none;stroke:var(--dm-${$clicks === 4 ? 'purple' : 'lilac'});stroke-width:1.6`"/>
    <text x="18" y="360" class="dsy-cap" :style="`fill:var(--dm-${$clicks === 4 ? 'purple' : 'navy'});font-weight:700`">RECORD</text>
    <text x="118" y="360" style="font-size:17px">every run: the transcript + what it ran on</text>
  </g>
</DmSystem>
