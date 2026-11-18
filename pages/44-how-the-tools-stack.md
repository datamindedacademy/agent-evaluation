---
layout: default
outline: 44
tag: 'Backup'
practice: true
---

# How the tools stack

<!--
Here's how the tools fit together on the knowledge agent.

[click] Every run starts from a pinned agent and a snapshot of the sources, and every run carries the label from "No label, no result".

[click] Phoenix collects the trace of every run: that's how we went from the complaint to the trace behind it.

[click] DeepEval scores the test set on every change: hit@1 and recall@3 for retrieval, whether the right chunk came first, and whether it was in the top three.

[click] MLflow, an open-source tracker for experiments, is the ledger of runs, so two configurations sit side by side. Harbor isn't here: the knowledge agent only reads, so there is no end state to verify. It joins the day the agent runs code, and it's what you use in the lab.

[click] So: pin it, label it, trace it, score it, compare it.
-->

<svg class="dg mt-4" viewBox="-40 0 860 280">
  <defs>
    <marker id="arr-68" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-solid">
      <rect x="20" y="95" width="250" height="90" rx="3"/>
      <text x="36" y="132" style="font-size:17px;font-weight:700">Agent@commit</text>
      <text x="36" y="154" style="font-size:17px;font-weight:700">+ Sources@snapshot</text>
    </g>
    <text x="36" y="210" style="font-size:14px;fill:var(--dm-muted)">+ label: question, commit,</text>
    <text x="36" y="230" style="font-size:14px;fill:var(--dm-muted)">snapshot, trace, verdict</text>
  </g>
  <g v-click>
    <path d="M270 125 C 320 125, 320 40, 380 40" class="dg-line" marker-end="url(#arr-68)"/>
    <g class="dg-node">
      <rect x="384" y="15" width="300" height="50" rx="3"/>
      <text x="400" y="45" style="font-size:17px;font-weight:700">Phoenix: traces</text>
    </g>
  </g>
  <g v-click>
    <path d="M270 140 H380" class="dg-line" marker-end="url(#arr-68)"/>
    <g class="dg-node">
      <rect x="384" y="105" width="300" height="70" rx="3"/>
      <text x="400" y="132" style="font-size:17px;font-weight:700">DeepEval: scores the test set</text>
      <text x="400" y="158" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;fill:var(--dm-purple)">hit@1</text>
      <text x="470" y="158" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;fill:var(--dm-purple)">recall@3</text>
    </g>
  </g>
  <g v-click>
    <path d="M270 155 C 320 155, 320 240, 380 240" class="dg-line" marker-end="url(#arr-68)"/>
    <g class="dg-node">
      <rect x="384" y="215" width="300" height="50" rx="3"/>
      <text x="400" y="245" style="font-size:17px;font-weight:700">MLflow: ledger of runs</text>
    </g>
  </g>
</svg>

<div v-click class="mt-2 text-center text-xl font-bold" style="color: var(--dm-purple)">Pin it. Label it. Trace it. Score it. Compare it.</div>
