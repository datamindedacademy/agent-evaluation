---
layout: default
outline: 37
tag: 'Why?'
clicks: 2
---

# Why did it fail?

<!--
Welcome back. Before the break, "was she unlucky?" became a count, and the count said broken. Now the next station on the loop: why did it miss the 2023 paper?

[click] The goal: get from a bad answer to the step that caused it. Not "the agent is bad", but "this call, with these inputs, went wrong".

[click] And the trade-off. Reading a run step by step finds anything, but a person reads a few dozen runs [speaker: how many runs a person can read by hand, and how many runs a day arrive at about 6,000 users], not what 6,000 users ask. Small checks in code, we'll call them detectors, scan every run, but they only find what you thought to look for. So we do both, in that order: first we learn to read one run, then we turn what we found into checks. First: why a wrong answer on its own doesn't tell you where it broke.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><EvalLoop uid="34" compact current="why" /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">From a bad answer to the step behind it.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Reading finds anything but doesn't scale; detectors find only the expected.</p>
</div>
