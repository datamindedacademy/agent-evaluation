---
layout: default
outline: 56
tag: 'Judging: code, LLM or human'
atlas: true
---

# Humans disagree too, and that sets the <span class="dm-accent">bar</span>

<!--
Humans are not a perfect answer key either. You met these two in the test set section: same answer, a tick from the process engineer and a cross from the materials scientist.

[click] There, the lesson was to fix the task. For judging it means: record the task next to each verdict, and score per task.

[click] And measure how often two reviewers agree. If they disagree a lot even on the same task, the criterion is unclear, and that is a bug in the rubric, not in the reviewers. Their agreement is also the best you can expect from your LLM judge. So now we can grade a run. Back to the third question: is the new version better?
-->

<svg class="dg" viewBox="0 0 860 250">
  <g class="dg-dim">
    <text x="20" y="18" class="dg-note">Same answer, two researchers</text>
    <text x="20" y="42" style="font-size:16px">“Compare the HfO₂ ALD recipes in our 2023–2025 papers”</text>
    <text x="500" y="42" class="dg-note">→ answer cites the 2024 paper only</text>
    <path d="M20 80 H420 M450 80 H850" class="dg-line"/>
    <text x="20" y="102" class="dg-cap">PROCESS ENGINEER</text>
    <text x="450" y="102" class="dg-cap">MATERIALS SCIENTIST</text>
    <text x="20" y="136" style="font-size:22px;font-weight:700;fill:var(--dm-green)">✓ Good</text>
    <text x="450" y="136" style="font-size:22px;font-weight:700;fill:var(--dm-coral)">✗ Not good</text>
    <text x="20" y="170" style="font-size:16px">“I just need the recipe we run today.”</text>
    <text x="450" y="170" style="font-size:16px">“Misses the 2023 paper.”</text>
  </g>
  <g v-click>
    <text x="20" y="214" class="dg-cap">TASK</text>
    <text x="64" y="214" style="font-size:15px;font-weight:700;fill:var(--dm-purple)">Find the current recipe</text>
    <text x="450" y="214" class="dg-cap">TASK</text>
    <text x="494" y="214" style="font-size:15px;font-weight:700;fill:var(--dm-purple)">Compare across papers</text>
  </g>
</svg>

<div v-click class="mt-2">
<DmBanner tone="authentic">Agreement between reviewers = ceiling for the judge</DmBanner>
</div>
