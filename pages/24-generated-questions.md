---
layout: default
outline: 24
tag: 'Does it work?'
clicks: 4
practice: true
---

# Start with the tools

<!--
The team's first test wasn't of the agent at all, but of one tool.

[click] The knowledge agent searches through a tool called search_source, so we benchmarked that on its own, no agent involved. If the search misses the right chunk, every step after it works from the wrong text: errors compound. So test the first step on its own. A chunk is a piece of a paper, a few paragraphs, the unit the search hands back. A question goes in, the top chunks come out, and we need to know which chunk was right.

[click] The catch: real questions have no answers. An employee types a few words, and nobody ever wrote down the right chunk.

[click] So we flipped it. Take a chunk of one of our papers and ask a model to write a question that this chunk answers. The chunk the question came from is its answer key.

[click] Now each question knows its chunk, so we score retrieval exactly. The right chunk came back second, so the score is one over two: 0.5, the reciprocal rank, one over the rank of the first right result. That's the cheapest grader from the first part, code: exact, free, and it runs on every change. But it only knows the questions we generated. What do real users ask?
-->

<svg class="dg mt-2" viewBox="0 0 860 340" style="max-height: 25rem">
  <defs>
    <marker id="arr-25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
    <!-- state 01: the one tool, alone -->
    <g class="dg-solid"><rect x="200" y="10" width="180" height="48" rx="3"/><text x="290" y="40" text-anchor="middle" style="font-size:17px;font-family:ui-monospace,Menlo,monospace">search_source</text></g>
    <g v-click="1">
      <g class="dg-node g25"><rect x="0" y="10" width="140" height="48" rx="3"/><text x="70" y="40" text-anchor="middle" style="font-size:17px">Question</text></g>
      <path d="M142 34 H196" class="dg-line" marker-end="url(#arr-25)"/>
      <path d="M382 34 H436" class="dg-line" marker-end="url(#arr-25)"/>
      <g class="dg-node g25"><rect x="440" y="10" width="150" height="48" rx="3"/><text x="515" y="40" text-anchor="middle" style="font-size:17px">top 5 chunks</text></g>
      <!-- callback: the fifth reason, grey; dims with the top row at click 3 -->
      <foreignObject x="440" y="74" width="300" height="44"><div style="display:flex;align-items:center;height:44px"><DmHard kind="steps" grey /></div></foreignObject>
      <text x="620" y="41" style="font-size:17px;font-family:ui-monospace,Menlo,monospace;fill:var(--dm-muted)">expected =</text>
      <text x="742" y="44" :style="{ fontSize: '28px', fontWeight: 700, fill: $clicks >= 2 ? 'var(--dm-coral)' : 'var(--dm-purple)' }">?</text>
    </g>
    <g v-click="2">
      <path d="M70 60 V78" style="stroke:var(--dm-muted);stroke-width:1.5;stroke-dasharray:4 3"/>
      <rect x="0" y="80" width="140" height="50" rx="6" style="fill:var(--dm-surface)"/>
      <text x="70" y="101" text-anchor="middle" style="font-size:14px;font-style:italic;fill:var(--dm-muted)">a few words</text>
      <text x="70" y="120" text-anchor="middle" style="font-size:14px;font-style:italic;fill:var(--dm-muted)">an employee typed</text>
    </g>
  </g>
  <g v-click="3">
    <g class="dg-node g25"><rect x="0" y="152" width="180" height="48" rx="3"/><text x="90" y="182" text-anchor="middle" :style="{ fontSize: '16px', fontFamily: 'ui-monospace,Menlo,monospace', fontWeight: 700, fill: $clicks === 3 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">publications#412</text></g>
    <text x="90" y="220" text-anchor="middle" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">A CHUNK</text>
    <path d="M182 176 H256" class="dg-line" marker-end="url(#arr-25)"/>
    <text x="218" y="166" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">model</text>
    <g class="dg-node g25"><rect x="260" y="144" width="380" height="64" rx="3"/>
      <text x="278" y="170" style="font-size:17px;font-weight:700">a question this chunk answers</text>
      <text x="278" y="195" :style="{ fontSize: '16px', fontFamily: 'ui-monospace,Menlo,monospace', fill: $clicks === 3 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">expected = publications#412</text></g>
    <text x="656" y="195" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">← THE ANSWER KEY</text>
  </g>
  <g v-click="4">
    <text x="0" y="252" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">TOP 5 FROM search_source</text>
    <g class="dg-node g25" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">
      <rect x="0" y="264" width="100" height="42" rx="3"/><text x="50" y="291" text-anchor="middle">#398</text>
      <rect x="110" y="264" width="100" height="42" rx="3" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2.4"/><text x="160" y="291" text-anchor="middle" style="font-weight:700;fill:var(--dm-purple)">#412</text>
      <rect x="220" y="264" width="100" height="42" rx="3"/><text x="270" y="291" text-anchor="middle">#413</text>
      <rect x="330" y="264" width="100" height="42" rx="3"/><text x="380" y="291" text-anchor="middle">#57</text>
      <rect x="440" y="264" width="100" height="42" rx="3"/><text x="490" y="291" text-anchor="middle">#1203</text>
    </g>
    <text x="160" y="328" text-anchor="middle" class="dg-cap" style="font-size:13px">RANK 2</text>
    <path d="M200 323 H700 V312" style="fill:none;stroke:var(--dm-purple);stroke-width:1.5"/>
    <rect x="550" y="258" width="300" height="54" rx="8" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2"/>
    <text x="700" y="291" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">reciprocal rank = 1/2 = 0.5</text>
  </g>
</svg>

<style>
.dg .g25 rect { stroke: var(--dm-muted); }
</style>
