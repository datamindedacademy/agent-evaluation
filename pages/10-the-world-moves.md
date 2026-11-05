---
layout: default
outline: 10
tag: Why agents are hard to evaluate
atlas: true
clicks: 2
---

# Even the world moves

<!--
The second box that moves is the environment.

[click] In one week of Atlas in production: new documents on Monday, an API v2 on Wednesday, a tool renamed on Friday. We changed nothing in the agent, and the results moved. So whatever you measure today is a photo of a moving target.

[click] And the third box that moves is the input. Nobody hands you the list of questions users will ask, and the people asking change too. Hold that thought: we come back to it with a map, when we pick what to test.
-->

<svg class="dg mt-2" viewBox="0 0 860 320" style="max-height: 24rem">
  <g transform="translate(40 6) scale(0.5)">
    <SystemPicture grey :sub="false" :hi="$clicks >= 2 ? ['environment', 'input'] : ['environment']" />
  </g>
  <text v-if="$clicks >= 2" x="470" y="52" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">And the questions change</text>
  <text v-if="$clicks >= 2" x="470" y="78" class="dg-note" style="font-size:14px">we come back to it with a map</text>
  <g v-if="$clicks >= 1" :class="$clicks > 1 ? 'dg-dim' : ''">
    <text x="60" y="176" class="dg-note" style="font-size:13px">One week of Atlas in production</text>
    <path d="M80 240 H800" class="dg-line"/>
    <g style="fill:var(--dm-purple)"><circle cx="140" cy="240" r="7"/><circle cx="440" cy="240" r="7"/><circle cx="740" cy="240" r="7"/></g>
    <text x="140" y="218" text-anchor="middle" style="font-size:16px">new docs</text>
    <text x="440" y="218" text-anchor="middle" style="font-size:16px">API v2</text>
    <text x="740" y="218" text-anchor="middle" style="font-size:16px">tool renamed</text>
    <text x="140" y="268" text-anchor="middle" class="dg-note" style="font-size:13px">Mon</text>
    <text x="440" y="268" text-anchor="middle" class="dg-note" style="font-size:13px">Wed</text>
    <text x="740" y="268" text-anchor="middle" class="dg-note" style="font-size:13px">Fri</text>
    <text x="60" y="308" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">Results drift without a code change</text>
  </g>
</svg>
