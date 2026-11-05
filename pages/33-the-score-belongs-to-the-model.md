---
layout: default
outline: 33
tag: Designing the test set
agent: coding
---

# The score belongs to the model and its harness

<!--
Remember the setup: the model works inside a harness, here opencode, the same word from Foundations. The harness gets scored too.

[click] Same model, Gemma4 31B, on Polyglot. Our first deployment had a bug on the server: the part that reads the model's tool calls was broken. Once it was fixed, the score went up about 9%. The model never changed.

[click] Then we tuned the harness for every model: an AGENTS.md, a file of instructions the agent reads first, with our rules, like verify your code before you finish, keep the existing interface, and look APIs up instead of inventing them, plus a tool that fetches up-to-date library documentation, Context7. Some models gained up to 24 points, others only 4. On tiny models like Qwen3.5 9B the extra instructions seemed to distract more than help.

[click] So a score belongs to the model and its harness together. So write the harness and the server setup down next to every score. And when you switch models, don't assume the old prompts carry over: tune again, and re-run. Now we have tasks, an answer key and a way to run them. But when an agent fails one of them, what does that look like inside the transcript? After the break, we'll read some.
-->

<div v-click class="mt-4"><div :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
  <div class="flex items-center justify-center gap-6">
    <div class="flex items-center gap-3 px-5 py-3 rounded-lg" style="background: var(--dm-navy); color: #fff">
      <div class="i-ph-code-bold text-2xl" />
      <div class="font-bold">Gemma4 31B</div>
    </div>
    <div class="px-4 py-2 rounded-lg" style="background: var(--dm-surface); color: var(--dm-muted)">parser broken</div>
    <div class="i-ph-arrow-right-bold text-2xl" />
    <div class="px-4 py-2 rounded-lg font-bold" style="border: 1.2px solid var(--dm-purple); color: var(--dm-purple)">parser fixed: about 9% higher</div>
  </div>
  <div class="text-center mt-2" style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">SAME MODEL</div>
</div></div>

<div v-click class="mt-8"><div :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
  <div class="flex items-center justify-center gap-4">
    <div class="px-3 py-1 rounded" style="background: var(--dm-surface); color: var(--dm-muted)">before</div>
    <div class="i-ph-arrow-right-bold text-xl" />
    <div class="px-3 py-1 rounded font-mono text-sm" style="border: 1.2px solid var(--dm-purple); color: var(--dm-purple)">AGENTS.md + Context7</div>
    <div class="i-ph-arrow-right-bold text-xl" />
    <div class="px-3 py-1 rounded" style="background: var(--dm-surface); color: var(--dm-muted)">after</div>
  </div>
  <div class="grid grid-cols-3 gap-8 text-center mt-4 font-bold">
    <div style="color: var(--dm-purple)">some models: up to +24 points</div>
    <div style="color: var(--dm-purple)">others: +4 points</div>
    <div style="color: var(--dm-coral)">Qwen3.5 9B: distracted</div>
  </div>
</div></div>

<div v-click class="mt-10 text-center font-mono" style="font-size: 1.6rem">
score = f(<span style="color: var(--dm-purple)">model</span>, <span style="color: var(--dm-purple)">harness</span>)
</div>
