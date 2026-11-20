---
layout: default
outline: 17
tag: 'Grading'
loop: broken
clicks: 3
---

# A grader is two choices

<!--
The thing that checks is a **grader**, and a grader is two choices.

[click] First: what do you look at? The outcome, the answer, or a step on the way. Look at the outcome first; it's what the user lives with.

[click] Second: who looks? **Code**, a **model** or a **person**. Cheapest first: code is free and never changes its mind; a person is slow and expensive; a model sits in between, and we come to it in a moment.

[click] A check on one step alone works like a unit test; a check on the whole task, start to outcome, is end-to-end. You want both: the step checks tell you where, the end-to-end check tells you whether.

Sources: LangChain, Evaluating deep agents: our learnings, 3 Dec 2025, https://www.langchain.com/blog/evaluating-deep-agents-our-learnings ("Think of single-step evals as your 'unit tests'"; full agent turns for the "end state"). LangSmith, evaluation approaches, https://docs.langchain.com/langsmith/evaluation-approaches.md. Anthropic, Demystifying evals for AI agents, 9 Jan 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (rigid step grading "results in overly brittle tests").
-->

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 1.6rem">
  <defs>
    <marker id="arr-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-muted)"/></marker>
  </defs>
  <!-- state 01: the term -->
  <text x="0" y="16" class="dg-cap" style="font-size:13px">GRADER</text>
  <text x="0" y="40" style="font-size:16px;fill:var(--dm-muted)">the thing that checks</text>
  <!-- click 1: what you look at, three rows -->
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="0" y="80" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">WHAT YOU LOOK AT</text>
    <template v-for="(r, i) in ['Outcome', 'Answer', 'A step']" :key="r">
      <rect x="0" :y="96 + i * 68" width="640" height="58" rx="4" :style="i === 0 ? 'fill:var(--dm-lilac)' : 'fill:var(--dm-surface)'"/>
      <text x="18" :y="132 + i * 68" :style="'font-size:21px;font-weight:700;' + (i === 0 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-navy)')">{{ r }}</text>
    </template>
  </g>
  <!-- click 2: who looks, three columns cut the rows into cells -->
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="220" y="16" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">WHO LOOKS</text>
    <text x="220" y="44" style="font-size:14px;fill:var(--dm-muted)">cheap</text>
    <path d="M268 40 H566" style="stroke:var(--dm-muted);stroke-width:1.5;fill:none" marker-end="url(#arr-16)"/>
    <text x="640" y="44" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">expensive</text>
    <template v-for="(c, j) in ['Code', 'Model', 'Person']" :key="c">
      <text :x="290 + j * 140" y="80" text-anchor="middle" :style="'font-size:19px;font-weight:700;' + (j === 0 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-navy)')">{{ c }}</text>
      <path :d="`M${220 + j * 140} 96 V294`" style="stroke:#fff;stroke-width:6"/>
    </template>
    <rect x="223" y="96" width="134" height="58" style="fill:var(--dm-purple);opacity:0.35"/>
  </g>
  <!-- click 3: the two brackets -->
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">
    <path d="M656 100 H668 V150 H656" style="stroke:var(--dm-navy);stroke-width:2;fill:none"/>
    <text x="682" y="122" style="font-size:18px;font-weight:700">end-to-end</text>
    <text x="682" y="144" style="font-size:14px;fill:var(--dm-muted)">tells you whether</text>
    <path d="M656 240 H668 V290 H656" style="stroke:var(--dm-navy);stroke-width:2;fill:none"/>
    <text x="682" y="262" style="font-size:18px;font-weight:700">like a unit test</text>
    <text x="682" y="284" style="font-size:14px;fill:var(--dm-muted)">tells you where</text>
  </g>
</svg>
