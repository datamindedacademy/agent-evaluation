---
layout: default
outline: 8
tag: Why agents are hard to evaluate
clicks: 5
---

# Five words we'll use all day

<!--
Five words for the rest of the day, and each one is a piece of this picture.

[click] A task is one test: an input plus what success looks like. Compare the HfO₂ recipes in the lab's 2023 to 2025 papers, and success means the answer includes the 2023 paper, the one the researcher said was missing.

[click] A trial is one run of the whole picture on that task. Agents vary, so you run the same task several times, and each run is a trial.

[click] A transcript is the full record of a trial: every message, every tool call, every result. For Atlas: the calls to `search_source` and `query_source`, what came back, and the answer. You'll also hear it called a trace; we'll open one after the break.

[click] The outcome is what's left in the environment at the end. An agent that pays refunds can end its transcript with "Done, I've refunded you 40 euros"; the outcome is whether the payments table has that refund, or not. What the agent says is in the transcript; what it left behind is the outcome. Atlas only reads, so for Atlas the answer is all there is to check.

[click] A grader checks the transcript or the outcome against what success looks like. Here a simple check: is the 2023 paper among the sources in the answer? A task can have several graders, one per thing you care about.
-->

<svg class="dg mt-2" viewBox="0 0 860 340" style="max-height: 25rem">
  <g transform="translate(45 40)">
    <rect v-if="$clicks >= 2" x="-16" y="-16" width="802" height="286" rx="6" style="fill:none;stroke:var(--dm-purple);stroke-width:1.4;stroke-dasharray:6 5"/>
    <text v-if="$clicks >= 2" x="-16" y="-26" class="dg-cap" style="font-size:12px;fill:var(--dm-purple)">TRIAL · one run of all of it · run it ×3</text>
    <SystemPicture grey :hi="$clicks >= 4 ? ['outcome'] : []" />
    <g v-if="$clicks >= 1">
      <text x="0" y="134" class="dg-cap" style="font-size:12px;fill:var(--dm-purple)">TASK</text>
      <text x="0" y="154" style="font-size:13px">Compare the HfO₂ recipes,</text>
      <text x="0" y="171" style="font-size:13px">2023–2025</text>
      <text x="0" y="191" style="font-size:13px;font-weight:700">Success: 2023 paper in it</text>
    </g>
    <g v-if="$clicks >= 3">
      <text x="436" y="10" class="dg-cap" style="font-size:12px;fill:var(--dm-purple)">TRANSCRIPT</text>
      <text x="436" y="28" style="font-size:12px;font-family:ui-monospace,Menlo,monospace">search_source · query_source · answer</text>
    </g>
    <g v-if="$clicks >= 4">
      <text x="560" y="134" style="font-size:13px">what's left at the end</text>
      <text x="560" y="154" class="dg-note" style="font-size:13px">e.g. payments: refund row?</text>
      <text x="560" y="174" style="font-size:13px;font-weight:700;fill:var(--dm-green)">✓ row</text>
      <text x="620" y="174" style="font-size:13px;font-weight:700;fill:var(--dm-coral)">✗ no row</text>
    </g>
    <g v-if="$clicks >= 5">
      <rect x="560" y="200" width="210" height="55" rx="3" style="fill:var(--dm-card);stroke:var(--dm-purple);stroke-width:2.2"/>
      <text x="574" y="222" class="dg-cap" style="font-size:12px;fill:var(--dm-purple)">GRADER</text>
      <text x="574" y="243" style="font-size:13px">☐ 2023 paper cited?</text>
    </g>
  </g>
</svg>
