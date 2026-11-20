---
layout: default
outline: 37
tag: 'Improve it'
clicks: 4
---

# Recap: you can improve without breaking

<!--
That's the rest of the loop.

[click] Why: you read the failed traces, note the first mistake in each, and count.

[click] Fix and check: you fix the kind of thing the trace points to, then check the hill climbed and the gate still holds.

[click] And you turn every failure users find into a new task.

[click] The trade-off is in where those tasks come from. Beta testers give you depth: a few people who tell you why. Production gives you breadth: everyone, but only what the traces show.
-->

<div class="mt-4">
  <DmRecap uid="r37" loop="better" :n="$clicks" :rows="[['Read failures, note the first mistake, count', ''], ['Fix what the trace points to', '; hill up, gate holds'], ['Every user failure becomes a task', '']]">
    <template #t1>
      <svg class="dg" viewBox="0 0 200 80">
        <g v-for="(f, i) in [0, 1, 0]" :key="i" :transform="`translate(${8 + i * 64} 4)`">
          <rect width="56" height="46" rx="4" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.4"/>
          <rect v-for="j in 4" :key="j" x="6" :y="5 + (j - 1) * 10" width="44" height="8" rx="2" :style="j - 1 === f ? 'fill:#fff;stroke:var(--dm-coral);stroke-width:2' : 'fill:var(--dm-surface)'"/>
        </g>
        <path d="M70 56 V76 M82 56 V76 M94 56 V76 M106 56 V76" style="stroke:var(--dm-purple);stroke-width:3;stroke-linecap:round" transform="translate(-4 0)"/>
        <path d="M62 74 L116 58" style="stroke:var(--dm-purple);stroke-width:3;stroke-linecap:round" transform="translate(-4 0)"/>
      </svg>
    </template>
    <template #t2>
      <svg class="dg" viewBox="0 0 200 80">
        <path d="M20 4 V20 M30 4 V20 M40 4 V20" style="stroke:var(--dm-purple);stroke-width:3;stroke-linecap:round"/>
        <path d="M30 24 V40" style="stroke:var(--dm-purple);stroke-width:2.5"/>
        <rect v-for="i in 4" :key="i" :x="4 + (i - 1) * 24" y="44" width="20" height="30" rx="3" :style="i === 1 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-surface);stroke:#d6d5df'"/>
        <path d="M104 74 C 114 74, 122 22, 134 22 C 146 22, 148 74, 154 74" style="fill:var(--dm-surface);stroke:var(--dm-muted);stroke-width:2"/>
        <circle cx="134" cy="14" r="6" style="fill:var(--dm-purple)"/>
        <path d="M100 74 H196" class="dg-line"/>
        <rect x="166" y="38" width="5" height="36" style="fill:var(--dm-navy)"/><rect x="188" y="38" width="5" height="36" style="fill:var(--dm-navy)"/><rect x="164" y="34" width="31" height="5" style="fill:var(--dm-navy)"/>
      </svg>
    </template>
    <template #t3>
      <svg class="dg" viewBox="0 0 200 80">
        <path d="M10 8 h62 a6 6 0 0 1 6 6 v22 a6 6 0 0 1 -6 6 h-8 l-6 14 l-4 -14 h-48 a6 6 0 0 1 -6 -6 v-22 a6 6 0 0 1 6 -6 z" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2"/>
        <rect x="16" y="18" width="46" height="6" rx="3" style="fill:#d6d5df"/><rect x="16" y="29" width="34" height="6" rx="3" style="fill:#d6d5df"/>
        <path d="M92 36 H112" class="dg-line"/>
        <path d="M107 31 L113 36 L107 41" style="fill:none;stroke:var(--dm-navy);stroke-width:1.6"/>
        <rect x="120" y="16" width="76" height="44" rx="4" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2"/>
        <path d="M158 16 V60" style="stroke:var(--dm-purple);stroke-width:1.2"/>
        <rect x="128" y="32" width="24" height="6" rx="3" style="fill:#b3a7f2"/><rect x="166" y="32" width="22" height="6" rx="3" style="fill:#b3a7f2"/><rect x="166" y="44" width="14" height="6" rx="3" style="fill:#b3a7f2"/>
      </svg>
    </template>
    <template #trade>
      <div class="rc-pair"><span><span class="rc-dim">beta testers: </span>depth, few people</span><span class="rc-x i-ph-arrows-left-right" /><span><span class="rc-dim">production: </span>breadth, everyone</span></div>
    </template>
  </DmRecap>
</div>
