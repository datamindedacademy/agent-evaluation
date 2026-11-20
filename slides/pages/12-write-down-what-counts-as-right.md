---
layout: default
outline: 12
tag: 'One run'
loop: broken
clicks: 3
---

# Write down what counts as right

<!--
So you ask the expert once, before, and write it down. That's a **reference**: what counts as right for this input.

[click] It holds the must-haves, what any right answer contains, written clearly enough that two experts give the same pass or fail on the same run.

[click] Beyond the must-haves, experts will differ: one wants the job id, another the affected tables. That's not a flaw in the reference; different users want different things, and that's fine.

[click] An input plus its reference is a **task**, the unit of everything that follows. Tools use other names: Phoenix and DeepEval say "expected output", DeepEval calls a stored case a "golden", Anthropic says "reference solution". And careful with Phoenix: there, "task" means the change you're testing.

Sources: Phoenix datasets quickstart, https://arize.com/docs/phoenix/datasets-and-experiments/quickstart-datasets ("test cases, with inputs and expected outputs"; "Task: the change you want to test"). DeepEval test cases, https://deepeval.com/docs/evaluation-test-cases, and datasets, https://deepeval.com/docs/evaluation-datasets ("A golden is a precursor to a test case"). Anthropic, Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ("a reference solution: a known working output that passes all graders"; "experts may disagree on whether a synthesis is comprehensive").
-->

<div class="grid gap-12 mt-10" style="grid-template-columns: 29rem 1fr">
  <div>
    <div class="px-6 py-5 rounded-xl" style="background: #fff; border: 2px solid var(--dm-purple)">
      <div class="cap12">REFERENCE</div>
      <div class="font-bold mt-1" style="font-size: 1.3rem; color: var(--dm-navy)">what counts as right for this input</div>
      <div v-click="1" class="cap12 mt-4">MUST HAVE</div>
      <div class="flex flex-col gap-3 mt-2">
        <div v-for="w in ['85%', '70%', '78%']" :key="w" class="rounded-full" :style="{ width: w, height: '0.7rem', background: '#e2e1ea' }" />
      </div>
    </div>
    <div v-click="2" class="mt-4 px-6 py-4 rounded-xl" style="border: 1.5px dashed #b9b8c9">
      <div class="font-bold" style="color: var(--dm-muted)">beyond: varies by user</div>
      <div class="flex gap-3 mt-2">
        <div class="rounded-full" style="width: 30%; height: 0.6rem; background: #ecebf1" />
        <div class="rounded-full" style="width: 40%; height: 0.6rem; background: #ecebf1" />
      </div>
    </div>
  </div>
  <div>
    <div v-click="1" class="flex flex-col gap-3" :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s">
      <div v-for="i in 2" :key="i" class="flex items-center gap-4 px-4 py-3 rounded-lg" style="background: var(--dm-surface); width: 17rem">
        <svg viewBox="-14 -18 28 34" style="width: 1.9rem; flex: none"><g fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
        <span style="color: var(--dm-muted); font-size: 1.1rem">Expert</span>
        <span class="font-bold inline-flex items-center gap-1" style="color: var(--dm-purple); font-size: 1.25rem"><span class="i-ph-check-bold" />pass</span>
      </div>
    </div>
    <div v-click="3" class="flex items-center gap-3 mt-12" style="font-size: 1.5rem; color: var(--dm-navy)">
      <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">input</span>
      <span style="color: var(--dm-muted)">+</span>
      <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">reference</span>
      <span style="color: var(--dm-muted)">=</span>
      <span class="font-bold" style="color: var(--dm-purple)">task</span>
    </div>
  </div>
</div>

<style>
.cap12 { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 0.75rem; letter-spacing: 0.08em; color: var(--dm-purple); }
</style>
