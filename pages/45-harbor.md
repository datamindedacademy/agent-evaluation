---
layout: default
outline: 45
tag: 'Backup'
whatif: code
clicks: 5
---

# Harbor: a test bench for agents

<!--
If someone asks how to get a clean room per run without building it yourself: Harbor does it. It's an open-source framework for running agents on tasks and checking whether they finished the job. It comes from the creators of Terminal-Bench and is the official harness for Terminal-Bench 2.0. Think of it as the CI runner for agents: it creates the fresh test schema, runs the job, runs the data tests on what's left, and drops the schema.

[click] First, the task. A task is a folder: an instruction for the agent, the environment it works in, tests that are copied in only after the agent finishes, and a reference solution. For the report agent: the request for the report, the data snapshot, a check of its figures, and a script we know is right.

[click] Second, the room. Each run starts from the task's own environment, and Harbor lets the agent work in it. Docker by default, or cloud sandboxes if you want many at once.

[click] Third, the verifier. When the agent stops, Harbor copies the tests in and runs them. They check the end state, not what the agent said it did: here they run the report and compare its figures with a reference query on the same data, as in the grader part.

[click] Fourth, the reward. The tests write a score, and Harbor collects the scores of all tasks and all trials, in parallel if you want. Because a run is one command, you can repeat it every time something changes.

[click] So use Harbor to grade an agent on tasks you can re-run, from the same starting point each time. It doesn't tell you why a trial failed; that's what traces are for. And whatever runs your trials, every result needs to say exactly what produced it.
-->

<div class="flex items-center gap-4 mt-2">
  <img src="/tools/harbor-logo.png" alt="Harbor" style="height: 2.4rem" />
  <div>
    <div class="text-lg">Runs an agent on tasks in their own environment and checks the end state.</div>
    <div class="text-sm" style="color: var(--dm-muted)">Open source (Apache-2.0) · from the creators of Terminal-Bench</div>
  </div>
</div>

<div class="mt-4 mb-1 font-bold text-sm" style="color: var(--dm-muted); letter-spacing: 0.08em">HOW IT WORKS</div>

<div :class="{ 'dg-dim': $clicks >= 5 }">
<svg class="dg" viewBox="0 0 860 200">
  <defs>
    <marker id="arr-48" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click="1">
    <g class="dg-node"><rect x="0" y="6" width="182" height="100" rx="3"/></g>
    <text x="14" y="28" class="dg-cap" style="font-size:12px">TASK</text>
    <text x="14" y="52" style="font-size:16px;font-weight:700">A folder</text>
    <text x="14" y="74" style="font-size:13px;fill:var(--dm-muted)">instruction, environment,</text>
    <text x="14" y="92" style="font-size:13px;fill:var(--dm-muted)">tests, solution</text>
    <g class="dg-ghost"><rect x="0" y="118" width="300" height="74" rx="3"/></g>
    <g style="font-family:ui-monospace,Menlo,monospace">
      <text x="14" y="140" style="font-size:13px">instruction.md</text>
      <text x="14" y="160" style="font-size:13px">task.toml</text>
      <text x="14" y="180" style="font-size:13px">environment/</text>
      <text x="170" y="140" style="font-size:13px">tests/</text>
      <text x="170" y="160" style="font-size:13px">solution/</text>
    </g>
    <text x="310" y="188" style="font-size:12px;fill:var(--dm-muted)">from the Harbor docs</text>
  </g>
  <g v-click="2">
    <path d="M182 56 H222" class="dg-line" marker-end="url(#arr-48)"/>
    <g class="dg-node"><rect x="226" y="6" width="182" height="100" rx="3"/></g>
    <text x="240" y="28" class="dg-cap" style="font-size:12px">CONTAINER</text>
    <text x="240" y="52" style="font-size:16px;font-weight:700">Its own environment</text>
    <text x="240" y="74" style="font-size:13px;fill:var(--dm-muted)">the agent works here</text>
  </g>
  <g v-click="3">
    <path d="M408 56 H448" class="dg-line" marker-end="url(#arr-48)"/>
    <g class="dg-node"><rect x="452" y="6" width="182" height="100" rx="3"/></g>
    <text x="466" y="28" class="dg-cap" style="font-size:12px">VERIFIER</text>
    <text x="466" y="52" style="font-size:16px;font-weight:700">Tests copied in after</text>
    <text x="466" y="74" style="font-size:13px;fill:var(--dm-muted)">check the end state</text>
  </g>
  <g v-click="4">
    <path d="M634 56 H674" class="dg-line" marker-end="url(#arr-48)"/>
    <g class="dg-node"><rect x="678" y="6" width="182" height="100" rx="3"/></g>
    <text x="692" y="28" class="dg-cap" style="font-size:12px">REWARD</text>
    <text x="692" y="52" style="font-size:16px;font-weight:700">A score per trial</text>
    <text x="692" y="74" style="font-size:13px;fill:var(--dm-muted)">collected over all runs</text>
  </g>
</svg>
</div>

<div v-click="5" class="mt-1 text-center text-xl font-bold" style="color: var(--dm-purple)">Use it to: grade an agent on tasks you can re-run, from the same start each time</div>
