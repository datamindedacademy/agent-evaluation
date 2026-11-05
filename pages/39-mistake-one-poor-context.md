---
layout: default
outline: 39
tag: The typical mistakes, in traces
---

# Mistake 1: the model answers from <span class="dm-accent">what it was given</span>

<!--
The model can only work with what is in front of it, like a student with the wrong pages of the textbook open.

[click] Poor context comes in two kinds. Too much, or too noisy: Chroma tested 18 models and accuracy fell as the input grew, even on simple tasks, and a distractor passage made it worse. [verify the model count on the Chroma page before the talk] Or wrong and incomplete: the search returned the wrong evidence and the model trusted it.

[click] In the trace you see huge tool outputs, a question the agent asks again that was already answered, or an answer that cites only part of what was retrieved.

[click] To catch it in a test: count the distinct sources in what came back, and flag tool outputs above a size limit. The fix, making what goes in smaller and sharper, is Context Engineering's job. Ours is to see it.
-->

<div class="dg-capx" style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple); margin-top: 0.4rem">POOR CONTEXT</div>

<div v-click class="grid grid-cols-2 gap-6 mt-8 text-center">
  <div class="p-4 rounded-xl font-bold" style="background: var(--dm-card); color: var(--dm-purple)">too much or noisy</div>
  <div class="p-4 rounded-xl font-bold" style="background: var(--dm-card); color: var(--dm-purple)">wrong or incomplete</div>
</div>

<div v-click class="mt-5 p-5 rounded-xl grid items-center gap-x-6 gap-y-5" style="background: var(--dm-surface); grid-template-columns: 9rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">IN THE TRACE</div>
  <div style="font-size: 1.05rem">huge tool output · re-asked question · answer cites a fraction of what came back</div>
</div>
<div v-click class="mt-3 p-5 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">CATCH IT WITH</div>
  <div style="font-size: 1.05rem">distinct-source count · output-size check</div>
</div>
