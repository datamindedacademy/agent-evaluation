---
layout: default
outline: 58
tag: 'Backup'
whatif: code
---

# Someone else's exam

<!--
The shortcut: take a public benchmark. But a public benchmark is a handful of dots too, on someone else's map. Remember the third stage, what if the knowledge agent runs code: an employee asks for a report, it writes a Python script and runs it. Someone then has to pick the model that writes that script. Colleagues of ours faced that exact choice for their own coding work, and measured it.

[click] First they took a public coding leaderboard, LiveCodeBench, and kept only its newest 82 problems, so the models couldn't have seen them in training. Two models you can host yourself, Gemma4 31B and Qwen3.5 122B, came out almost tied.

[click] Then they wrote 25 tasks from their own recent work: changing existing Terraform and Python code, troubleshooting, cleaning messy data. Same two models: 12 points apart [speaker: 12 points of what, and which model came out ahead]. Same models, a different test, a different answer.

[click] The transcripts showed why. Qwen3.5 stopped too early and produced about half the output Gemma did on the same tasks. A puzzle benchmark never asks for that long, patient work.

[click] So a leaderboard is good for a shortlist, and the decision belongs to tasks that look like your work. And notice what told them why: reading the transcripts. Your users' transcripts are where we start.
-->

<div class="flex gap-8 mt-4 items-start">
  <div class="flex flex-col gap-5" style="width: 58%">
    <div v-click="1" class="p-4 rounded-xl" style="background: var(--dm-surface)">
      <div class="cap17" style="color: var(--dm-muted)">LIVECODEBENCH</div>
      <div class="flex items-center justify-between mt-2">
        <div class="font-bold text-xl">Gemma4 31B</div>
        <div class="font-bold" style="font-size: 2.6rem; line-height: 1; color: var(--dm-muted)">≈</div>
        <div class="font-bold text-xl">Qwen3.5 122B</div>
      </div>
    </div>
    <div v-click="2" class="p-4 rounded-xl" style="background: var(--dm-surface); border: 1.5px solid var(--dm-purple)">
      <div class="cap17">THEIR OWN 25 TASKS</div>
      <div class="flex items-center justify-between mt-2">
        <div class="font-bold text-xl">Gemma4 31B</div>
        <div class="font-bold" style="font-size: 2rem; line-height: 1; color: var(--dm-purple)">12 points</div>
        <div class="font-bold text-xl">Qwen3.5 122B</div>
      </div>
    </div>
  </div>
  <div class="flex flex-col gap-4" style="width: 38%">
    <div class="flex items-end gap-3">
      <div class="text-center">
        <DmTaskMap thumb="plain" style="width: 9rem" />
        <div class="text-sm" style="color: var(--dm-muted)">your map</div>
      </div>
      <div class="text-center">
        <div class="rounded" style="width: 9rem; height: 4.8rem; border: 2px dashed #b9b8c9; transform: translateY(-0.6rem) rotate(3deg)">
          <svg viewBox="0 0 144 77" style="width: 100%; height: 100%"><g style="fill: #b9b8c9"><circle cx="16" cy="14" r="2.6" /><circle cx="27" cy="11" r="2.6" /><circle cx="22" cy="24" r="2.6" /><circle cx="36" cy="19" r="2.6" /><circle cx="13" cy="33" r="2.6" /><circle cx="31" cy="31" r="2.6" /><circle cx="44" cy="12" r="2.6" /><circle cx="42" cy="27" r="2.6" /></g></svg>
        </div>
        <div class="text-sm" style="color: var(--dm-muted)">someone else's map</div>
      </div>
    </div>
    <div v-click="3" class="p-4 rounded-xl flex gap-3 items-start" style="background: var(--dm-surface); color: var(--dm-muted)">
      <div class="i-ph-file-text-bold text-3xl" style="flex: none" />
      <div class="text-lg"><span class="font-bold">Transcripts:</span> one stopped early, half the output</div>
    </div>
  </div>
</div>

<div v-click="4" class="mt-8 px-5 py-3 rounded-xl text-white font-bold text-xl text-center" style="background: var(--dm-navy)">Leaderboard → shortlist. Your tasks → decision.</div>

<style>
.cap17 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
