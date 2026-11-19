---
layout: default
outline: 25
tag: 'Many tasks'
loop: broken
clicks: 4
---

# One task is not enough

<!--
Our dashboard question now passes, every trial. Does the agent work? You know it works on one question. Tomorrow someone asks about a stuck stream, a schema change, a full disk. One task is not enough to say anything about your agent.

[click] So you collect tasks: a **test set**, real tasks, each an input with its reference.

[click] You run the agent on every task, several trials each.

[click] Graders check every run against its reference.

[click] And all the results add up to one score. Test set, trials, graders, score: that's a **benchmark**, and its score says something about your agent, as far as your tasks reach. You may know public benchmarks. They test a model in their own harness, with their own tools and tasks; not your agent, with your tools, on your tasks. That's why you build your own.

Source: Anthropic, Demystifying evals for AI agents, 9 Jan 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (task, trial, grader, eval suite; "an evaluation harness is the infrastructure that runs evals end-to-end").
-->

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.4rem">
  <defs>
    <marker id="arr-25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- click 4: the bracket over the whole schematic -->
  <g v-click="4">
    <text x="430" y="14" text-anchor="middle" class="dg-cap" style="font-size:15px;font-weight:700">BENCHMARK</text>
    <path d="M0 36 V24 H860 V36" style="fill:none;stroke:var(--dm-purple);stroke-width:1.8"/>
  </g>
  <!-- click 1: the test set, more task cards stacked behind the first -->
  <g v-click="1">
    <text x="0" y="58" class="dg-cap" :style="`font-size:14px;fill:var(--dm-${$clicks === 1 ? 'purple' : 'muted'})`">TEST SET</text>
    <template v-for="(t, i) in ['Late file', 'Disk full', 'Schema change', 'Stuck stream']" :key="t">
      <rect x="0" :y="68 + i * 24" width="236" height="130" rx="4" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.2"/>
      <text x="14" :y="86 + i * 24" style="font-size:14px;font-weight:700">{{ t }}</text>
    </template>
  </g>
  <!-- state 01: one task, input plus its reference -->
  <rect x="0" y="164" width="236" height="130" rx="4" :style="`fill:#fff;stroke:var(--dm-${$clicks === 0 ? 'purple' : 'navy'});stroke-width:${$clicks === 0 ? 2 : 1.2};transition:stroke 0.3s`"/>
  <text x="14" y="186" class="dg-cap" style="font-size:12px">INPUT</text>
  <text x="14" y="208" style="font-size:15px;font-weight:700">Why is the sales dashboard</text>
  <text x="14" y="228" style="font-size:15px;font-weight:700">empty this morning?</text>
  <path d="M14 242 H222" style="stroke:var(--dm-surface);stroke-width:2"/>
  <text x="14" y="262" class="dg-cap" style="font-size:12px">REFERENCE</text>
  <text x="14" y="282" style="font-size:13px">load failed · rerun once · data back</text>
  <!-- click 2: the agent runs every task, several trials each -->
  <g v-click="2">
    <path d="M240 229 H270" class="dg-line" marker-end="url(#arr-25)"/>
    <g class="dg-solid"><rect x="274" y="196" width="100" height="66" rx="3"/></g>
    <text x="324" y="225" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">On-call</text>
    <text x="324" y="245" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">agent</text>
    <path d="M374 229 C 410 229, 410 180, 446 180 H546" class="dg-line" marker-end="url(#arr-25)"/>
    <path d="M374 229 H546" class="dg-line" marker-end="url(#arr-25)"/>
    <path d="M374 229 C 410 229, 410 278, 446 278 H546" class="dg-line" marker-end="url(#arr-25)"/>
    <text x="456" y="172" style="font-size:15px;font-weight:700;fill:var(--dm-muted)">trial 1</text>
    <text x="456" y="221" style="font-size:15px;font-weight:700;fill:var(--dm-muted)">trial 2</text>
    <text x="456" y="270" style="font-size:15px;font-weight:700;fill:var(--dm-muted)">trial 3</text>
    <text x="460" y="314" text-anchor="middle" :style="`font-size:14px;font-weight:700;fill:var(--dm-${$clicks === 2 ? 'purple' : 'muted'})`">several trials each</text>
  </g>
  <!-- click 3: graders check every run, pass or fail -->
  <g v-click="3">
    <text x="598" y="110" text-anchor="middle" class="dg-cap" :style="`font-size:13px;fill:var(--dm-${$clicks === 3 ? 'purple' : 'muted'})`">GRADERS</text>
    <rect x="550" y="120" width="96" height="182" rx="4" :style="`fill:#fff;stroke:var(--dm-${$clicks === 3 ? 'purple' : 'navy'});stroke-width:${$clicks === 3 ? 2 : 1.2}`"/>
    <foreignObject x="557" y="128" width="26" height="26"><div class="i-ph-code-bold" style="font-size:22px;color:var(--dm-navy)" /></foreignObject>
    <foreignObject x="585" y="128" width="26" height="26"><div class="i-ph-cpu-bold" style="font-size:22px;color:var(--dm-navy)" /></foreignObject>
    <foreignObject x="613" y="128" width="26" height="26"><div class="i-ph-user-bold" style="font-size:22px;color:var(--dm-navy)" /></foreignObject>
    <path d="M560 160 H636" style="stroke:var(--dm-surface);stroke-width:2"/>
    <text x="598" y="234" text-anchor="middle" style="font-size:13px;fill:var(--dm-muted)">vs reference</text>
    <g style="stroke:#fff;stroke-width:2.4;fill:none;stroke-linecap:round;stroke-linejoin:round">
      <circle cx="672" cy="180" r="11" style="fill:var(--dm-navy);stroke:none"/>
      <path d="M666 180 L670 184 L678 175"/>
      <circle cx="672" cy="229" r="11" style="fill:var(--dm-navy);stroke:none"/>
      <path d="M666 229 L670 233 L678 224"/>
      <circle cx="672" cy="278" r="11" style="fill:var(--dm-coral);stroke:none"/>
      <path d="M667 273 L677 283 M677 273 L667 283"/>
    </g>
    <path d="M646 180 H660 M646 229 H660 M646 278 H660" class="dg-line"/>
  </g>
  <!-- click 4: everything adds up to one score -->
  <g v-click="4">
    <path d="M688 229 H714" class="dg-line" marker-end="url(#arr-25)"/>
    <text x="788" y="216" text-anchor="middle" style="font-size:30px;font-weight:700">7 / 10</text>
    <rect x="718" y="228" width="140" height="16" rx="8" style="fill:var(--dm-surface);stroke:var(--dm-navy);stroke-width:1"/>
    <rect x="718" y="228" width="98" height="16" rx="8" style="fill:var(--dm-purple)"/>
    <text x="788" y="268" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">score</text>
  </g>
</svg>
