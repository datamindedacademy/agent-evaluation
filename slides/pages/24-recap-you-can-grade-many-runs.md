---
layout: default
outline: 24
tag: 'Grading'
clicks: 4
---

# Recap: you can grade many runs

<!--
Still on does it work, and now you can grade runs without reading each one.

[click] You pick a grader per checkpoint: what you look at, and who looks.

[click] Where code can't judge, a model judge, checked against a person.

[click] And you read the number that fits the stakes: average, pass@k or pass^k.

[click] The trade-offs: code is cheap but only checks what you can write down; a model judge is flexible but has to be checked; a person is accurate but slow. And more trials cost more runs, but tell you more. Next: from one task to your whole agent.
-->

<div class="mt-4">
  <DmRecap uid="r24" loop="broken" part="grader" :n="$clicks" :rows="[['Pick a grader per checkpoint', ': what × who'], ['A model judge where code can\'t', ', checked against a person'], ['Read the number the stakes call for', '']]">
    <template #t1>
      <svg class="dg" viewBox="0 0 200 80">
        <g v-for="i in 4" :key="i">
          <rect :x="4 + (i - 1) * 49" y="6" width="42" height="26" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/>
          <circle :cx="25 + (i - 1) * 49" cy="6" r="4" style="fill:var(--dm-navy)"/>
          <path :d="`M${25 + (i - 1) * 49} 32 V44`" :style="i === 4 ? 'stroke:var(--dm-purple);stroke-width:2' : 'stroke:var(--dm-navy);stroke-width:2'"/>
          <rect :x="4 + (i - 1) * 49" y="44" width="42" height="30" rx="4" :style="i === 4 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-navy)'"/>
        </g>
      </svg>
    </template>
    <template #t2>
      <svg class="dg" viewBox="0 0 200 80">
        <rect x="6" y="22" width="76" height="36" rx="6" style="fill:var(--dm-purple)"/>
        <text x="44" y="46" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">model</text>
        <path d="M86 40 H116" class="dg-line"/>
        <path d="M110 34 L118 40 L110 46" style="fill:none;stroke:var(--dm-navy);stroke-width:1.6"/>
        <g transform="translate(148 38) scale(1.9)" style="fill:var(--dm-navy)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
        <path d="M172 52 l5 5 l9 -10" style="fill:none;stroke:var(--dm-purple);stroke-width:3;stroke-linecap:round;stroke-linejoin:round"/>
      </svg>
    </template>
    <template #t3>
      <svg class="dg" viewBox="0 0 200 80">
        <g v-for="(ok, i) in [true, true, false, true]" :key="i">
          <rect :x="6 + i * 30" y="6" width="24" height="24" rx="4" :style="ok ? 'fill:var(--dm-purple)' : 'fill:#fff;stroke:#9b9ab0;stroke-width:2'"/>
          <path :d="ok ? `M${12 + i * 30} 18 l5 5 l8 -9` : `M${12 + i * 30} 12 l12 12 M${24 + i * 30} 12 l-12 12`" :style="'fill:none;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round;stroke:' + (ok ? '#fff' : 'var(--dm-coral)')"/>
        </g>
        <g v-for="(c, i) in ['avg', 'pass@k', 'pass^k']" :key="c" :transform="`translate(${[4, 52, 118][i]} 44)`">
          <rect :width="[44, 62, 62][i]" height="28" rx="14" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/>
          <text :x="[44, 62, 62][i] / 2" y="19" text-anchor="middle" style="font-size:13px;font-weight:700;fill:var(--dm-navy)">{{ c }}</text>
        </g>
      </svg>
    </template>
    <template #trade>
      <div class="grid gap-6" style="grid-template-columns: 1fr 1.2fr 1fr 1.7fr">
        <div><div class="rc-cap">CODE</div>cheap · narrow</div>
        <div><div class="rc-cap">MODEL</div>flexible · check it</div>
        <div><div class="rc-cap">PERSON</div>accurate · slow</div>
        <div><div class="rc-cap">MORE TRIALS</div><span style="white-space: nowrap">more cost, <span class="rc-dim">more certainty</span></span></div>
      </div>
    </template>
  </DmRecap>
</div>
