---
layout: default
outline: 43
tag: 'Backup'
clicks: 2
---

# Two more mistakes you will meet

<!--
Two more mistakes show up often enough to know by name.

[click] A premature "done": the agent stops early, or checks its work against its own misreading. It's the job that logs success and wrote zero rows. In MAST, a study of multi-agent traces, premature termination is 6.2% of traces and no or incomplete verification 8.2%. MAST looked at multi-agent systems, so take these as a sense of how common it is, not a rate for our agent. In the trace: no real check ran before the final answer.

[click] Ignoring a tool error: a span returns an error or an empty result, and the next call carries on as if nothing happened, like a pipeline step that swallows an exception and passes an empty table on. The mistake stays hidden until it is too late to recover. In the trace: an error span, then business as usual.
-->

<svg class="dg mt-10" viewBox="0 0 860 300">
  <defs>
    <marker id="arr-66" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-if="$clicks >= 1" :class="$clicks >= 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <text x="0" y="63" style="font-size:22px;font-weight:700;fill:var(--dm-purple)">Premature done</text>
    <rect x="200" y="36" width="110" height="40" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.2"/><text x="255" y="62" text-anchor="middle" style="font-size:16px">search</text>
    <path d="M310 56 H334" class="dg-line" marker-end="url(#arr-66)"/>
    <rect x="338" y="36" width="140" height="40" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.2"/><text x="408" y="62" text-anchor="middle" style="font-size:16px">draft answer</text>
    <path d="M478 56 H502" class="dg-line" marker-end="url(#arr-66)"/>
    <rect x="506" y="36" width="100" height="40" rx="3" style="fill:none;stroke:var(--dm-muted);stroke-width:1.2;stroke-dasharray:5 4"/>
    <text x="556" y="62" text-anchor="middle" style="font-size:16px;fill:var(--dm-muted)">check</text>
    <text x="556" y="28" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-coral)">✗</text>
    <path d="M606 56 H630" class="dg-line" marker-end="url(#arr-66)"/>
    <g class="dg-solid"><rect x="634" y="36" width="140" height="40" rx="3"/><text x="704" y="62" text-anchor="middle" style="font-size:16px">final answer</text></g>
    <text x="200" y="112" style="font-size:16px;fill:var(--dm-muted)">no real check ran</text>
  </g>
  <g v-if="$clicks >= 2">
    <text x="0" y="223" style="font-size:22px;font-weight:700;fill:var(--dm-purple)">Ignored error</text>
    <rect x="200" y="196" width="180" height="40" rx="3" style="fill:var(--dm-coral)"/>
    <text x="290" y="222" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">query_db: ERROR</text>
    <path d="M380 216 H404" class="dg-line" marker-end="url(#arr-66)"/>
    <rect x="408" y="196" width="140" height="40" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.2"/><text x="478" y="222" text-anchor="middle" style="font-size:16px">draft answer</text>
    <path d="M548 216 H572" class="dg-line" marker-end="url(#arr-66)"/>
    <g class="dg-solid"><rect x="576" y="196" width="140" height="40" rx="3"/><text x="646" y="222" text-anchor="middle" style="font-size:16px">final answer</text></g>
    <text x="200" y="272" style="font-size:16px;fill:var(--dm-muted)">error span, then business as usual</text>
  </g>
</svg>
