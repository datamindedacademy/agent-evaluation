---
layout: default
outline: 53
tag: 'Better or worse?'
clicks: 4
---

# A red build for agents

<!--
The gate has to run on every change with nobody watching. You already have a tool for that: a test suite in CI, and the build goes red when a test fails.

[click] So write the gate as a pytest suite: one test per task in the gate, the 41 questions users were happy with. Each task holds the question and what a good answer must contain.

[click] Each test runs the task a few times, and the grader from the grading part asserts on every run. One failing run fails the test: that's pass-hat-k, written as a test.

[click] It runs in CI on every change. A task fails, the build goes red, and the new prompt, skill or model doesn't merge. [speaker: how the team runs its gate in CI]. Libraries such as DeepEval package this up, and the team uses one for its retrieval benchmark, but a plain pytest file is all the gate needs.

[click] A red build tells you that something broke, not why; for that you read the trace. As colleagues put it after building their own benchmark: if you can't run a benchmark unattended, you won't run it repeatedly.
-->

<div class="grid gap-8 mt-4 items-start" :class="{ 'dg-dim': $clicks >= 4 }" style="grid-template-columns: 1.15fr 1fr">
<div v-click="1">
  <div class="rb-cap">TEST_GATE.PY · ILLUSTRATIVE</div>
  <div class="rb-code mt-2">
    <div>@pytest.mark.parametrize("task", gate_tasks)</div>
    <div>def test_task(task):</div>
    <div :class="$clicks >= 2 ? 'rb-hi' : 'rb-lo'">&#160;&#160;&#160;&#160;for run in range(3):</div>
    <div :class="$clicks >= 2 ? 'rb-hi' : 'rb-lo'">&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;answer = agent(task.question)</div>
    <div :class="$clicks >= 2 ? 'rb-hi' : 'rb-lo'">&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;assert grader(answer, task)</div>
  </div>
  <div class="mt-2" style="color: var(--dm-muted)">one test per gate task</div>
  <div v-click="2" class="mt-1 font-bold" style="color: var(--dm-purple)">a few runs, every one must pass</div>
</div>
<div v-click="3">
  <div class="rb-cap">CI · ON EVERY CHANGE</div>
  <div class="rb-code mt-2">
    <div>test_task[compare-methods] <span style="color: var(--dm-navy)">PASSED</span></div>
    <div>test_task[find-a-paper] <span class="font-bold" style="color: var(--dm-coral)">FAILED</span></div>
    <div>test_task[summarise-2024] <span style="color: var(--dm-navy)">PASSED</span></div>
    <div style="color: var(--dm-muted)">…</div>
  </div>
  <div class="mt-3 px-4 py-2 rounded-lg font-bold text-lg text-center" style="background: var(--dm-coral); color: #fff">1 failed, 40 passed · build red</div>
</div>
</div>

<div v-click="4" class="mt-6 text-center text-xl font-bold" style="color: var(--dm-purple)">A task fails, the build goes red, the change waits.</div>

<style>
.rb-cap { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.rb-code { font-family: ui-monospace, Menlo, monospace; font-size: 0.95rem; line-height: 1.6; padding: 0.7rem 1rem; border: 1px dashed var(--dm-muted); border-radius: 4px; white-space: nowrap; }
.rb-hi { color: var(--dm-purple); font-weight: 700; }
.rb-lo { color: inherit; }
</style>
