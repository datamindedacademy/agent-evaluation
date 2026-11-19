---
layout: default
outline: 28
tag: 'Many tasks'
loop: broken
clicks: 3
---

# The benchmark runs on a frozen copy

<!--
For the on-call agent, that means the benchmark never touches production. It runs against a frozen copy.

[click] A snapshot of the warehouse as it was on the day of each incident.

[click] A pinned version of the orchestrator API.

[click] And in place of the real orchestrator, recorded tool responses or a test orchestrator: the agent can rerun a job as often as it likes and nothing real moves [speaker: what the team really freezes].

TODO: [speaker: what the team really freezes for its own agents]
VERIFY: what the team freezes. The frozen copy is a recommended design for the on-call agent.
-->

<div class="flex items-stretch mt-8">
  <!-- the test copy: the agent and what it runs against -->
  <div class="p-5 rounded-xl" style="width: 62%; border: 2px dashed var(--dm-navy)">
    <div class="cap27" style="color: var(--dm-navy)">TEST COPY</div>
    <div class="flex items-center gap-6 mt-3">
      <div class="flex flex-col items-center justify-center rounded-lg text-white" style="flex: none; width: 8.5rem; height: 9.5rem; background: var(--dm-navy)">
        <div class="i-ph-robot-bold text-4xl" />
        <div class="font-bold mt-2 text-center leading-tight">On-call<br>agent</div>
      </div>
      <div class="flex flex-col gap-3" style="flex: 1">
        <div v-for="(it, i) in items" :key="i" v-click="i + 1">
          <div class="item27" :style="{ background: $clicks === i + 1 ? 'var(--dm-authentic)' : 'var(--dm-surface)' }">
            <div :class="it[0]" class="text-2xl" :style="{ flex: 'none', color: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }" />
            <div>{{ it[1] }}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
  <!-- never: the benchmark does not touch production -->
  <div class="flex flex-col items-center justify-center" style="width: 12%">
    <div style="color: var(--dm-coral); font-weight: 700">never</div>
    <div class="relative w-full mt-1" style="border-top: 2px solid var(--dm-coral)">
      <div class="absolute flex" style="left: 50%; top: -0.75rem; transform: translateX(-50%); background: #fff; padding: 0 0.2rem"><div class="i-ph-x-bold text-xl" style="color: var(--dm-coral)" /></div>
    </div>
  </div>
  <!-- production, context in grey -->
  <div class="p-5 rounded-xl flex flex-col justify-center gap-4" style="width: 26%; background: var(--dm-surface); color: var(--dm-muted)">
    <div class="cap27">PRODUCTION</div>
    <div class="flex items-center gap-2"><div class="i-ph-database-bold text-2xl" />Warehouse</div>
    <div class="flex items-center gap-2"><div class="i-ph-flow-arrow-bold text-2xl" />Orchestrator</div>
  </div>
</div>

<script setup>
const items = [
  ['i-ph-camera-bold', 'Warehouse snapshot'],
  ['i-ph-push-pin-bold', 'Orchestrator API, pinned'],
  ['i-ph-cassette-tape-bold', 'Recorded responses or a test orchestrator'],
]
</script>

<style>
.cap27 { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 0.85rem; letter-spacing: 0.08em; }
.item27 { display: flex; align-items: center; gap: 0.7rem; padding: 0.45rem 0.8rem; border-radius: 6px; transition: background 0.3s; font-weight: 700; color: var(--dm-navy); }
</style>
