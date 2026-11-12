---
layout: default
tag: 'Does it work? · the test set'
outline: 18
---

# Does it work? The test set

<!--
First station on the loop: does it work, or was she just unlucky? To answer that we need two things: something to test the agent on, and someone to decide whether an answer is right. This part is the first one, the test set.

[click] The goal: a small set of tasks that looks like what users really ask, each with a clear answer.

[click] And the trade-off. Tasks you write yourself are cheap, but they sit where you already know the answer. Tasks from users hit the target, but they cost expert time, because only an expert knows what a right answer is. So first: what is a test set, really?
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><EvalLoop uid="14" compact current="broken" part="test" /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">A few tasks like users' questions, with clear answers.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Your tasks: cheap, off target. Users' tasks: on target, need experts.</p>
</div>
