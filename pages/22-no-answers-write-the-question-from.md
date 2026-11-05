---
layout: default
outline: 22
tag: Designing the test set
atlas: true
---

# No answers? <span class="dm-accent">Write the question from the answer</span>

<!--
There's a cheap place to start: test the tools before the whole agent.

[click] In Atlas the agent searches through a tool called search_source, so we benchmark that on its own, no agent in the loop. A question goes in, the top chunks come out, and we need to know which chunk was right.

[click] The catch: real questions come with no answers. A researcher types "mos2 mobility after anneal?" and nobody wrote down the right chunk.

[click] So we flip it. Take a chunk of a real paper, ask an LLM to write a question it answers. Real questions set the style, the chunk is the answer, and the chunk's id is the answer key. It's a pub quiz: you start from the fact, then write the question.

[click] Now each question knows its chunk, so we score retrieval exactly. The right chunk came back second, so the score is one over two: 0.5, reciprocal rank. We keep scoring light here; judging answers in general comes later.
-->

<svg class="dg" viewBox="0 0 860 350">
  <defs>
    <marker id="arr-21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- pipeline: question -> search_source -> top-k chunks -> expected -->
  <g v-click>
    <g class="dg-node"><rect x="0" y="10" width="140" height="44" rx="3"/><text x="70" y="37" text-anchor="middle" style="font-size:14px">Question</text></g>
    <path d="M142 32 H196" class="dg-line" marker-end="url(#arr-21)"/>
    <g class="dg-solid"><rect x="200" y="10" width="170" height="44" rx="3"/><text x="285" y="37" text-anchor="middle" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">search_source</text></g>
    <path d="M372 32 H426" class="dg-line" marker-end="url(#arr-21)"/>
    <g class="dg-node"><rect x="430" y="10" width="140" height="44" rx="3"/><text x="500" y="37" text-anchor="middle" style="font-size:14px">top-k chunks</text></g>
    <text x="600" y="38" style="font-size:14px;font-family:ui-monospace,Menlo,monospace;fill:var(--dm-muted)">expected = </text>
    <text x="688" y="40" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">?</text>
  </g>
  <g v-click>
    <text x="0" y="82" class="dg-note" style="font-size:14px">“mos2 mobility after anneal?”</text>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="0" y="130" width="150" height="44" rx="3"/><text x="75" y="157" text-anchor="middle" style="font-size:14px;font-family:ui-monospace,Menlo,monospace;font-weight:700;fill:var(--dm-purple)">publications#412</text></g>
    <text x="75" y="192" text-anchor="middle" class="dg-cap" style="font-size:14px">CHUNK</text>
    <path d="M152 152 H206" class="dg-line" marker-end="url(#arr-21)"/>
    <text x="180" y="142" text-anchor="middle" class="dg-note" style="font-size:14px">LLM</text>
    <g class="dg-solid"><rect x="210" y="124" width="430" height="56" rx="3"/>
      <text x="228" y="146" style="font-size:15px;font-weight:700">Which anneal temperature maximised MoS₂ mobility?</text>
      <text x="228" y="170" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">expected = publications#412</text></g>
  </g>
  <g v-click>
    <text x="0" y="236" class="dg-cap" style="font-size:14px">TOP 5 CHUNKS FROM PUBLICATIONS</text>
    <g class="dg-node" style="font-family:ui-monospace,Menlo,monospace">
      <rect x="0" y="250" width="110" height="40" rx="3"/><text x="55" y="275" text-anchor="middle">#398</text>
      <rect x="120" y="250" width="110" height="40" rx="3" style="fill:var(--dm-authentic)"/><text x="175" y="275" text-anchor="middle" style="font-weight:700">#412</text>
      <rect x="240" y="250" width="110" height="40" rx="3"/><text x="295" y="275" text-anchor="middle">#413</text>
      <rect x="360" y="250" width="110" height="40" rx="3"/><text x="415" y="275" text-anchor="middle">#57</text>
      <rect x="480" y="250" width="110" height="40" rx="3"/><text x="535" y="275" text-anchor="middle">#1203</text>
    </g>
    <text x="175" y="312" text-anchor="middle" class="dg-cap" style="font-size:14px">EXPECTED · RANK 2</text>
    <text x="620" y="280" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">reciprocal rank = 0.5</text>
  </g>
</svg>
