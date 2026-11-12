---
layout: default
tag: 'Does it work? · the grader'
outline: 26
clicks: 2
---

# The grader

<!--
We have the tasks, each with an answer key. Now the second half of the first question: who decides that an answer is right? Remember the teacher with 6,000 essays and no marking day: we can't read every answer, and certainly not again after every change.

[click] The goal: a verdict on every run, without a person reading each one.

[click] And the trade-off. The cheaper the grader, the narrower what it can judge. A few lines of code are free and give the same verdict every time, but they only check what you can write down. Flexible graders cost more, and they have to be checked themselves. So first: who could grade her answer at all?
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><EvalLoop uid="23" compact current="broken" part="grader" /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">A verdict on every run, no person reading it.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Cheap graders judge narrowly; flexible ones cost more and need checking.</p>
</div>
