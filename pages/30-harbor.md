---
layout: default
outline: 30
tag: Designing the test set
agent: coding
---

# Meet <span class="dm-accent">Harbor</span>: did it finish the job?

<!--
The tool we ran them on is Harbor, so a proper introduction first: it runs the setup you saw, the task, the agent, the hidden tests and the score.

Harbor is an open-source framework for running agents on tasks and checking whether they finished the job. It comes from the creators of Terminal-Bench and is the official harness for Terminal-Bench 2.0. It's like a driving test centre: the same route, the same car for every candidate, an examiner with a checklist the candidate never sees, and a score sheet at the end.

[click] First, the task. A task is a folder: an instruction for the agent, the environment it works in, hidden tests, and a reference solution. Whoever writes the task decides what done means.

[click] Second, a fresh container. For each task Harbor starts a clean, isolated environment, a fresh, throwaway room per task, and lets the agent work in it. Docker by default, or cloud sandboxes if you want many at once.

[click] Third, the verifier. When the agent stops, Harbor runs the hidden tests in that container. They check the end state, not what the agent said it did.

[click] Fourth, the reward. The verifier writes a score, and Harbor collects the scores of all tasks and trials, in parallel if you want. Because a run is one command, you can repeat it whenever something changes.

[click] So use Harbor for agents that act: code, files, commands, where the result is a state you can check. It doesn't judge what the agent wrote, only the end state; we'll meet two more tools later in this module.
-->

<div class="flex items-center gap-4 mt-2">
  <img src="/tools/harbor-logo.png" alt="Harbor" style="height: 2.4rem" />
  <div>
    <div class="text-lg">Runs an agent on tasks in containers and checks the end state.</div>
    <div class="text-sm" style="color: var(--dm-muted)">Open source (Apache-2.0) · harbor-framework, from the creators of Terminal-Bench</div>
  </div>
</div>

<div class="mt-5 mb-1 font-bold text-sm" style="color: var(--dm-muted); letter-spacing: 0.08em">HOW IT WORKS</div>

<svg class="dg" viewBox="0 0 860 150">
  <defs>
    <marker id="arr-b4h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click="1">
    <g class="dg-node"><rect x="0" y="10" width="182" height="96" rx="3"/></g>
    <text x="14" y="34" class="dg-cap">TASK</text>
    <text x="14" y="60" style="font-size:16px;font-weight:700">A folder</text>
    <text x="14" y="77" class="dg-note">instruction, environment,</text>
    <text x="14" y="91" class="dg-note">hidden tests</text>
  </g>
  <g v-click="2">
    <path d="M182 58 H222" class="dg-line" marker-end="url(#arr-b4h)"/>
    <g class="dg-node"><rect x="226" y="10" width="182" height="96" rx="3"/></g>
    <text x="240" y="34" class="dg-cap">CONTAINER</text>
    <text x="240" y="60" style="font-size:16px;font-weight:700">Fresh and isolated</text>
    <text x="240" y="77" class="dg-note">the agent works here</text>
  </g>
  <g v-click="3">
    <path d="M408 58 H448" class="dg-line" marker-end="url(#arr-b4h)"/>
    <g class="dg-node"><rect x="452" y="10" width="182" height="96" rx="3"/></g>
    <text x="466" y="34" class="dg-cap">VERIFIER</text>
    <text x="466" y="60" style="font-size:16px;font-weight:700">Hidden tests</text>
    <text x="466" y="77" class="dg-note">check the end state</text>
  </g>
  <g v-click="4">
    <path d="M634 58 H674" class="dg-line" marker-end="url(#arr-b4h)"/>
    <g class="dg-node"><rect x="678" y="10" width="182" height="96" rx="3"/></g>
    <text x="692" y="34" class="dg-cap">REWARD</text>
    <text x="692" y="60" style="font-size:16px;font-weight:700">A score per task</text>
    <text x="692" y="77" class="dg-note">collected over all runs</text>
  </g>
</svg>

<div v-click="5" class="mt-4 text-center text-xl font-bold" style="color: var(--dm-purple)">Use it to: grade agents that act, on tasks you can re-run</div>
