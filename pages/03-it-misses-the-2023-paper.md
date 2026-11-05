---
layout: default
outline: 3
tag: Intro
atlas: true
---

# "It misses the 2023 paper"

<!--
Now one answer it gave, and this really happened. A researcher asks Atlas to compare the HfO₂ ALD recipes in the lab's 2023 to 2025 papers.

[click] It answers with one recipe, from a 2024 paper, and says no others exist. It sounds sure of itself.

[click] The researcher co-wrote the 2023 paper, so she knows better. Her feedback: "Misses the 2023 paper". Nobody on the engineering team could have spotted that. We don't know the lab's papers.

[click] So now the team has three questions. Is it really broken, or was she unlucky?

[click] If it's broken, why?

[click] And once we change something, is the new version better or worse? This module is how you answer those three.
-->

<Chat class="mt-4">
  <div class="flex justify-end items-end gap-3">
    <div class="px-3 py-2 text-sm" style="background:#fff;border:1px solid var(--dm-card-border);border-radius:14px 14px 4px 14px">
      <div class="dg-cap-s">RESEARCHER</div>
      Compare the HfO₂ ALD recipes in our 2023–2025 papers
    </div>
    <div class="i-ph-user-bold text-3xl" style="color:var(--dm-navy)" />
  </div>
  <ChatMsg v-click from="bot" name="Atlas">One recipe, from a 2024 paper. No others exist.</ChatMsg>
  <div v-click class="flex justify-end items-end gap-3">
    <div class="px-3 py-2 text-sm" style="background:#fff;border:2px solid var(--dm-coral);border-radius:14px 14px 4px 14px">
      <div class="dg-cap-s">RESEARCHER</div>
      <span style="color:var(--dm-coral);font-weight:700">✗</span> Misses the 2023 paper
    </div>
    <div class="i-ph-user-bold text-3xl" style="color:var(--dm-navy)" />
  </div>
</Chat>

<div class="grid grid-cols-3 gap-4 mt-8">
  <div v-click class="q"><span class="n">1</span>Is it really broken?</div>
  <div v-click class="q"><span class="n">2</span>Why?</div>
  <div v-click class="q"><span class="n">3</span>Is the new version better or worse?</div>
</div>

<style>
.dg-cap-s { font-family: ui-monospace, Menlo, monospace; font-size: 0.55rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.q { background: var(--dm-surface); border-radius: 8px; padding: 0.7rem 0.9rem; font-weight: 700; font-size: 0.95rem; display:flex; gap:0.6rem; align-items:center }
.q .n { color: var(--dm-purple); font-family: ui-monospace, Menlo, monospace }
</style>
