---
layout: default
outline: 13
tag: Why agents are hard to evaluate
clicks: 5
---

# Hold still what you can, repeat what you can't

<!--
So we measure. But how do you measure something that keeps moving? Say you change the prompt on Monday, and on Tuesday the score is up. Was it your change, the new documents, or luck? Every experiment has this problem, and the answer is old: change one thing, keep the rest still, repeat, and write it down. So go box by box and ask: can I hold this still?

[click] The agent, yes. It's code: pin it to a commit and an exact model version.

[click] The environment depends on your use case. Atlas can freeze a copy of its documents. An agent that pays refunds shouldn't pay real ones in a test, so it gets a clean copy of the payments system. And real users you can't freeze at all, but you can simulate one: another model playing the customer.

[click] What you can't hold still, like the model's randomness or a live API you don't own, you repeat and count. The more it moves, the more runs.

[click] And record everything: the transcript of every run, and what it ran on, so afterwards you can tell what changed.

[click] Skip any of these and a number means nothing: you can't tell a fix from luck, or from a change in the world. This is a preview: repeating gets done properly in Judging, holding still and recording in the section after.
-->

<svg class="dg mt-2" viewBox="0 0 860 400" style="max-height: 26rem">
  <g transform="translate(45 30)">
    <text x="0" y="18" style="font-size:17px;font-weight:700">Can I hold it still?</text>
    <SystemPicture grey />
    <g v-if="$clicks >= 1">
      <text x="260" y="134" class="dg-cap" style="font-size:12px;fill:var(--dm-navy)">PIN</text>
      <text x="260" y="154" style="font-size:13px">commit + model version</text>
    </g>
    <g v-if="$clicks >= 2">
      <text x="500" y="200" class="dg-cap" style="font-size:12px;fill:var(--dm-navy)">SNAPSHOT</text>
      <text x="615" y="200" class="dg-note" style="font-size:13px">the documents</text>
      <text x="500" y="224" class="dg-cap" style="font-size:12px;fill:var(--dm-navy)">CLEAN COPY</text>
      <text x="615" y="224" class="dg-note" style="font-size:13px">the payments</text>
      <text x="500" y="248" class="dg-cap" style="font-size:12px;fill:var(--dm-navy)">SIMULATED</text>
      <text x="615" y="248" class="dg-note" style="font-size:13px">the customer</text>
    </g>
    <g v-if="$clicks >= 3">
      <text x="432" y="12" class="dg-cap" style="font-size:12px;fill:var(--dm-purple)">REPEAT</text>
      <text x="432" y="30" style="font-size:13px;fill:var(--dm-purple)">what you can't hold: run it, count</text>
    </g>
    <g v-if="$clicks >= 4">
      <text x="0" y="296" class="dg-cap" style="font-size:12px;fill:var(--dm-navy)">RECORD</text>
      <text x="80" y="296" style="font-size:13px">the transcript of every run + what it ran on</text>
    </g>
    <text v-if="$clicks >= 5" x="0" y="346" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">Otherwise you can't tell a fix from luck</text>
  </g>
</svg>
