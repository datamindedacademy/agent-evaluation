---
layout: default
outline: 61
tag: What's underneath, and the tools
atlas: true
---

# The agent is code. The sources are data.

<!--
The agent is code: system prompt, model, tools, skills. It lives in the repo, so every run can record the commit.

[click] The sources are different. They are data, and data changes every day, and git doesn't cover it. So you take a snapshot, a dated copy that stays still, like photographing the pantry before you test the recipe.

[click] Now an answer is a function of three things: the question, the agent at a commit, and the sources at a snapshot.

[click] Rerun the old agent and the new one on the same snapshot. The old one misses the 2023 paper, the new one finds it. Only the agent differed, so the fix worked. That answers the question from the last slide.
-->

<div class="grid grid-cols-2 gap-8 mt-6">
  <div class="p-4 rounded-xl" style="border: 1.2px solid var(--dm-purple)">
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">AGENT</div>
    <div class="font-bold mt-1">code, in the repo</div>
    <div class="mt-2 inline-block px-2 py-1 rounded text-sm font-mono" style="background: var(--dm-surface); color: var(--dm-purple)">git a3f9c21</div>
  </div>
  <div v-click class="p-4 rounded-xl" style="border: 1.2px solid var(--dm-purple)">
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">SOURCES</div>
    <div class="font-bold mt-1">data, changes daily</div>
    <div class="mt-2 inline-block px-2 py-1 rounded text-sm font-mono" style="background: var(--dm-surface); color: var(--dm-purple)">snapshot-20260910</div>
  </div>
</div>

<div v-click class="mt-8 text-center font-mono" style="font-size: 1.15rem">
answer = f(question, <span style="color: var(--dm-purple)">agent@a3f9c21</span>, <span style="color: var(--dm-purple)">sources@snapshot-20260910</span>)
</div>

<div v-click class="mt-8">
  <div class="grid grid-cols-2 gap-8 text-center text-xl font-bold">
    <div>Old agent <span style="color: var(--dm-coral)">✗</span></div>
    <div>New agent <span style="color: var(--dm-green)">✓</span></div>
  </div>
  <div class="text-center mt-3" style="color: var(--dm-muted)">Same snapshot. <span v-mark.underline.purple="3">Only the agent changed.</span></div>
</div>
