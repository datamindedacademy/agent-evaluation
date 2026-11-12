---
layout: default
outline: 38
tag: 'Why?'
---

# 95% per step, 60% overall

<!--
Start with why a wrong answer doesn't point at its cause. It's arithmetic: an agent isn't one decision, it's a chain of steps, one per trip of the model and its tools.

[click] Say each step is right 95% of the time, which sounds great.

[click] Chain ten steps, and assuming the errors are independent, 0.95 to the power ten is about 60%. You know this one from your own work: a pipeline of ten steps that each silently drop 5% of the rows. Every step looks fine, and the final table is missing about 40% of what came in.

[click] And the error doesn't show where it happens. A slip early on is carried along and turns up as a wrong answer at the end, with nothing near the end looking odd. Anthropic puts it this way: agents work across many turns, changing things as they go, "which means mistakes can propagate and compound." And independence is the kind assumption: a 2025 study found that models get worse per step as runs get longer, and more likely to slip once their own earlier errors are in the context. So 60% is the best case. That's our complaint: the answer names one paper, and the answer alone can't tell you which step lost the other. You need the path the agent took, step by step. That path has a name.
-->

<svg class="dg mt-4" viewBox="0 0 860 250">
  <defs>
    <marker id="arr-35" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <g v-click>
    <text x="0" y="26" style="font-size:16px;font-weight:700">95% per step</text>
    <g class="dg-node"><rect x="0" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/></g>
    <text x="31" y="77" text-anchor="middle" style="font-size:13px">step 1</text>
  </g>
  <g v-click>
    <g class="dg-node">
      <rect x="72" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/><rect x="144" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/><rect x="216" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/><rect x="288" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/><rect x="360" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/><rect x="432" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/><rect x="504" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/><rect x="576" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/><rect x="648" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-navy)"/>
    </g>
    <g style="font-size:13px" text-anchor="middle">
      <text x="103" y="77">step 2</text><text x="175" y="77">step 3</text><text x="247" y="77">step 4</text><text x="319" y="77">step 5</text><text x="391" y="77">step 6</text><text x="463" y="77">step 7</text><text x="535" y="77">step 8</text><text x="607" y="77">step 9</text><text x="679" y="77">step 10</text>
    </g>
    <g :class="$clicks > 2 ? 'dg-dim' : ''">
      <text x="0" y="176" style="font-size:26px;font-weight:700">95% × 95% × … ≈ 60%</text>
      <text x="0" y="200" class="dg-note" style="font-size:14px">end to end</text>
    </g>
  </g>
  <g v-click>
    <rect x="72" y="40" width="62" height="62" rx="3" style="fill:var(--dm-purple)"/>
    <text x="103" y="77" text-anchor="middle" style="font-size:13px;fill:#fff">step 2</text>
    <path d="M103 102 V132 H797 V108" class="dg-line" style="stroke:#fc6b51;stroke-width:2" marker-end="url(#arr-35)"/>
    <g class="dg-danger"><g class="dg-node"><rect x="734" y="40" width="126" height="62" rx="3"/></g></g>
    <text x="797" y="77" text-anchor="middle" style="font-size:14px;font-weight:700;fill:var(--dm-coral)">wrong answer</text>
    <text x="430" y="242" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">Somewhere early. Where?</text>
  </g>
</svg>
