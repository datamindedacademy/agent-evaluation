---
layout: default
outline: 60
tag: 'Backup'
whatif: code
clicks: 4
---

# Can a small model do routine coding?

<!--
The day the knowledge agent writes Python reports, someone has to pick the model that writes them. Colleagues had that question for their own coding work, so here is their setup. Coding assistants get more expensive every few months, but many of the jobs they get are routine: a Terraform module, a script that processes files, documentation. Could a smaller model, about 30 billion parameters and self-hosted, take over those jobs and leave the frontier model for the hard ones?

[click] The model under test. Two kinds: small self-hosted models, Gemma4 31B and Qwen3.5 122B, which is big on paper but a mixture of experts that uses only 10 billion parameters at a time; think of a big team where only a few specialists work on each question. And frontier models as the yardstick, an older GPT-5 and Sonnet 5.

[click] But you never test a model alone. It works inside a harness, the word from Foundations: a coding agent, opencode, plus some tools. Model plus harness is what gets a score.

[click] Each task gives the agent an instruction and some existing code.

[click] When the agent says it's done, Harbor copies in the tests it never saw, and the score is the share of tasks that pass. A new model is a change like any other: measure it before you swap it in.
-->

<div class="mt-2 mb-5 p-3 rounded-xl text-center text-lg" style="background: var(--dm-surface); color: var(--dm-muted)">Can a ~30B model we host do our routine coding, so the frontier model only gets the hard problems?</div>

<svg class="dg" viewBox="0 0 860 250">
  <defs>
    <marker id="arr-62" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click="2">
    <g class="dg-group"><rect x="190" y="0" width="380" height="240" rx="6"/></g>
    <text x="206" y="24" class="dg-cap" style="font-size:12px">HARNESS</text>
    <text x="206" y="44" style="font-size:14px;fill:var(--dm-muted)">coding agent: opencode · tools</text>
  </g>
  <g v-click="1">
    <g class="dg-solid"><rect x="206" y="64" width="348" height="64" rx="3"/>
    <text x="222" y="88" class="dg-cap" style="font-size:12px">MODEL UNDER TEST</text>
    <text x="222" y="114" style="font-size:17px;font-weight:700">Gemma4 31B, Qwen3.5 122B …</text></g>
    <text x="206" y="160" style="font-size:14px">Self-hosted small models (Qwen3.5: 10B active)</text>
    <text x="206" y="196" style="font-size:14px;fill:var(--dm-muted)">Yardstick: frontier models</text>
    <text x="206" y="216" style="font-size:14px;fill:var(--dm-muted)">(older GPT-5, Sonnet 5)</text>
  </g>
  <g v-click="3">
    <g class="dg-node"><rect x="0" y="80" width="150" height="70" rx="3"/></g>
    <text x="14" y="102" class="dg-cap" style="font-size:12px">TASK</text>
    <text x="14" y="122" style="font-size:14px">instruction +</text>
    <text x="14" y="140" style="font-size:14px">existing code</text>
    <path d="M152 115 H186" class="dg-line" marker-end="url(#arr-62)"/>
  </g>
  <g v-click="4">
    <path d="M572 115 H604" class="dg-line" marker-end="url(#arr-62)"/>
    <g class="dg-node"><rect x="608" y="80" width="134" height="70" rx="3"/></g>
    <text x="620" y="102" class="dg-cap" style="font-size:12px">HIDDEN TESTS</text>
    <text x="620" y="128" style="font-size:14px">pass or fail</text>
    <path d="M744 115 H764" class="dg-line" marker-end="url(#arr-62)"/>
    <g class="dg-node"><rect x="768" y="80" width="92" height="70" rx="3"/></g>
    <text x="780" y="102" class="dg-cap" style="font-size:12px">SCORE</text>
    <text x="780" y="128" style="font-size:14px">% passed</text>
  </g>
</svg>
