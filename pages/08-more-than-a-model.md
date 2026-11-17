---
layout: default
outline: 8
tag: 'Measuring'
clicks: 5
---

# An agent is more than a model

<!--
Something comes in: a question.

[click] The agent: a model with instructions and tools, going round a loop. Think, call a tool, look at the result, think again. You took this loop apart in Foundations; now we put it in its surroundings.

[click] The tools reach into an environment: documents, data, other systems, some of it yours, some not.

[click] And something comes out: the outcome. Not only the answer: the state of the world at the end, whatever the agent changed on the way.

[click] Five words for the rest of the day, Anthropic's words, each a piece of this picture, and you know each one from CI. A task is one test: an input plus what success looks like; your test case. A trial is one run of the whole picture on that task, like one CI run, and you run several, because of same input, different output. A transcript is the full record of a trial, like the run log: every message, every tool call, every result.

[click] The outcome you've already met: it's what the trial left behind, like the table a job wrote. And a grader is the logic that scores it, like the assertion in your test. Every box in this picture can go wrong, and every box can move. So how do you hold it still long enough to measure?
-->

<DmSystem uid="08" :step="Math.min($clicks + 1, 4)" style="max-height: 24rem">
  <!-- click 4: task, trial, transcript -->
  <g v-click="4">
    <rect x="-16" y="-24" width="892" height="336" rx="8" style="fill:none;stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:8 6"/>
    <text x="-16" y="-34" class="dsy-cap" style="fill:var(--dm-purple);font-weight:700">TRIAL</text>
    <text x="54" y="-34" style="font-size:17px">one run of all of this</text>
    <!-- task and transcript step back when outcome and grader arrive -->
    <g :class="{ 'dg-dim': $clicks >= 5 }">
      <text x="0" y="168" class="dsy-cap" style="fill:var(--dm-purple);font-weight:700">TASK</text>
      <text x="0" y="192" style="font-size:17px">an input + what</text>
      <text x="0" y="214" style="font-size:17px">success looks like</text>
      <text x="336" y="4" text-anchor="end" class="dsy-cap" style="fill:var(--dm-purple);font-weight:700">TRANSCRIPT</text>
      <text x="336" y="28" text-anchor="end" style="font-size:17px">every step, recorded</text>
    </g>
  </g>
  <!-- click 5: outcome and grader -->
  <g v-click="5">
    <defs><marker id="arr-08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
    <path d="M430 312 V340" style="stroke:var(--dm-purple);stroke-width:2;fill:none" marker-end="url(#arr-08)"/>
    <rect x="620" y="60" width="240" height="76" rx="4" style="fill:none;stroke:var(--dm-purple);stroke-width:2.6"/>
    <text x="620" y="44" style="font-size:17px">what the trial left behind</text>
    <rect x="280" y="342" width="300" height="48" rx="4" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.4"/>
    <text x="296" y="372" class="dsy-cap" style="fill:var(--dm-purple);font-weight:700">GRADER</text>
    <text x="392" y="372" style="font-size:17px">scores the trial</text>
  </g>
</DmSystem>
