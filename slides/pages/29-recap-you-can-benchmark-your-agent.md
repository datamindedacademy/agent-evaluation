---
layout: default
outline: 29
tag: 'Many tasks'
clicks: 4
---

# Recap: you can benchmark your agent

<!--
So now you can answer does it work for your agent, not for one question.

[click] You build a test set from past incidents.

[click] You run it as a benchmark: every task, several trials, graded.

[click] And you freeze what moves: pin the versions, snapshot the data.

[click] Two trade-offs. Freezing makes runs comparable, but a frozen copy is less real than production. And more tasks cover more of what your agent does, but each one needs a reference, and references cost expert hours. Next: the benchmark says some tasks fail. Now what?
-->

<div class="mt-4">
  <DmRecap uid="r29" loop="broken" part="test" :n="$clicks" :rows="[['Build a test set from past incidents', ''], ['Run it as a benchmark', ': trials, graders, score'], ['Freeze what moves', ': pin, snapshot']]">
    <template #t1>
      <svg class="dg" viewBox="0 0 200 80">
        <rect v-for="i in [3, 2, 1, 0]" :key="i" :x="4 + i * 6" :y="8 + i * 6" width="56" height="42" rx="4" style="fill:var(--dm-navy);stroke:#fff;stroke-width:1.5"/>
        <path d="M72 40 H92" class="dg-line"/>
        <path d="M87 35 L93 40 L87 45" style="fill:none;stroke:var(--dm-navy);stroke-width:1.6"/>
        <g v-for="i in 4" :key="i" :transform="`translate(${100 + ((i - 1) % 2) * 50} ${6 + Math.floor((i - 1) / 2) * 36})`">
          <rect width="46" height="30" rx="3" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.6"/>
          <path d="M23 0 V30" style="stroke:var(--dm-purple);stroke-width:1"/>
          <rect x="29" y="9" width="12" height="5" rx="2.5" style="fill:#b3a7f2"/>
          <rect x="29" y="18" width="8" height="5" rx="2.5" style="fill:#b3a7f2"/>
        </g>
      </svg>
    </template>
    <template #t2>
      <svg class="dg" viewBox="0 0 200 80">
        <g v-for="r in 3" :key="r">
          <rect v-for="(ok, j) in [true, true, (r + 1) % 3 !== 0, true]" :key="j" :x="6 + j * 28" :y="6 + (r - 1) * 24" width="22" height="20" rx="3" :style="ok ? 'fill:var(--dm-navy)' : 'fill:#fff;stroke:#9b9ab0;stroke-width:1.6;stroke-dasharray:3 2'"/>
        </g>
        <path d="M122 40 H134" class="dg-line"/>
        <rect x="138" y="6" width="58" height="68" rx="6" style="fill:var(--dm-purple)"/>
        <text x="167" y="46" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">score</text>
      </svg>
    </template>
    <template #t3>
      <svg class="dg" viewBox="0 0 200 80">
        <rect x="4" y="4" width="146" height="72" rx="8" style="fill:none;stroke:var(--dm-navy);stroke-width:2;stroke-dasharray:6 4"/>
        <rect x="14" y="16" width="34" height="48" rx="4" style="fill:var(--dm-navy)"/>
        <rect v-for="k in 3" :key="k" x="58" :y="16 + (k - 1) * 18" width="80" height="12" rx="3" style="fill:var(--dm-surface);stroke:#d6d5df"/>
        <path d="M158 44 H196" style="stroke:var(--dm-coral);stroke-width:2.5"/>
        <text x="177" y="34" text-anchor="middle" style="font-size:14px;font-weight:700;fill:var(--dm-coral)">never</text>
      </svg>
    </template>
    <template #trade>
      <div class="rc-pair"><span><span class="rc-dim">frozen: </span>comparable</span><span class="rc-x i-ph-arrows-left-right" /><span>less real</span></div>
      <div class="rc-pair"><span><span class="rc-dim">more tasks: </span>more coverage</span><span class="rc-x i-ph-arrows-left-right" /><span>more references</span></div>
    </template>
  </DmRecap>
</div>
