---
layout: default
outline: 29
tag: 'Does it work?'
practice: true
clicks: 4
---

# Start with the tools

<!--
The team's first test wasn't of the agent at all, but of its search tool, `search_source`, on its own: the searching slide, applied.

[click] Real questions had no references, so we generated them: take a chunk of one of our papers, a few paragraphs, and ask a model for a question it answers. The chunk is the reference.

[click] Each question knows its chunk, so code scores retrieval exactly. Here the right chunk came second: reciprocal rank 0.5.

[click] On every change we log hit at one and recall at three, with the cost of the run next to the scores. [speaker: confirm the metrics the benchmark logs today]

[click] But it only knows the questions we generated. What do real users ask?
-->

<svg class="dg mt-2" viewBox="0 0 860 340" style="max-height: 25rem">
  <defs>
    <marker id="arr-p29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s">
    <!-- state 01: the search tool on its own -->
    <g class="dg-node g29"><rect x="0" y="10" width="140" height="48" rx="3"/><text x="70" y="40" text-anchor="middle" style="font-size:17px">Question</text></g>
    <path d="M142 34 H196" class="dg-line" marker-end="url(#arr-p29)"/>
    <g class="dg-solid"><rect x="200" y="10" width="180" height="48" rx="3"/><text x="290" y="40" text-anchor="middle" style="font-size:17px;font-family:ui-monospace,Menlo,monospace">search_source</text></g>
    <path d="M382 34 H436" class="dg-line" marker-end="url(#arr-p29)"/>
    <g class="dg-node g29"><rect x="440" y="10" width="150" height="48" rx="3"/><text x="515" y="40" text-anchor="middle" style="font-size:17px">top 5 chunks</text></g>
    <!-- click 1: the flip, a chunk becomes a question and its reference -->
    <g v-click="1">
      <g class="dg-node g29"><rect x="0" y="100" width="180" height="48" rx="3"/><text x="90" y="130" text-anchor="middle" :style="{ fontSize: '16px', fontFamily: 'ui-monospace,Menlo,monospace', fontWeight: 700, fill: $clicks === 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">publications#412</text></g>
      <text x="90" y="168" text-anchor="middle" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">A CHUNK</text>
      <path d="M182 124 H256" class="dg-line" marker-end="url(#arr-p29)"/>
      <text x="218" y="114" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">model</text>
      <g class="dg-node g29"><rect x="260" y="92" width="380" height="64" rx="3"/>
        <text x="278" y="118" style="font-size:17px;font-weight:700">a question this chunk answers</text>
        <text x="278" y="143" :style="{ fontSize: '16px', fontFamily: 'ui-monospace,Menlo,monospace', fill: $clicks === 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">expected = publications#412</text></g>
      <text x="656" y="143" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">← THE REFERENCE</text>
    </g>
  </g>
  <!-- click 2: the score, and what the team logs on every change -->
  <g v-click="2">
    <text x="0" y="200" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">TOP 5 FROM search_source</text>
    <g class="dg-node g29" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">
      <rect x="0" y="212" width="100" height="42" rx="3"/><text x="50" y="239" text-anchor="middle">#398</text>
      <rect x="110" y="212" width="100" height="42" rx="3" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2.4"/><text x="160" y="239" text-anchor="middle" style="font-weight:700;fill:var(--dm-purple)">#412</text>
      <rect x="220" y="212" width="100" height="42" rx="3"/><text x="270" y="239" text-anchor="middle">#413</text>
      <rect x="330" y="212" width="100" height="42" rx="3"/><text x="380" y="239" text-anchor="middle">#57</text>
      <rect x="440" y="212" width="100" height="42" rx="3"/><text x="490" y="239" text-anchor="middle">#1203</text>
    </g>
    <text x="160" y="276" text-anchor="middle" class="dg-cap" style="font-size:13px">RANK 2</text>
    <path d="M200 271 H700 V260" style="fill:none;stroke:var(--dm-purple);stroke-width:1.5"/>
    <rect x="550" y="206" width="300" height="54" rx="8" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2"/>
    <text x="700" y="239" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">reciprocal rank = 1/2 = 0.5</text>
    <!-- logged on every change -->
    <g v-click="3"><g v-for="(c, i) in [['hit@1', 0, 96], ['recall@3', 106, 124], ['cost per run', 240, 150]]" :key="i">
      <rect :x="c[1]" y="296" :width="c[2]" height="36" rx="18" style="fill:var(--dm-navy)"/>
      <text :x="c[1] + c[2] / 2" y="320" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">{{ c[0] }}</text>
    </g></g>
  </g>
  <!-- click 3: the hole -->
  <text v-click="4" x="850" y="320" text-anchor="end" style="font-size:18px;font-style:italic;fill:var(--dm-muted)">only the questions we generated</text>
</svg>

<style>
.dg .g29 rect { stroke: var(--dm-muted); }
</style>
