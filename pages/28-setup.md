---
layout: default
outline: 28
tag: Designing the test set
agent: coding
---

# Could a small model take over <span class="dm-accent">the routine work</span>?

<!--
Before the break, everything in this section on one real case: a question we had at Dataminded, and the setup we used to answer it. Coding assistants get more expensive every few months, but many of the jobs we hand them are routine: a Terraform module, a script that processes files, documentation. Could a smaller model, about 30 billion parameters, hosted by us, take over those jobs and leave the frontier model for the hard ones?

[click] The model under test. Two kinds: small models we host ourselves, Gemma4 31B and Qwen3.5 122B, which is big on paper but a mixture of experts that uses only 10 billion parameters at a time, and frontier models as the yardstick, an older GPT-5 and Sonnet 5.

[click] But you never test a model alone. It works inside a harness, the same word from Foundations: a coding agent, opencode, plus some tools. Model plus harness is the thing that gets a score.

[click] Each task gives the agent an instruction and some existing code.

[click] When the agent says it is done, hidden tests check the result, and the score is the share of tasks that pass. This is the picture to keep in your head for the next slides: same setup, different tasks. First, the shortcut everyone tries.
-->

<div class="mt-2 mb-4 p-3 rounded-xl text-center text-lg" style="background: var(--dm-surface)">Can a ~30B model we host do our routine coding, so the frontier model only gets the hard problems?</div>

<svg class="dg" viewBox="0 0 860 250">
  <defs>
    <marker id="arr-b4s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click="2">
    <g class="dg-group"><rect x="200" y="10" width="360" height="230" rx="6"/></g>
    <text x="214" y="30" class="dg-cap">HARNESS</text>
    <text x="214" y="46" class="dg-note">coding agent: opencode · tools</text>
  </g>
  <g v-click="1">
    <g class="dg-solid"><rect x="220" y="70" width="320" height="60" rx="3"/>
    <text x="236" y="92" class="dg-cap">MODEL UNDER TEST</text>
    <text x="236" y="114" style="font-size:15px;font-weight:700">Gemma4 31B, Qwen3.5 122B</text></g>
    <text x="220" y="158" class="dg-note">Self-hosted small models (Qwen3.5: 122B, 10B active)</text>
    <text x="220" y="196" style="font-size:12px;fill:var(--dm-muted)">Yardstick: frontier models (older GPT-5, Sonnet 5)</text>
  </g>
  <g v-click="3">
    <g class="dg-node"><rect x="0" y="85" width="140" height="60" rx="3"/></g>
    <text x="12" y="106" class="dg-cap">TASK</text>
    <text x="12" y="124" style="font-size:12px">instruction +</text>
    <text x="12" y="138" style="font-size:12px">existing code</text>
    <path d="M144 115 H196" class="dg-line" marker-end="url(#arr-b4s)"/>
  </g>
  <g v-click="4">
    <path d="M564 115 H606" class="dg-line" marker-end="url(#arr-b4s)"/>
    <g class="dg-node"><rect x="610" y="85" width="120" height="60" rx="3"/></g>
    <text x="622" y="106" class="dg-cap">HIDDEN TESTS</text>
    <text x="622" y="126" style="font-size:12px">pass or fail</text>
    <path d="M734 115 H766" class="dg-line" marker-end="url(#arr-b4s)"/>
    <g class="dg-node" style="stroke:var(--dm-purple)"><rect x="770" y="85" width="90" height="60" rx="3"/></g>
    <text x="782" y="106" class="dg-cap">SCORE</text>
    <text x="782" y="126" style="font-size:12px">% passed</text>
  </g>
</svg>
