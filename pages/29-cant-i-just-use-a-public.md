---
layout: default
outline: 29
tag: Designing the test set
agent: coding
---

# A leaderboard measures <span class="dm-accent">someone else's job</span>

<!--
Can't I just use a public benchmark? A public benchmark is a handful of dots too, on someone else's map. At Dataminded we tried exactly that, with the setup you just saw.

[click] We started with LiveCodeBench: 82 coding problems published after February 2025, newer than the training data, so they are unlikely to be memorised. Gemma4 31B came within 10 points of an older GPT-5. Promising. But in daily use it kept writing broken code and making things up.

[click] So what does that benchmark measure? Algorithm puzzles, solved from scratch. Our work is changing an existing codebase that leans on Terraform providers and libraries. Aider's Polyglot starts from a stub of existing code, which is closer, but the interface is still fixed for you. So we needed tasks from our own work, built the way this section showed, and a tool to run them.
-->

<div class="grid grid-cols-2 gap-8 mt-2">
  <div v-click :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <div class="p-4 rounded-xl" style="background: var(--dm-surface)">
      <div class="dg-cap-html">LIVECODEBENCH</div>
      <div class="mt-1">82 problems, after Feb 2025</div>
      <div class="mt-1 font-bold">Gemma4 31B: within 10 points of an older GPT-5</div>
    </div>
    <div class="mt-3 text-sm font-bold" style="color: var(--dm-coral)">In daily use: broken code, made-up things</div>
  </div>
  <div v-click :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <div class="flex items-center gap-4">
      <div class="flex-1 p-3 rounded-xl" style="background: var(--dm-surface)"><span class="dg-cap-html">MEASURES</span><br>Puzzles from scratch</div>
      <div class="text-3xl font-bold" style="color: var(--dm-coral)">≠</div>
      <div class="flex-1 p-3 rounded-xl" style="background: var(--dm-surface)"><span class="dg-cap-html">OUR WORK</span><br>Change existing code, use libraries</div>
    </div>
    <div class="mt-3 text-sm" style="color: var(--dm-muted)">Polyglot: closer, still a fixed interface</div>
  </div>
</div>

<style>
.dg-cap-html { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
