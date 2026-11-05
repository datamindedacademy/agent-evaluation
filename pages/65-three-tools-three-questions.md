---
layout: default
outline: 65
tag: What's underneath, and the tools
---

# Three tools, three questions

<!--
You've now met all three, so this is a recap, side by side. Three tools, three questions, and each sits at a different part of our picture.

[click] Phoenix asks "what happened?": the trace, step by step. Use it to understand a failure.

[click] DeepEval asks "how good was the output?": a test case and a metric, run like pytest. Use it to gate changes.

[click] Harbor asks "did it finish the job?": a task and a verifier, which is what our coding benchmark ran on. Use it for agents that act, like the analyst agent.

[click] Braintrust, LangSmith and Langfuse do similar jobs. Pick one fast, and invest in the tasks and graders.
-->

<div class="grid grid-cols-3 gap-6 mt-6">
  <div v-click class="p-4 rounded-xl" style="background: var(--dm-card)">
    <div class="text-xl font-bold" style="color: var(--dm-purple)">What happened?</div>
    <div class="mt-4 font-mono font-bold flex items-center gap-2"><img src="/tools/phoenix.svg" alt="" style="height:1.5rem" /> Phoenix</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">trace</div>
    <div class="text-sm mt-4">Use it to: understand a failure</div>
  </div>
  <div v-click class="p-4 rounded-xl" style="background: var(--dm-card)">
    <div class="text-xl font-bold" style="color: var(--dm-purple)">How good was the output?</div>
    <div class="mt-4 font-mono font-bold flex items-center gap-2"><img src="/tools/deepeval.svg" alt="DeepEval" style="height:1.3rem" /></div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">test case + metric</div>
    <div class="text-sm mt-4">Use it to: gate changes in CI</div>
  </div>
  <div v-click class="p-4 rounded-xl" style="background: var(--dm-card)">
    <div class="text-xl font-bold" style="color: var(--dm-purple)">Did it finish the job?</div>
    <div class="mt-4 font-mono font-bold flex items-center gap-2"><img src="/tools/harbor-logo.png" alt="" style="height:1.5rem" /> Harbor</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">task + verifier</div>
    <div class="text-sm mt-4">Use it to: grade agents that act</div>
    <div class="mt-3 flex items-center gap-1 text-xs" style="color: var(--dm-muted)"><span class="i-ph-terminal-window-bold text-base" /> ANALYST AGENT</div>
  </div>
</div>

<div v-click class="mt-8 text-center text-sm" style="color: var(--dm-muted)">Also: Braintrust, LangSmith, Langfuse</div>
