---
layout: default
outline: 4
tag: 'The question'
clicks: 5
---

# Without measuring, you can't answer any of these

<!--
Something broke, or you want more: that's how every change starts. And whatever the change, you end up asking the same questions, in the same order.

[click] Does it work?

[click] If not, why not?

[click] Then you fix it.

[click] And after the fix: is it better or worse, where you aimed and everywhere else? Then the next bug report or the next feature comes in, and you go round again.

[click] Now the point of this slide. You can't answer a single one of these questions by trying the agent a few times. Every answer on this loop is a measurement. That's the design principle of everything that follows: before you change the agent, make sure you can measure it. From now on this loop sits in the corner of the slides, so you can see which question we're answering.
-->

<div class="ml4-stage">
  <div class="ml4-loop" :class="{ 'ml4-small': $clicks >= 5 }">
    <EvalLoop uid="04" :step="$clicks" ramp-start />
  </div>
  <div v-click="5" class="ml4-line">
    <span class="i-ph-ruler-bold ml4-ic" />
    <span>Every answer here is a measurement.</span>
  </div>
</div>

<style>
.ml4-stage { position: relative; height: 22.5rem; margin-top: 0.6rem; }
.ml4-loop { position: absolute; right: 2%; top: 0; width: 76%; transform-origin: 100% 0; transition: transform 0.6s ease; }
.ml4-loop.ml4-small { transform: scale(0.5); }
.ml4-line { position: absolute; left: 0; top: 55%; transform: translateY(-50%); max-width: 60%; display: flex; align-items: center; gap: 1.1rem; color: var(--dm-purple); font-size: 2.4rem; font-weight: 700; line-height: 1.2; }
.ml4-ic { flex: none; font-size: 3rem; }
</style>
