---
layout: default
outline: 43
tag: The typical mistakes, in traces
---

# Two more <span class="dm-accent">you will meet</span>

<!--
Two more show up often enough to know by name.

[click] A premature "done": the agent stops early, or checks its work against its own misreading. In MAST, premature termination is 6.2% of traces and no or incomplete verification 8.2%. In the trace: no real test ran before the final answer.

[click] Ignoring a tool error: a span returns an error or an empty result and the next call carries on as if nothing happened. The mistake stays hidden until it is too late to recover. In the trace: an error span, then business as usual.
-->

<div class="mt-14 grid gap-14">
  <div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''" class="grid items-center gap-x-10" style="grid-template-columns: 22rem 1fr; transition: opacity 0.3s">
    <div class="text-4xl font-bold" style="color: var(--dm-purple)">PREMATURE DONE</div>
    <div class="text-3xl">no real check ran</div>
  </div></div>
  <div v-click><div class="grid items-center gap-x-10" style="grid-template-columns: 22rem 1fr">
    <div class="text-4xl font-bold" style="color: var(--dm-purple)">IGNORED ERROR</div>
    <div class="text-3xl">error span, then business as usual</div>
  </div></div>
</div>
