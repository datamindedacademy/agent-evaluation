---
layout: default
outline: 10
tag: 'Can we measure it?'
clicks: 4
---

# Every box moves

<!--
Now the problem, and it lives in the boxes: every one of them moves.

[click] First the agent. We ran the same task three times, three trials: answers A, A, B. [speaker: the real question and the three answers, or say it's illustrative] Same input, a different route, sometimes a different answer. Like a flaky test, except you can't fix it: the randomness is part of the product. Can't you switch it off by setting temperature, the model's randomness dial, to zero?

[click] Not even that. Thinking Machines Lab sampled 1,000 completions at temperature zero from Qwen3-235B, same prompt, and got 80 different outputs; the most common one came up only 78 times. Their explanation: the server adds up numbers in a different order depending on how busy it is, and with decimals the order changes the result, like a float sum in Spark that changes with the number of partitions. That's the main reason nearly all hosted endpoints vary, and on a hosted API you don't control the server. So one run is one sample, never the answer.

[click] Second, the environment. One week of the knowledge agent in production: new documents on Monday, an API v2 on Wednesday, a tool renamed on Friday. [speaker: was this a real week, or illustrative?] Nobody touched the agent, and the results moved. You know this one: the dashboard number that moved overnight, not because anyone changed the transformation, but because late data landed.

[click] And third, the input. Nobody hands you the list of questions users will ask, and the people asking change too. We come back to that when we pick what to test. That's the fourth tag: everything moves. So how do you measure anything?
-->

<div style="position: absolute; top: 0.1rem; right: 24rem"><DmHard kind="moves" style="font-size: 1.1rem" /></div>

<DmSystem uid="11" grey view="-24 -58 908 492" :hi="[[], ['agent'], ['agent'], ['environment'], ['input']][$clicks]" style="max-height: 22rem">
  <defs>
    <marker id="arr-11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- the agent: same prompt, three answers, under OUTCOME -->
  <g :class="{ 'dg-dim': $clicks >= 3 }">
    <g v-click="1">
      <g transform="translate(0 32)">
        <rect x="590" y="182" width="96" height="40" rx="4" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/>
        <text x="638" y="208" text-anchor="middle" style="font-size:17px">Prompt</text>
        <path d="M686 202 L774 162 M686 202 H774 M686 202 L774 242" style="stroke:var(--dm-navy);stroke-width:1.6;fill:none" marker-end="url(#arr-11)"/>
        <circle cx="800" cy="160" r="20" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/><text x="800" y="167" text-anchor="middle" style="font-size:19px;font-weight:700">A</text>
        <circle cx="800" cy="202" r="20" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/><text x="800" y="209" text-anchor="middle" style="font-size:19px;font-weight:700">A</text>
        <circle cx="800" cy="244" r="20" style="fill:var(--dm-purple)"/><text x="800" y="251" text-anchor="middle" style="font-size:19px;font-weight:700;fill:#fff">B</text>
      </g>
      <text x="590" y="314" style="font-size:16px;fill:var(--dm-muted)">her question, 3 runs</text>
    </g>
    <g v-click="2">
      <path d="M590 332 H860" style="stroke:var(--dm-lilac);stroke-width:1.5"/>
      <text x="590" y="358" style="font-size:16px;fill:var(--dm-muted)">temperature 0 · Qwen3-235B · 1,000 runs</text>
      <text x="590" y="392" style="font-size:26px;font-weight:700;fill:var(--dm-purple)">80 different outputs</text>
    </g>
  </g>
  <!-- the environment: one week, under ENVIRONMENT, its caption beside it -->
  <g v-click="3">
    <g :class="{ 'dg-dim': $clicks >= 4 }">
      <path d="M130 352 H520" style="stroke:var(--dm-lilac);stroke-width:3"/>
      <g v-for="(d, i) in ['MON', 'TUE', 'WED', 'THU', 'FRI']" :key="d">
        <circle :cx="150 + i * 88" cy="352" :r="i % 2 === 0 ? 8 : 5" :style="i % 2 === 0 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-lilac)'"/>
        <text :x="150 + i * 88" y="336" text-anchor="middle" class="dsy-cap" style="font-size:13px;fill:var(--dm-muted)">{{ d }}</text>
      </g>
      <text x="150" y="380" text-anchor="middle" style="font-size:16px">new documents</text>
      <text x="326" y="380" text-anchor="middle" style="font-size:16px">API v2</text>
      <text x="502" y="380" text-anchor="middle" style="font-size:16px">tool renamed</text>
      <text x="326" y="420" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">Results drift without a code change</text>
    </g>
  </g>
  <!-- the input -->
  <g v-click="4">
    <text x="0" y="172" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">And the questions</text>
    <text x="0" y="198" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">change</text>
  </g>
</DmSystem>
