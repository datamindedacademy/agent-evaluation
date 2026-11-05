---
layout: default
outline: 66
tag: What's underneath, and the tools
atlas: true
---

# How they stack, in Atlas

<!--
Here's how they fit together in Atlas.

[click] Every run starts from a pinned agent and a snapshot.

[click] Phoenix collects the trace of every run: that's how we followed row 12 of the user test to its trace.

[click] DeepEval scores the test set on every change, hit@1 and recall@3 for retrieval.

[click] MLflow, an open-source tracker for experiments, is our ledger of runs, so we can put two configurations side by side. Harbor isn't here, because Atlas has no end state to verify; the analyst agent would add it.

[click] So: pin it, label it, trace it, score it, compare it. That's the plumbing underneath. Next, let's put the whole module together in one loop you can start with tomorrow.
-->

<svg class="dg mt-4" viewBox="0 0 860 280">
  <defs>
    <marker id="arr-58" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-solid">
      <rect x="20" y="95" width="250" height="90" rx="3"/>
      <text x="36" y="132" style="font-size:15px;font-weight:700">Agent@commit</text>
      <text x="36" y="154" style="font-size:15px;font-weight:700">+ Sources@snapshot</text>
    </g>
  </g>
  <g v-click>
    <path d="M270 125 C 320 125, 320 40, 380 40" class="dg-line" marker-end="url(#arr-58)"/>
    <g class="dg-node">
      <rect x="384" y="15" width="300" height="50" rx="3"/>
      <text x="400" y="45" style="font-size:15px;font-weight:700">Phoenix: traces</text>
    </g>
  </g>
  <g v-click>
    <path d="M270 140 H380" class="dg-line" marker-end="url(#arr-58)"/>
    <g class="dg-node">
      <rect x="384" y="105" width="300" height="70" rx="3"/>
      <text x="400" y="132" style="font-size:15px;font-weight:700">DeepEval: scores the test set</text>
      <text x="400" y="158" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;fill:var(--dm-purple)">hit@1</text>
      <text x="470" y="158" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;fill:var(--dm-purple)">recall@3</text>
    </g>
  </g>
  <g v-click>
    <path d="M270 155 C 320 155, 320 240, 380 240" class="dg-line" marker-end="url(#arr-58)"/>
    <g class="dg-node">
      <rect x="384" y="215" width="300" height="50" rx="3"/>
      <text x="400" y="245" style="font-size:15px;font-weight:700">MLflow: ledger of runs</text>
    </g>
  </g>
</svg>

<div v-click class="mt-2 text-center text-xl font-bold" style="color: var(--dm-purple)">Pin it. Label it. Trace it. Score it. Compare it.</div>
