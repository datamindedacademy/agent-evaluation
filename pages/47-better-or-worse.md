---
layout: default
outline: 47
tag: 'Better or worse?'
clicks: 2
---

# Better or worse?

<!--
The last question of the loop, and the one you'll ask most often. Every change asks it: a fix like our "compare papers" skill, or a new feature, a new tool, a new model. It's the two questions from the start: did it get better where I aimed, and does everything that worked still work? In the first hour we said: hold still what you can, repeat what you can't, record everything. Now we do it for real.

[click] The goal: ship a change only when both answers are yes, better where you aimed and nothing else broke. Better on the 2023-paper question, and still right on every question users were already happy with.

[click] And the trade-off. A sure answer needs frozen copies of the world and more runs per question, and those cost time and money. Skip them and noise passes for a fix. First, what happened when we checked our own fix.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><EvalLoop uid="44" compact current="better" fix /></div>
<div v-click="1" style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Better where you aimed, and nothing else broke.</p>
</div>
<div v-click="2" style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Freezing and repeating cost money; skip them and noise looks like a fix.</p>
</div>
