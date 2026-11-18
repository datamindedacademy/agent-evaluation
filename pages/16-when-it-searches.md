---
layout: default
outline: 16
tag: 'Does it work?'
clicks: 4
---

# When it searches, check what came back

<!--
First station: does it work? It uses both: the test set and the grader. Four kinds of task, and with each the reference, the grader and the count change. The first: the agent searches. A search tool, a retriever, a lookup: an input goes in, a ranked list of documents comes out.

[click] The reference is the documents that should come back, by their ids: here two are right, number 412 and number 57.

[click] The grader is code. Is a right one in the top three: hit at three. How many of the right ones came back: recall. Two are right and only one is in the top three, so one half. How high the first right one ranks: one over its rank. 1 is first place, 0.5 is second, 0.1 is tenth; here it's second, so 0.5. Exact, free, on every change.

[click] The catch: real inputs come without a reference. Nobody wrote down which document answers a few typed words. So flip it: take a piece of a document and ask a model to write a question it answers. The piece it came from is the reference.

[click] And test the search on its own, without the agent around it. If the search misses, every step after it works from the wrong text: errors compound. Most searches give the same list every time, so one run per change and an average over the set is enough.
-->

<div class="tk-body">
<div class="tk-chip"><span class="i-ph-magnifying-glass-bold tk-icon" />Searches<span class="tk-n">TASK 1 OF 4</span></div>

<svg class="dg mt-5" viewBox="0 0 860 262">
  <defs>
    <marker id="arr-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
    <!-- state 01: input → search → a ranked list -->
    <g class="dg-node g16"><rect x="0" y="22" width="96" height="46" rx="3"/></g>
    <text x="48" y="51" text-anchor="middle" style="font-size:17px">input</text>
    <path d="M98 45 H130" class="dg-line" marker-end="url(#arr-16)"/>
    <g class="dg-solid"><rect x="134" y="22" width="110" height="46" rx="3"/><text x="189" y="51" text-anchor="middle" style="font-size:17px">search</text></g>
    <path d="M246 45 H278" class="dg-line" marker-end="url(#arr-16)"/>
    <g style="font-family:ui-monospace,Menlo,monospace">
      <template v-for="(id, i) in ['#398', '#412', '#413', '#57', '#1203']" :key="id">
        <text :x="320 + i * 82" y="12" text-anchor="middle" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">{{ i + 1 }}</text>
        <rect :x="284 + i * 82" y="22" width="72" height="46" rx="3" :style="['#412', '#57'].includes(id) && $clicks >= 2 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2.4' : 'fill:#fff;stroke:var(--dm-muted);stroke-width:1.2'"/>
        <text :x="320 + i * 82" y="51" text-anchor="middle" :style="['#412', '#57'].includes(id) && $clicks >= 2 ? 'font-size:16px;font-weight:700;fill:var(--dm-purple)' : 'font-size:16px;fill:var(--dm-muted)'">{{ id }}</text>
      </template>
    </g>
    <g v-click="1">
      <text x="716" y="38" class="dg-cap" style="font-size:13px">REFERENCE</text>
      <text x="716" y="64" style="font-size:20px;font-weight:700;font-family:ui-monospace,Menlo,monospace;fill:var(--dm-purple)">#412 · #57</text>
    </g>
    <g v-click="2">
      <g class="dg-solid">
        <rect x="284" y="92" width="112" height="38" rx="3"/><text x="340" y="117" text-anchor="middle" style="font-size:15px;font-family:ui-monospace,Menlo,monospace">hit@3 ✓</text>
        <rect x="406" y="92" width="130" height="38" rx="3"/><text x="471" y="117" text-anchor="middle" style="font-size:15px;font-family:ui-monospace,Menlo,monospace">recall = 1/2</text>
        <rect x="546" y="92" width="138" height="38" rx="3"/><text x="615" y="117" text-anchor="middle" style="font-size:15px;font-family:ui-monospace,Menlo,monospace">1/rank = 0.5</text>
      </g>
      <text x="284" y="152" style="font-size:14px;fill:var(--dm-muted)">code</text>
    </g>
  </g>
  <!-- click 3: the flip -->
  <g v-click="3" :class="{ 'dg-dim': $clicks >= 4 }" style="transition: opacity 0.3s">
    <g class="dg-node g16"><rect x="0" y="190" width="100" height="46" rx="3"/></g>
    <text x="50" y="219" text-anchor="middle" style="font-size:16px;font-weight:700;font-family:ui-monospace,Menlo,monospace">#412</text>
    <text x="0" y="256" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">A PIECE OF A DOCUMENT</text>
    <path d="M102 213 H196" class="dg-line" marker-end="url(#arr-16)"/>
    <text x="149" y="203" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">model</text>
    <g class="dg-node g16"><rect x="200" y="186" width="330" height="54" rx="3"/></g>
    <text x="218" y="219" style="font-size:17px;font-weight:700">a question this piece answers</text>
    <text x="552" y="219" class="dg-cap" style="font-size:13px">REFERENCE =</text>
    <text x="674" y="220" style="font-size:20px;font-weight:700;font-family:ui-monospace,Menlo,monospace;fill:var(--dm-purple)">#412</text>
  </g>
</svg>

<div v-click="4" class="tk-take">Test the search alone, first</div>
</div>

<style>
.dg .g16 rect { stroke: var(--dm-muted); }
.tk-body { display: flex; flex-direction: column; height: 22.6rem; }
.tk-chip { display: inline-flex; align-self: flex-start; align-items: center; gap: 0.55rem; padding: 0.35rem 0.9rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.05rem; color: var(--dm-navy); white-space: nowrap; }
.tk-icon { font-size: 1.4rem; color: var(--dm-purple); }
.tk-n { margin-left: 0.4rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; font-weight: 400; letter-spacing: 0.14em; color: var(--dm-muted); }
.tk-take { margin-top: auto; font-weight: 700; font-size: 1.3rem; color: var(--dm-purple); }
</style>
