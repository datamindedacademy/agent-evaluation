---
layout: default
outline: 62
tag: What's underneath, and the tools
atlas: true
---

# Every result carries its own label

<!--
To make this work, every result has to carry what you need to reproduce it. In Atlas that's five things.

[click] The question, the agent commit, the sources snapshot, the trace, and the user's verdict. The first three let you reproduce it, the trace explains it, the user judges it.

[click] But "agent" hides a lot. A real manifest also records the exact model id and the date, the parameters, and the versions of the prompt, the tools and the skills. In the fixed-or-not story we had two suspects. With the full list you have six, and a diff between two manifests points at the culprit. And pin the model by its dated id, not its alias: the same name can mean a different model next month.
-->

<div v-click class="grid grid-cols-5 gap-2 mt-10 items-start">
    <div class="p-3 rounded-lg" style="border: 1.2px solid var(--dm-purple); min-height: 5.5rem">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">QUESTION</div>
      <div class="text-sm mt-2">“Compare HfO₂ ALD recipes…”</div>
    </div>
    <div class="p-3 rounded-lg" style="border: 1.2px solid var(--dm-purple); min-height: 5.5rem">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">AGENT</div>
      <div class="text-sm mt-2 font-mono">a3f9c21</div>
    </div>
    <div class="p-3 rounded-lg" style="border: 1.2px solid var(--dm-purple); min-height: 5.5rem">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">SOURCES</div>
      <div class="text-sm mt-2 font-mono">snapshot-20260810</div>
    </div>
    <div class="p-3 rounded-lg" style="border: 1.2px solid var(--dm-purple); min-height: 5.5rem">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">TRACE</div>
      <div class="text-sm mt-2 font-mono">7f3a…c2</div>
    </div>
    <div class="p-3 rounded-lg" style="border: 1.2px solid var(--dm-purple); min-height: 5.5rem">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">USER VERDICT</div>
      <div class="text-sm mt-2"><span style="color: var(--dm-coral)">✗</span> “Misses the 2023 paper”</div>
    </div>
</div>

<div v-click class="relative">
  <div class="absolute" style="left: 30%; top: 0; height: 0.9rem; border-left: 1.2px solid var(--dm-purple)" />
  <div class="absolute" style="left: 10%; right: 10%; top: 0.9rem; border-top: 1.2px solid var(--dm-purple)" />
  <div class="grid grid-cols-5 gap-2 pt-8 text-sm text-center">
    <div class="relative"><div class="absolute" style="left: 50%; top: -1.1rem; height: 1.1rem; border-left: 1.2px solid var(--dm-purple)" /><div class="p-2 rounded" style="background: var(--dm-surface)">Model id + date</div></div>
    <div class="relative"><div class="absolute" style="left: 50%; top: -1.1rem; height: 1.1rem; border-left: 1.2px solid var(--dm-purple)" /><div class="p-2 rounded" style="background: var(--dm-surface)">Parameters</div></div>
    <div class="relative"><div class="absolute" style="left: 50%; top: -1.1rem; height: 1.1rem; border-left: 1.2px solid var(--dm-purple)" /><div class="p-2 rounded" style="background: var(--dm-surface)">Prompt version</div></div>
    <div class="relative"><div class="absolute" style="left: 50%; top: -1.1rem; height: 1.1rem; border-left: 1.2px solid var(--dm-purple)" /><div class="p-2 rounded" style="background: var(--dm-surface)">Tool version</div></div>
    <div class="relative"><div class="absolute" style="left: 50%; top: -1.1rem; height: 1.1rem; border-left: 1.2px solid var(--dm-purple)" /><div class="p-2 rounded" style="background: var(--dm-surface)">Skill version</div></div>
  </div>
</div>
