---
layout: default
outline: 9
tag: Why agents are hard to evaluate
---

# Same question, three runs, two answers

<!--
Now the problems, and they live in the boxes. The first box that moves is the agent itself.

[click] We asked Atlas the same question three times. Answers A, A, B. Same input, different trajectory, sometimes a different answer. You'd like to switch this off. Set temperature to zero, surely?

[click] Not even that. Thinking Machines sampled one prompt 1,000 times at temperature zero from an open model, Qwen3-235B, and got 80 different outputs. The cause is on the server: the numbers change a little depending on how busy it is. That was their own server, but my reading is that on a hosted API you can't fix it either. So you don't try to remove it. You repeat the run, and treat one run as one sample.
-->

<svg class="dg" viewBox="0 -18 860 208">
  <defs>
    <marker id="arr-13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-node"><rect x="20" y="41" width="150" height="50" rx="3"/></g>
    <text x="95" y="71" text-anchor="middle" style="font-size:14px">Same prompt</text>
    <path d="M170 66 L254 20 M170 66 H254 M170 66 L254 112" class="dg-line" marker-end="url(#arr-13)"/>
    <text x="330" y="-6" class="dg-cap">TRAJECTORY</text>
    <text x="270" y="20" class="dg-note" style="font-size:13px">Run 1</text>
    <text x="270" y="70" class="dg-note" style="font-size:13px">Run 2</text>
    <text x="270" y="120" class="dg-note" style="font-size:13px">Run 3</text>
    <g class="dg-block">
      <circle cx="330" cy="16" r="4"/><circle cx="350" cy="16" r="4"/><circle cx="370" cy="16" r="4"/>
      <circle cx="330" cy="66" r="4"/><circle cx="350" cy="66" r="4"/><circle cx="370" cy="66" r="4"/><circle cx="390" cy="66" r="4"/><circle cx="410" cy="66" r="4"/>
      <circle cx="330" cy="116" r="4"/><circle cx="350" cy="116" r="4"/>
    </g>
    <circle cx="500" cy="16" r="16" class="dg-line"/><text x="500" y="22" text-anchor="middle" style="font-size:15px;font-weight:700">A</text>
    <circle cx="500" cy="66" r="16" class="dg-line"/><text x="500" y="72" text-anchor="middle" style="font-size:15px;font-weight:700">A</text>
    <circle cx="500" cy="116" r="16" style="fill:var(--dm-purple)"/><text x="500" y="122" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">B</text>
  </g>
</svg>

<div v-click class="flex items-center gap-10 mt-4 px-8">
  <div>
    <div class="dg-cap-h" style="color: var(--dm-purple)">TEMPERATURE = 0</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Qwen3-235B, 1,000 runs</div>
  </div>
  <Stat value="80" label="different outputs" />
</div>

<style>
.dg-cap-h { font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; }
</style>
