---
layout: default
outline: 23
tag: Designing the test set
atlas: true
---

# If two experts disagree, <span class="dm-accent">the task is broken</span>

<!--
You saw that users aren't one crowd. Here is what that does to a single task. A task is only useful if everyone agrees what passing means. Remember this one.

[click] The same answer got a tick from a process engineer, who just needed today's recipe, and a cross from a materials scientist, who wanted a comparison across papers. They weren't disagreeing about the answer, they were answering different questions. The task didn't say which. So the test is: give the task to two experts, separately. If they reach the same verdict, it's clear. If not, fix the task, not the agent. It's an exam question two teachers would mark differently.

[click] And if an agent scores 0% over many trials, check the task first. Anthropic found Terminal-Bench tasks that needed a file path the task never gave, so the agent failed through no fault of its own. A broken task looks exactly like a weak agent.
-->

<div v-click :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
  <div class="text-sm" style="color: var(--dm-muted)">Same answer, two researchers</div>
  <div class="mt-1">“Compare the HfO₂ ALD recipes in our 2023–2025 papers” <span style="color: var(--dm-muted)">→ answer cites the 2024 paper only</span></div>
  <div class="grid grid-cols-2 gap-8 mt-4">
    <div class="p-3 rounded-xl" style="background: var(--dm-surface)">
      <div class="text-sm" style="color: var(--dm-muted)">Process engineer</div>
      <div class="font-bold" style="color: var(--dm-green)">✓ Good</div>
      <div class="text-sm">“I just need the recipe we run today.”</div>
    </div>
    <div class="p-3 rounded-xl" style="background: var(--dm-surface)">
      <div class="text-sm" style="color: var(--dm-muted)">Materials scientist</div>
      <div class="font-bold" style="color: var(--dm-coral)">✗ Not good</div>
      <div class="text-sm">“Misses the 2023 paper.”</div>
    </div>
  </div>
  <div class="mt-3 text-center font-bold">Same verdict, on their own? <span style="color: var(--dm-coral)">✗</span></div>
</div>

<div v-click class="mt-8 pt-6 flex items-center gap-6" style="border-top: 1px solid var(--dm-lilac)">
  <div class="flex gap-1.5">
    <div v-for="i in 10" :key="i" class="w-9 h-9 rounded flex items-center justify-center text-white font-bold" style="background: var(--dm-coral)">✗</div>
  </div>
  <div><span class="font-bold text-lg">0 / 10 trials</span><br><span class="text-base" style="color: var(--dm-muted)">0% over many trials = check the task first</span></div>
</div>
