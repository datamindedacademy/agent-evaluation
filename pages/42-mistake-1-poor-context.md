---
layout: default
outline: 42
tag: 'Why?'
---

# Mistake 1: it never saw the paper

<!--
The model can only work with what's in front of it, like a student who answers from whatever pages happen to be open on the desk. Our trace is that: five chunks, all from one paper.

[click] Poor context comes in two kinds. Too much, or too noisy: Chroma tested 18 models from four providers and performance changed a lot as the input grew, even on simple tasks, and even a single distracting passage made it worse. Or wrong and incomplete, which is ours: the search returned thin evidence and the model trusted it.

[click] In the trace you see huge tool outputs or, like ours, an answer resting on fewer sources than the question needs.

[click] To catch it in a test: count the distinct sources in what came back, and flag tool outputs above a size limit. The fix, making what goes in smaller and sharper, belongs to Context Engineering. Our job is to see it. The second mistake isn't about what the model sees; it's about how long it has to keep going.
-->

<svg class="dg" viewBox="0 0 860 132">
  <!-- callback: the query_source row of the 2023-paper trace, grey, same geometry shifted up by 120 -->
  <g transform="translate(0 -120)">
    <rect x="516" y="126" width="344" height="58" rx="3" style="fill:#fff;stroke:var(--dm-muted);stroke-dasharray:4 3"/>
    <text x="532" y="148" style="font-size:14px;font-family:ui-monospace,Menlo,monospace;fill:var(--dm-muted)">query_source</text>
    <text x="844" y="148" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">5 chunks</text>
    <text x="548" y="172" style="font-size:14px;fill:var(--dm-muted)">all 5 from one 2024 paper</text>
  </g>
  <g v-click>
    <path d="M688 64 V84" class="dg-line" style="stroke:var(--dm-muted)"/>
    <text x="0" y="72" class="dg-cap" style="font-size:12px">POOR CONTEXT</text>
    <rect x="0" y="84" width="410" height="46" rx="8" style="fill:var(--dm-surface)"/>
    <text x="205" y="113" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-muted)">too much or noisy</text>
    <rect x="450" y="84" width="410" height="46" rx="8" style="fill:#e9edff;stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="655" y="113" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">wrong or incomplete</text>
  </g>
</svg>

<div v-click class="mt-4 px-5 py-4 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9.5rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple)">IN THE TRACE</div>
  <div style="font-size: 1.1rem">huge tool output · <span style="color: var(--dm-purple); font-weight: 700">too few sources for the question</span></div>
</div>
<div v-click class="mt-3 px-5 py-4 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9.5rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple)">CATCH IT WITH</div>
  <div style="font-size: 1.1rem"><span style="color: var(--dm-purple); font-weight: 700">distinct-source count</span> · output-size check</div>
</div>
