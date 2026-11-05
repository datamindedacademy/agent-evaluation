---
layout: default
outline: 55
tag: 'Judging: code, LLM or human'
atlas: true
---

# Some answers only the asker can <span class="dm-accent">grade</span>

<!--
Back to Atlas. The agent answers with one 2024 recipe and says no others exist. Who can say if that's right?

[click] Not us, we don't know the lab's papers.

[click] Not an LLM judge: it can't see a paper the agent never found.

[click] Not the benchmark: it never had this question.

[click] The researcher who asked can, because she co-wrote the 2023 paper. So her verdict, "misses the 2023 paper", is worth more than anything we can write ourselves. Each one is a ground-truth example for the test set.
-->

<div class="grid grid-cols-2 gap-10 mt-6">
  <div>
    <div class="dg-cap-h">IS THIS ANSWER RIGHT?</div>
    <div class="mt-2 p-4" style="border: 1.2px solid var(--dm-purple); border-radius: 3px; font-size: 0.95rem; line-height: 1.5">
      Our 2024 paper grows HfO₂ from TEMAH and H₂O at 250 °C, about 1 Å per cycle. No other recipes appear in the 2023–2025 papers.
      <div class="mt-3" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; color: var(--dm-purple)">publications#2024-117</div>
    </div>
  </div>
  <div>
    <div class="dg-cap-h">WHO CAN TELL?</div>
    <div class="mt-2" style="font-size: 1.05rem">
      <div v-click class="py-2 flex gap-3" style="border-top: 1px solid var(--dm-gray)"><span style="color: var(--dm-coral); font-weight: 700">✗</span>The engineers</div>
      <div v-click class="py-2 flex gap-3" style="border-top: 1px solid var(--dm-gray)"><span style="color: var(--dm-coral); font-weight: 700">✗</span>An LLM judge</div>
      <div v-click class="py-2 flex gap-3" style="border-top: 1px solid var(--dm-gray)"><span style="color: var(--dm-coral); font-weight: 700">✗</span>The synthetic benchmark</div>
      <div v-click class="py-2 flex gap-3" style="border-top: 1px solid var(--dm-gray); border-bottom: 1px solid var(--dm-gray); font-weight: 700"><span style="color: var(--dm-green); font-weight: 700">✓</span><span>The researcher who asked<div class="mt-1" style="font-weight: 400; font-size: 0.95rem; color: var(--dm-muted)">“Misses the 2023 paper”</div></span></div>
    </div>
  </div>
</div>

<style>
.dg-cap-h { font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
