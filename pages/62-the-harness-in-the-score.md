---
layout: default
outline: 62
tag: 'Backup'
whatif: code
clicks: 3
---

# The score belongs to the model and its harness

<!--
A coding model never works alone: it runs inside a harness, here the coding agent opencode, and the harness gets scored too.

[click] Same model, Gemma4 31B, on Aider's Polyglot benchmark, a public set of coding exercises in several programming languages. The first deployment had a bug on the server: the part that reads the model's tool calls was broken. Once it was fixed, the score went up about 9%. The model never changed.

[click] Then they tuned the harness for every model: an AGENTS.md, a file of instructions the agent reads first, with rules like verify your code before you finish, keep the existing interface, and look APIs up instead of inventing them, plus Context7, a tool that fetches up-to-date library documentation. Some models gained up to 24 points, others only 4. On tiny models like Qwen3.5 9B the extra instructions seemed to distract more than help.

[click] So a score belongs to the model and its harness together. Write the harness and the server setup down next to every score, on the same label as the agent's commit and the sources' snapshot. And when you switch models, don't assume the old prompts carry over: tune again, and re-run. One public case, if someone asks: in September 2025 Anthropic published a postmortem of three infrastructure bugs that degraded Claude's answers. Same model, a broken serving stack, and in their words, the evaluations they ran simply didn't capture the degradation users were reporting.
-->

<div class="mt-4" :class="$clicks >= 3 ? 'dg-dim' : ''" :style="{ visibility: $clicks >= 1 ? 'visible' : 'hidden', transition: 'opacity 0.3s' }">
  <div class="flex items-center justify-center gap-6 text-lg">
    <div class="flex items-center gap-3 px-5 py-3 rounded-lg" style="background: var(--dm-navy); color: #fff">
      <div class="i-ph-code-bold text-2xl" />
      <div class="font-bold">Gemma4 31B</div>
    </div>
    <div>
      <div class="flex items-center gap-6">
        <div class="px-4 py-2 rounded-lg" style="background: var(--dm-surface); color: var(--dm-muted)">parser broken</div>
        <div class="i-ph-arrow-right-bold text-2xl" />
        <div class="px-4 py-2 rounded-lg font-bold" style="border: 1.2px solid var(--dm-purple); color: var(--dm-purple)">parser fixed: about 9% higher</div>
      </div>
      <div class="text-center mt-2" style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple)">SAME MODEL</div>
    </div>
  </div>
</div>

<svg class="dg mt-6 mx-auto" viewBox="0 0 860 190" style="display: block; max-height: 12rem" :class="$clicks >= 3 ? 'dg-dim' : ''" :style="{ visibility: $clicks >= 2 ? 'visible' : 'hidden', transition: 'opacity 0.3s' }">
  <text x="300" y="16" class="dg-cap" style="font-size:13px;fill:var(--dm-muted)">GAIN FROM TUNING THE HARNESS</text>
  <path d="M300 34 V186" class="dg-line" style="stroke: var(--dm-muted)"/>
  <g style="font-size:17px">
    <text x="280" y="66" text-anchor="end" style="fill:var(--dm-muted)">some models</text>
    <rect x="300" y="46" width="360" height="28" rx="3" style="fill:var(--dm-purple)"/>
    <text x="672" y="66" style="font-weight:700;fill:var(--dm-purple)">+24 points</text>
    <text x="280" y="116" text-anchor="end" style="fill:var(--dm-muted)">others</text>
    <rect x="300" y="96" width="60" height="28" rx="3" style="fill:var(--dm-purple)"/>
    <text x="372" y="116" style="font-weight:700;fill:var(--dm-purple)">+4 points</text>
    <text x="210" y="166" text-anchor="end" style="fill:var(--dm-muted)">Qwen3.5 9B</text>
    <rect x="230" y="146" width="70" height="28" rx="3" style="fill:var(--dm-coral)"/>
    <text x="312" y="166" style="font-weight:700;fill:var(--dm-coral)">distracted</text>
  </g>
</svg>

<div class="mt-6 text-center font-mono" style="font-size: 1.8rem" :style="{ visibility: $clicks >= 3 ? 'visible' : 'hidden' }">
score = f(<span style="color: var(--dm-purple)">model</span>, <span style="color: var(--dm-purple)">harness</span>)
</div>
