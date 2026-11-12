---
layout: default
outline: 22
tag: 'Does it work? · the test set'
clicks: 4
practice: true
---

# Start from the answer

<!--
A task is a question plus what counts as right, and real questions come without the second half. Here's how the team started, small: test one tool before the whole agent.

[click] The knowledge agent searches through a tool called search_source, so we benchmark that on its own, no agent in the loop. A chunk is a piece of a paper, a few paragraphs, the unit the search hands back, like the rows a query returns; top-k just means the best few. A question goes in, the top chunks come out, and we need to know which chunk was right.

[click] The catch: real questions have no answers. An employee types a few words, and nobody ever wrote down the right chunk.

[click] So we flip it. Take a chunk of one of our papers and ask a model to write a question that this chunk answers. It's a standard way to build retrieval test sets. One warning: a plain "give me test questions" prompt gets you generic, repetitive questions, so give the model structure. The real questions set the style, the chunk is the answer, and the chunk's id is the answer key. It's a pub quiz: the quizmaster starts from the fact and writes the question backwards.

[click] Now each question knows its chunk, so we score retrieval exactly. The right chunk came back second, so the score is one over two: 0.5, the reciprocal rank, the usual metric here: one over the rank of the first right result. Keep that card in mind; it comes back when we pick graders. But our employee's question, compare the methods across three years of papers, has no single chunk. What then?
-->

<svg class="dg mt-2" viewBox="0 0 860 340" style="max-height: 25rem">
  <defs>
    <marker id="arr-19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click="1"><g :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
    <g class="dg-node g19"><rect x="0" y="10" width="140" height="48" rx="3"/><text x="70" y="40" text-anchor="middle" style="font-size:17px">Question</text></g>
    <path d="M142 34 H196" class="dg-line" marker-end="url(#arr-19)"/>
    <g class="dg-solid"><rect x="200" y="10" width="180" height="48" rx="3"/><text x="290" y="40" text-anchor="middle" style="font-size:17px;font-family:ui-monospace,Menlo,monospace">search_source</text></g>
    <path d="M382 34 H436" class="dg-line" marker-end="url(#arr-19)"/>
    <g class="dg-node g19"><rect x="440" y="10" width="150" height="48" rx="3"/><text x="515" y="40" text-anchor="middle" style="font-size:17px">top-k chunks</text></g>
    <text x="620" y="41" style="font-size:17px;font-family:ui-monospace,Menlo,monospace;fill:var(--dm-muted)">expected =</text>
    <text x="742" y="44" :style="{ fontSize: '28px', fontWeight: 700, fill: $clicks >= 2 ? 'var(--dm-coral)' : 'var(--dm-purple)' }">?</text>
  </g></g>
  <g v-click="2"><g :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
    <rect x="0" y="74" width="300" height="40" rx="6" style="fill:var(--dm-surface)"/>
    <text x="16" y="100" style="font-size:16px;font-style:italic;fill:var(--dm-muted)">a few words an employee typed</text>
  </g></g>
  <g v-click="3">
    <g class="dg-node g19"><rect x="0" y="148" width="180" height="48" rx="3"/><text x="90" y="178" text-anchor="middle" :style="{ fontSize: '16px', fontFamily: 'ui-monospace,Menlo,monospace', fontWeight: 700, fill: $clicks === 3 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">publications#412</text></g>
    <text x="90" y="216" text-anchor="middle" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">A CHUNK</text>
    <path d="M182 172 H256" class="dg-line" marker-end="url(#arr-19)"/>
    <text x="218" y="162" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">model</text>
    <g class="dg-node g19"><rect x="260" y="140" width="380" height="64" rx="3"/>
      <text x="278" y="166" style="font-size:17px;font-weight:700">a question this chunk answers</text>
      <text x="278" y="191" :style="{ fontSize: '16px', fontFamily: 'ui-monospace,Menlo,monospace', fill: $clicks === 3 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">expected = publications#412</text></g>
  </g>
  <g v-click="4">
    <text x="0" y="252" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">TOP 5 FROM search_source</text>
    <g class="dg-node g19" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">
      <rect x="0" y="264" width="100" height="42" rx="3"/><text x="50" y="291" text-anchor="middle">#398</text>
      <rect x="110" y="264" width="100" height="42" rx="3" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2.4"/><text x="160" y="291" text-anchor="middle" style="font-weight:700;fill:var(--dm-purple)">#412</text>
      <rect x="220" y="264" width="100" height="42" rx="3"/><text x="270" y="291" text-anchor="middle">#413</text>
      <rect x="330" y="264" width="100" height="42" rx="3"/><text x="380" y="291" text-anchor="middle">#57</text>
      <rect x="440" y="264" width="100" height="42" rx="3"/><text x="490" y="291" text-anchor="middle">#1203</text>
    </g>
    <text x="160" y="328" text-anchor="middle" class="dg-cap" style="font-size:13px">RANK 2</text>
    <rect x="590" y="258" width="250" height="54" rx="8" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2"/>
    <text x="715" y="292" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">reciprocal rank = 0.5</text>
  </g>
</svg>

<style>
.dg .g19 rect { stroke: var(--dm-muted); }
</style>
