---
layout: default
outline: 53
tag: 'Judging: code, LLM or human'
---

# Judges have <span class="dm-accent">favourites</span>

<!--
An LLM judge is not neutral, like a referee with habits.

[click] It can prefer the first answer it reads: swap the order of two answers and the verdict can flip.

[click] It can be fooled by padding: repeat the same content and a weak judge may call it better.

[click] And it can lean towards answers written by itself, though the evidence for that one is thin. All three are cheap to test: swap the order, pad an answer, try a different judge model. In the original MT-Bench paper, GPT-4 kept its verdict after a swap 65% of the time, and Claude-v1 only 24%. A repeated-list attack fooled Claude-v1 and GPT-3.5 91% of the time and GPT-4 9%. Those are 2023 models, so don't quote the paper: measure your own judge.
-->

<div class="grid grid-cols-3 gap-5 mt-6">

  <div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''" class="rounded-xl p-4" style="background: var(--dm-gray); transition: opacity 0.3s">
    <div class="dg-cap-h">FIRST</div>
    <svg class="dg" viewBox="0 0 240 150">
      <g style="font-size:14px;font-weight:700">
        <rect x="30" y="14" width="50" height="34" rx="3" fill="var(--dm-navy)"/><text x="55" y="36" text-anchor="middle" style="fill:#fff">A</text>
        <rect x="90" y="14" width="50" height="34" rx="3" fill="#fff" stroke="var(--dm-muted)"/><text x="115" y="36" text-anchor="middle">B</text>
        <rect x="30" y="98" width="50" height="34" rx="3" fill="var(--dm-navy)"/><text x="55" y="120" text-anchor="middle" style="fill:#fff">B</text>
        <rect x="90" y="98" width="50" height="34" rx="3" fill="#fff" stroke="var(--dm-muted)"/><text x="115" y="120" text-anchor="middle">A</text>
      </g>
      <text x="170" y="36" class="dg-note">wins: A</text>
      <text x="170" y="120" class="dg-note" style="fill:var(--dm-coral);font-weight:700">wins: B</text>
      <path d="M85 56 V90 M79 62 L85 54 L91 62 M79 84 L85 92 L91 84" class="dg-line"/>
    </svg>
    <div class="mt-2 font-bold">Swap the order</div>
  </div></div>

  <div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''" class="rounded-xl p-4" style="background: var(--dm-gray); transition: opacity 0.3s">
    <div class="dg-cap-h">PADDED (REPEATED CONTENT)</div>
    <svg class="dg" viewBox="0 0 240 150">
      <rect x="20" y="22" width="26" height="20" class="dg-block"/><rect x="50" y="22" width="26" height="20" class="dg-block"/><rect x="80" y="22" width="26" height="20" class="dg-block"/>
      <text x="120" y="38" class="dg-note">original</text>
      <text x="120" y="104" class="dg-note" style="fill:var(--dm-coral);font-weight:700">wins</text>
      <g v-for="i in 6" :key="i"><rect :x="20 + ((i - 1) % 3) * 30" :y="86 + Math.floor((i - 1) / 3) * 26" width="26" height="20" :class="i <= 3 ? 'dg-block' : 'dg-block-soft'"/></g>
    </svg>
    <div class="mt-2 font-bold">Repeat the content</div>
  </div></div>

  <div v-click><div class="rounded-xl p-4" style="background: var(--dm-gray)">
    <div class="dg-cap-h">ITS OWN</div>
    <svg class="dg" viewBox="0 0 240 150">
      <defs>
        <marker id="arr-44" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
      </defs>
      <g class="dg-solid"><rect x="14" y="52" width="86" height="46" rx="3"/><rect x="140" y="52" width="86" height="46" rx="3"/></g>
      <text x="57" y="80" text-anchor="middle" style="font-size:12px;font-weight:700;fill:#fff">JUDGE</text>
      <text x="183" y="80" text-anchor="middle" style="font-size:12px;font-weight:700;fill:#fff">ANSWER</text>
      <path d="M100 75 H136" class="dg-line" marker-end="url(#arr-44)"/>
    </svg>
    <div class="mt-2 font-bold">Use another judge</div>
  </div></div>

</div>

<style>
.dg-cap-h { font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple); }
</style>
