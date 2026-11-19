---
layout: default
outline: 15
tag: 'One run'
clicks: 4
---

# Recap: you can read one run

<!--
Where are we? Still on the first question, does it work, and we can now look at one run properly.

[click] You run the same question several times, because one run is one sample.

[click] You record every run as a trace and read the steps, so you find the first slip, not just the wrong answer.

[click] And you write down with an expert what counts as right: a reference.

[click] The trade-off: references cost expert hours. But without them, nobody can say whether a run passed, so this is the cost you can't skip. Next: checking many runs against those references without reading each one yourself.
-->

<div class="mt-4">
  <DmRecap uid="r15" loop="broken" :n="$clicks" :rows="[['Run it several times', ': one run is one sample'], ['Read the trace', ': find the first slip'], ['Write a reference with an expert', '']]">
    <template #t1>
      <svg class="dg" viewBox="0 0 200 80">
        <g v-for="(ok, i) in [true, true, false, true]" :key="i" :transform="`translate(${10 + i * 20} ${4 + i * 17})`">
          <rect width="124" height="24" rx="3" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.6"/>
          <rect v-for="k in 4" :key="k" :x="8 + (k - 1) * 20" y="8" width="8" height="8" :style="k === 3 && !ok ? 'fill:#fff;stroke:#9b9ab0;stroke-dasharray:2 2' : 'fill:var(--dm-navy)'"/>
          <path :d="ok ? 'M96 12 l5 5 l9 -10' : 'M98 7 l10 10 M108 7 l-10 10'" :style="'fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke:' + (ok ? 'var(--dm-navy)' : 'var(--dm-coral)')"/>
        </g>
      </svg>
    </template>
    <template #t2>
      <svg class="dg" viewBox="0 0 200 80">
        <rect x="4" y="24" width="62" height="32" rx="5" style="fill:#fff"/>
        <rect x="4" y="24" width="62" height="32" rx="5" style="fill:#e2e1ea"/>
        <circle cx="66" cy="24" r="8" style="fill:var(--dm-coral)"/>
        <path d="M66 40 C 78 40, 78 40, 90 40" class="dg-line-soft"/>
        <rect x="92" y="4" width="104" height="72" rx="4" style="fill:none;stroke:var(--dm-purple);stroke-width:2"/>
        <rect v-for="j in 4" :key="j" x="100" :y="8 + (j - 1) * 17" width="88" height="13" rx="2" :style="j === 2 ? 'fill:#fff;stroke:var(--dm-coral);stroke-width:2.5' : 'fill:var(--dm-surface);stroke:var(--dm-navy);stroke-width:1.2'"/>
      </svg>
    </template>
    <template #t3>
      <svg class="dg" viewBox="0 0 200 80">
        <rect x="6" y="6" width="118" height="68" rx="6" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2"/>
        <rect x="18" y="18" width="70" height="8" rx="4" style="fill:var(--dm-purple)"/>
        <rect v-for="(w, j) in [90, 70, 80]" :key="j" x="18" :y="34 + j * 12" :width="w" height="7" rx="3.5" style="fill:#b3a7f2"/>
        <g transform="translate(162 34) scale(1.7)" style="fill:var(--dm-navy)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
        <path d="M150 62 l5 5 l9 -10" style="fill:none;stroke:var(--dm-purple);stroke-width:3;stroke-linecap:round;stroke-linejoin:round"/>
      </svg>
    </template>
    <template #trade>
      <div class="rc-pair"><span class="rc-dim">References cost expert hours</span><span class="rc-x i-ph-arrows-left-right" /><span>Without them you can't grade</span></div>
    </template>
  </DmRecap>
</div>
