---
layout: default
outline: 24
tag: 'Better or worse?'
clicks: 3
---

# Was it your change, or the world?

<!--
Fourth station: better or worse? On Monday a task failed. On Friday, after your fix, it passes. Looks fixed. But think of a dashboard number that moved overnight: before you celebrate, you ask what changed.

[click] Two things changed. You changed the agent. And the world moved on its own: new documents, a changed API. Which one fixed it?

[click] So freeze, as the principle said: pin each version of the agent to a commit, snapshot the environment, and run both versions on the same snapshot.

[click] Several times each, because one run proves nothing. Old fails, new passes, same data: your change did it. And write down what each run cost: two versions with the same score can differ a lot in cost, and you only see it if you recorded it.
-->

<!-- before click 2: the timeline and the two causes; from click 2 they give way (v-if) to pin, repeat and snapshot at full size -->
<div v-if="$clicks < 2" class="mt-3" style="max-width: 40rem">
<svg class="dg" viewBox="0 0 480 150">
  <!-- before and after -->
  <path d="M40 48 H440" class="dg-line"/>
  <text x="40" y="20" text-anchor="middle" class="dg-cap" style="font-size:13px">MON</text>
  <circle cx="40" cy="48" r="14" style="fill:var(--dm-coral)"/>
  <text x="40" y="54" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✗</text>
  <text x="26" y="84" style="font-size:14px;fill:var(--dm-coral)">fails</text>
  <text x="440" y="20" text-anchor="middle" class="dg-cap" style="font-size:13px">FRI</text>
  <circle cx="440" cy="48" r="14" style="fill:var(--dm-navy)"/>
  <text x="440" y="54" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">✓</text>
  <text x="454" y="84" text-anchor="end" style="font-size:14px;fill:var(--dm-navy)">passes</text>
  <!-- what changed in between -->
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <rect x="10" y="100" width="225" height="48" rx="4" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="22" y="119" class="dg-cap" style="font-size:13px">AGENT</text>
    <text x="22" y="139" style="font-size:14px;fill:var(--dm-purple)">your fix</text>
    <rect x="245" y="100" width="225" height="48" rx="4" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="257" y="119" class="dg-cap" style="font-size:13px">WORLD</text>
    <text x="257" y="139" style="font-size:14px;fill:var(--dm-purple)">new documents</text>
  </g>
</svg>
</div>

<div v-else class="grid gap-x-10 mt-6 items-start" style="grid-template-columns: 1.9fr 1fr">
<svg class="dg" viewBox="0 0 480 120">
  <!-- pin: both versions by commit (hashes illustrative) -->
  <text x="0" y="16" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">PIN</text>
  <text x="0" y="56" style="font-size:16px;font-weight:700">old</text>
  <text x="40" y="56" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">agent@a3f9c21</text>
  <text x="0" y="104" style="font-size:16px;font-weight:700">new</text>
  <text x="40" y="104" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">agent@e71b04d</text>
  <!-- repeat: several runs each (marks illustrative) -->
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="187" y="16" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">REPEAT</text>
    <g v-for="(x, i) in [200, 234, 268]" :key="i">
      <circle :cx="x" cy="51" r="13" style="fill:var(--dm-coral)"/>
      <text :x="x" y="57" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">✗</text>
      <circle :cx="x" cy="99" r="13" style="fill:var(--dm-navy)"/>
      <text :x="x" y="105" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">✓</text>
    </g>
    <text x="292" y="57" style="font-size:16px;fill:var(--dm-muted)">…</text>
    <text x="292" y="105" style="font-size:16px;fill:var(--dm-muted)">…</text>
    <text x="320" y="57" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">fails</text>
    <text x="320" y="105" style="font-size:16px;font-weight:700;fill:var(--dm-navy)">passes</text>
  </g>
</svg>

<div style="margin-top: 0.4rem">
  <div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; color: var(--dm-muted)">SNAPSHOT · SAME FOR BOTH</div>
  <div class="mt-2 px-4 py-2 text-center" style="border: 1.5px solid var(--dm-purple); border-radius: 999px; background: var(--dm-authentic); color: var(--dm-purple); font-family: ui-monospace, Menlo, monospace; font-size: 16px">env@snapshot</div>
</div>
</div>
