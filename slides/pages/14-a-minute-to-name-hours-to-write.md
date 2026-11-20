---
layout: default
outline: 14
tag: 'One run'
loop: broken
clicks: 2
---

# A minute to name, hours to write

<!--
One warning before we go on. An expert names a task in a minute: "the dashboard was empty, it was the load". Look at the sliver on the time axis; that's the minute.

[click] Writing its reference so that two experts agree takes hours [speaker: how long writing a reference really took]. On the same axis, the bar runs off the end.

[click] So references are the scarce part of evaluation. Keep that in mind: the next ideas keep asking where you can get away with fewer of them.

TODO: [speaker: is "a minute to name, hours to write" your experience, and from which work?]
VERIFY: the time axis (0 to 3 h, one minute drawn to scale) and the reference bar running past it are my choice of scale, not a measurement [verify]. If unconfirmed, drop the axis labels and say "much longer".
-->

<svg class="dg mt-6" viewBox="0 0 860 260" style="max-height: 20rem">
  <defs>
    <linearGradient id="fade-14" x1="0" x2="1"><stop offset="0.82" stop-color="#080635"/><stop offset="1" stop-color="#080635" stop-opacity="0.15"/></linearGradient>
  </defs>
  <!-- one time axis, linear: the minute is a sliver of the first hour -->
  <text x="196" y="56" text-anchor="end" style="font-size:21px;font-weight:700">name a task</text>
  <rect x="216" y="30" width="4" height="38" style="fill:var(--dm-purple)"/>
  <text x="232" y="56" style="font-size:19px;font-weight:700;fill:var(--dm-purple)">1 minute</text>
  <text x="196" y="136" text-anchor="end" style="font-size:21px;font-weight:700">write its reference</text>
  <rect x="216" y="110" height="38" rx="3" :style="{ fill: 'url(#fade-14)', width: $clicks >= 1 ? '630px' : '0px', transition: 'width 1.1s cubic-bezier(0.16, 1, 0.3, 1)' }"/>
  <text x="640" y="136" text-anchor="end" :style="{ fontSize: '21px', fontWeight: 700, fill: '#fff', opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.4s 0.7s' }">hours</text>
  <path d="M216 176 H846" style="stroke:var(--dm-muted);stroke-width:1.5;fill:none"/>
  <g v-for="h in [0, 1, 2, 3]" :key="h">
    <path :d="`M${216 + h * 210} 176 v10`" style="stroke:var(--dm-muted);stroke-width:1.5"/>
    <text :x="216 + h * 210" y="214" text-anchor="middle" style="font-size:18px;fill:var(--dm-muted)">{{ h === 0 ? '0' : h + ' h' }}</text>
  </g>
  <text x="846" y="250" text-anchor="end" style="font-size:16px;fill:var(--dm-muted)">time, same scale for both</text>
</svg>

<div v-click="2" class="mt-4 text-center font-bold" style="font-size: 1.8rem; color: var(--dm-purple)">References are the scarce part.</div>
