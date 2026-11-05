---
layout: default
outline: 40
tag: The typical mistakes, in traces
---

# Mistake 2: the agent <span class="dm-accent">forgets where it is going</span>

<!--
Ever followed a recipe, lost your place, and added the salt twice? Long tasks do that to agents.

[click] Remember the ten steps from the first section, 95% each and about 60% at the end: one early slip carries all the way, and that is why long runs fail more. A study of multi-agent systems, MAST, read over 1,600 traces and found step repetition and not knowing when to stop among the most common modes, 15.7% and 12.4% of traces. They are multi-agent systems, but the shape is the same for one agent. [verify against the paper's table]

[click] In the trace you see the same call with the same arguments again and again, a step count far above normal for that kind of task, or a final answer to a different question than the one asked.

[click] To catch it: hash each tool call with its arguments and flag repeats, and flag runs whose step count is far above the median for that kind of task. The fix, a step limit and a notes file the agent re-reads, belongs to the agent. The test is what tells you it's needed.
-->

<div class="dg-capx" style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple); margin-top: 0.4rem">LOST IN A LONG TASK</div>

<div v-click class="mt-8">
  <svg class="dg" viewBox="0 0 860 90" style="max-height: 6rem">
    <g class="dg-block">
      <circle cx="75" cy="30" r="22" style="opacity:1"/>
      <circle cx="145" cy="30" r="22" style="opacity:0.95"/>
      <circle cx="215" cy="30" r="22" style="opacity:0.9"/>
      <circle cx="285" cy="30" r="22" style="opacity:0.85"/>
      <circle cx="355" cy="30" r="22" style="opacity:0.8"/>
      <circle cx="425" cy="30" r="22" style="opacity:0.75"/>
      <circle cx="495" cy="30" r="22" style="opacity:0.7"/>
      <circle cx="565" cy="30" r="22" style="opacity:0.65"/>
      <circle cx="635" cy="30" r="22" style="opacity:0.6"/>
      <circle cx="705" cy="30" r="22" style="opacity:0.55"/>
    </g>
    <text x="40" y="82" class="dg-cap">STEP 1</text>
    <text x="670" y="82" class="dg-cap">STEP 10</text>
  </svg>
  <div class="text-center font-bold mt-2" style="font-size: 1.2rem">95% each → about <span v-mark.underline.purple="1">60%</span> at the end</div>
</div>

<div v-click class="mt-5 p-5 rounded-xl grid items-center gap-x-6 gap-y-5" style="background: var(--dm-surface); grid-template-columns: 9rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">IN THE TRACE</div>
  <div style="font-size: 1.05rem">same call, same arguments · step count far above median · answers a different question</div>
</div>
<div v-click class="mt-3 p-5 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">CATCH IT WITH</div>
  <div style="font-size: 1.05rem">repeated-call hash · step-count outlier</div>
</div>
