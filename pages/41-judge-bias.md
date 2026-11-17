---
layout: default
outline: 41
tag: 'Backup'
clicks: 4
---

# Model judges are biased

<!--
A model judge is not neutral. It's a marker with habits, the same marker who gives the safe 3 when you ask for 1 to 5.

[click] It can prefer the first answer it reads: swap the order of two answers and the verdict can flip.

[click] It can be fooled by padding: repeat the same content and a weak judge may call it better.

[click] And it may lean towards answers written by itself, but that one is suspected, not shown: the authors of MT-Bench, a 2023 study of models as judges, say their data can't determine it.

[click] All three are cheap to test: swap the order, pad an answer, try a different judge model. In the original MT-Bench paper, GPT-4 kept its verdict after a swap 65% of the time, and Claude-v1 only 24%. A repeated-list attack fooled Claude-v1 and GPT-3.5 91% of the time and GPT-4 9%. Those are 2023 models, so don't reuse these numbers for today's judges: measure your own, the same way you test it against people's grades.
-->

<div class="grid grid-cols-3 gap-5 mt-6">

  <div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''" class="rounded-xl p-4" style="background: var(--dm-gray); transition: opacity 0.3s">
    <div class="dg-cap-h">FIRST</div>
    <svg class="dg" viewBox="0 0 240 150">
      <g style="font-size:17px;font-weight:700">
        <rect x="30" y="14" width="50" height="34" rx="3" fill="var(--dm-navy)"/><text x="55" y="36" text-anchor="middle" style="fill:#fff">A</text>
        <rect x="90" y="14" width="50" height="34" rx="3" fill="#fff" stroke="var(--dm-muted)"/><text x="115" y="36" text-anchor="middle">B</text>
        <rect x="30" y="98" width="50" height="34" rx="3" fill="var(--dm-navy)"/><text x="55" y="120" text-anchor="middle" style="fill:#fff">B</text>
        <rect x="90" y="98" width="50" height="34" rx="3" fill="#fff" stroke="var(--dm-muted)"/><text x="115" y="120" text-anchor="middle">A</text>
      </g>
      <text x="170" y="36" class="dg-note" style="font-size:16px">wins: A</text>
      <text x="170" y="120" class="dg-note" style="font-size:16px;fill:var(--dm-coral);font-weight:700">wins: B</text>
      <path d="M85 56 V90 M79 62 L85 54 L91 62 M79 84 L85 92 L91 84" class="dg-line"/>
    </svg>
    <div class="mt-2 font-bold">Swap the order</div>
  </div></div>

  <div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''" class="rounded-xl p-4" style="background: var(--dm-gray); transition: opacity 0.3s">
    <div class="dg-cap-h">PADDED</div>
    <svg class="dg" viewBox="0 0 240 150">
      <rect x="20" y="22" width="26" height="20" class="dg-block"/><rect x="50" y="22" width="26" height="20" class="dg-block"/><rect x="80" y="22" width="26" height="20" class="dg-block"/>
      <text x="120" y="38" class="dg-note" style="font-size:16px">original</text>
      <text x="120" y="104" class="dg-note" style="font-size:16px;fill:var(--dm-coral);font-weight:700">wins</text>
      <g v-for="i in 6" :key="i"><rect :x="20 + ((i - 1) % 3) * 30" :y="86 + Math.floor((i - 1) / 3) * 26" width="26" height="20" :class="i <= 3 ? 'dg-block' : 'dg-block-soft'"/></g>
    </svg>
    <div class="mt-2 font-bold">Repeat the content</div>
  </div></div>

  <div v-click><div :class="$clicks > 3 ? 'dg-dim' : ''" class="rounded-xl p-4" style="background: var(--dm-gray); transition: opacity 0.3s">
    <div class="dg-cap-h">ITS OWN</div>
    <svg class="dg" viewBox="0 0 240 150">
      <defs>
        <marker id="arr-67" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
      </defs>
      <g class="dg-node"><rect x="10" y="40" width="90" height="40" rx="3"/></g>
      <text x="55" y="65" text-anchor="middle" style="font-size:15px;font-weight:700">ANSWER</text>
      <g class="dg-solid"><rect x="140" y="40" width="90" height="40" rx="3"/><text x="185" y="65" text-anchor="middle" style="font-size:15px;font-weight:700">JUDGE</text></g>
      <path d="M138 60 H104" class="dg-line" marker-end="url(#arr-67)"/>
      <text x="120" y="30" text-anchor="middle" class="dg-note" style="font-size:14px">grades</text>
      <text x="55" y="100" text-anchor="middle" class="dg-note" style="font-size:13px">written by model X</text>
      <text x="185" y="100" text-anchor="middle" class="dg-note" style="font-size:13px">run on model X</text>
      <path d="M55 108 V116 H185 V108" class="dg-line" style="stroke: var(--dm-muted)"/>
      <text x="120" y="138" text-anchor="middle" class="dg-note" style="font-size:16px">same model</text>
    </svg>
    <div class="mt-2 font-bold">Use another judge</div>
  </div></div>

</div>

<div v-click class="mt-6 text-center text-2xl font-bold" style="color: var(--dm-purple)">Measure your own judge</div>

<style>
.dg-cap-h { font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
