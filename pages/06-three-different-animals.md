---
layout: default
outline: 6
tag: Why agents are hard to evaluate
---

# Not a unit test, not an ML eval

<!--
You already test software, and some of you have evaluated ML models. Surely this is the same thing? It isn't. Three differences.

[click] A unit test is a vending machine. Press B4, chips come out, every time. Same input, same output, one expected value.

[click] A classic ML eval is the same deal at scale: a fixed set of examples, one label each, one prediction each. Run it twice, same score.

[click] An agent is a taxi ride. Nobody checks the route, they check where you got dropped off, and you may take a different route each time. So the "label" isn't a value, it's what the world looks like at the end, and the route varies because the agent decides each step itself. That's why the tools you know don't fit. So let's draw what an agent actually is.
-->

<div class="flex gap-4 mt-8 items-start" style="transition: opacity 0.3s">
  <div v-click class="w-56 pt-[5.5rem]">
    <div class="h-20 flex items-center font-bold" style="color: var(--dm-navy)">Same input, same output?</div>
    <div class="h-20 flex items-center font-bold" style="color: var(--dm-navy)">What's the label?</div>
  </div>
  <div v-after class="flex-1"><div :class="$clicks > 1 ? 'dg-dim' : ''" class="text-center" style="transition: opacity 0.3s">
    <div class="h-[5.5rem]"><div class="i-ph-storefront-bold text-4xl mx-auto" style="color: var(--dm-muted)" /><div class="dg-cap-h mt-1">UNIT TEST</div></div>
    <div class="h-20 flex items-center justify-center">Yes</div>
    <div class="h-20 flex items-center justify-center">One expected value</div>
  </div></div>
  <div v-click class="flex-1"><div :class="$clicks > 2 ? 'dg-dim' : ''" class="text-center" style="transition: opacity 0.3s">
    <div class="h-[5.5rem]"><div class="i-ph-table-bold text-4xl mx-auto" style="color: var(--dm-muted)" /><div class="dg-cap-h mt-1">ML EVAL</div></div>
    <div class="h-20 flex items-center justify-center">Yes</div>
    <div class="h-20 flex items-center justify-center">One label per example</div>
  </div></div>
  <div v-click class="flex-1"><div class="text-center font-bold" style="color: var(--dm-purple)">
    <div class="h-[5.5rem]"><div class="i-ph-taxi-bold text-4xl mx-auto" /><div class="dg-cap-h mt-1">AGENT EVAL</div></div>
    <div class="h-20 flex items-center justify-center">Not always</div>
    <div class="h-20 flex items-center justify-center">The end state of the world</div>
  </div></div>
</div>

<style>
.dg-cap-h { font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; }
</style>
