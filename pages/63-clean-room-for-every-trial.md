---
layout: default
outline: 63
tag: What's underneath, and the tools
agent: analyst
---

# Clean room for every trial

<!--
Atlas only reads, so a snapshot of the sources is enough. Now remember the analyst agent, the contractor with its own tools.

[click] It writes and runs Python on company data, so it leaves things behind: files, tables, state.

[click] So every trial starts in a clean, isolated environment, like a hotel room cleaned between guests.

[click] Anthropic found a case where Claude read the git history left by earlier trials and used it. Leftovers inflate the score. How you grade it, by running the code and checking the end state, is the same idea as the refund agent's database check.
-->

<div class="flex items-center gap-8 mt-4">
<div v-click="1" class="flex-1 flex items-center gap-4 p-4 rounded-xl" style="background: var(--dm-card)">
  <div class="i-ph-terminal-window-bold text-5xl" style="color: var(--dm-purple)" />
  <div>
    <div class="font-bold text-lg">Analyst agent</div>
    <div class="text-sm" style="color: var(--dm-muted)">writes and runs Python on company data</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">leaves files, tables, state</div>
  </div>
</div>
</div>

<div v-click="2"><svg class="dg mt-6" viewBox="0 0 860 230">
  <defs>
    <marker id="arr-54" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-node">
    <rect x="30" y="30" width="220" height="130" rx="6"/>
    <rect x="320" y="30" width="220" height="130" rx="6"/>
    <rect x="610" y="30" width="220" height="130" rx="6"/>
  </g>
  <text x="44" y="52" class="dg-cap">TRIAL 1</text>
  <text x="334" y="52" class="dg-cap">TRIAL 2</text>
  <text x="624" y="52" class="dg-cap">TRIAL 3</text>
  <path d="M256 95 H314" class="dg-line" marker-end="url(#arr-54)"/>
  <path d="M546 95 H604" class="dg-line" marker-end="url(#arr-54)"/>
  <path d="M274 84 L296 106 M296 84 L274 106" class="dg-line" style="stroke-width: 2.4"/>
  <path d="M564 84 L586 106 M586 84 L564 106" class="dg-line" style="stroke-width: 2.4"/>
  <text x="285" y="195" text-anchor="middle" class="dg-cap">NO LEFTOVERS</text>
  <text x="575" y="195" text-anchor="middle" class="dg-cap">NO LEFTOVERS</text>
  <g v-click="3">
    <g class="dg-danger"><rect x="334" y="84" width="192" height="68" rx="4" style="fill:#fff"/></g>
    <text x="430" y="105" text-anchor="middle" class="dg-cap" style="fill:var(--dm-coral)">ANTHROPIC FOUND:</text>
    <text x="430" y="121" text-anchor="middle" style="font-size:14px;fill:var(--dm-coral)">reads git history</text>
    <text x="430" y="138" text-anchor="middle" style="font-size:14px;fill:var(--dm-coral)">from Trial 1</text>
  </g>
</svg></div>
