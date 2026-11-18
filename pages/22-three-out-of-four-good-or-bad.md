---
layout: default
outline: 22
tag: 'Grading'
loop: broken
clicks: 3
---

# Three out of four: good or bad?

<!--
Back to trials. You run our question several times and three in four pass. Good or bad? It depends on which number you read, and there are three.

[click] The **average**: count the passes and divide by the trials, 3 of 4, 0.75. It answers "how often does a single run work?", and it's the number you use to compare two versions of your agent.

[click] **pass@k**: the chance that at least one of k tries passes. Easiest to compute from the other side: with 75% per run, one try misses with 0.25, all three miss with 0.25 cubed, about 0.016. One minus that is about 98%. Read it when a person looks at the answers and picks the good one, or when a retry is cheap and harmless.

[click] **pass^k**, "pass to the k": the chance that all k tries pass. 0.75 three times over, about 0.42. Read it when every run has to be right, because every run acts on something real. Same runs, three numbers; what's at stake when a run goes wrong decides which one you read.

Source: Anthropic, Demystifying evals for AI agents, 9 Jan 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (pass@k and pass^k; the 75% per trial, three trials, about 42% example). 1 − 0.25³ ≈ 98% and 0.75³ ≈ 42% are our arithmetic.
-->

<svg class="dg" viewBox="0 0 860 392" style="margin-top: 0.6rem; max-height: 26rem">
  <!-- one row per number, computed from trials; the newest row is full strength, earlier rows recede -->
  <template v-for="(r, i) in [
    { name: 'Average', def: 'share of runs that pass', trials: [true, true, false, true], a: '3 passes ÷ 4 trials = 0.75', b: '', n: '75%', when: 'compare two versions' },
    { name: 'pass@3', def: 'at least one of 3 passes', trials: [false, false, false], a: 'all 3 miss: 0.25 × 0.25 × 0.25 = 0.016, so 1 − 0.016 = 0.98', b: '', n: '≈ 98%', when: 'a person picks, or a retry is cheap' },
    { name: 'pass^3', def: 'all 3 pass', trials: [true, true, true], a: 'all 3 pass: 0.75 × 0.75 × 0.75 = 0.42', b: '', n: '≈ 42%', when: 'every run acts on something real' }
  ]" :key="r.name">
    <g :transform="`translate(0 ${i * 128})`" :style="{ opacity: i === 0 || $clicks >= i + 1 ? ($clicks > i + 1 ? 0.55 : 1) : 0, transition: 'opacity 0.3s' }">
      <!-- trials -->
      <template v-for="(ok, j) in r.trials" :key="j">
        <rect :x="j * 56" y="8" width="46" height="46" rx="6" :style="'stroke-width:2;' + (ok ? ($clicks >= i + 1 ? 'fill:var(--dm-purple);stroke:var(--dm-purple)' : 'fill:#fff;stroke:var(--dm-purple)') : 'fill:#fff;stroke:var(--dm-coral)')"/>
        <path :d="ok ? `M${j * 56 + 12} 31 l8 8 l14 -16` : `M${j * 56 + 14} 22 l18 18 M${j * 56 + 32} 22 l-18 18`" :style="'fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke:' + (ok ? ($clicks >= i + 1 ? '#fff' : 'var(--dm-purple)') : 'var(--dm-coral)')"/>
      </template>
      <!-- name and definition, shown from its click on -->
      <g :style="{ opacity: $clicks >= i + 1 ? 1 : 0, transition: 'opacity 0.3s' }">
        <text x="300" y="30" :style="'font-size:26px;font-weight:700;fill:' + ($clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-muted)')">{{ r.name }}</text>
        <text x="300" y="54" style="font-size:16px;fill:var(--dm-muted)">{{ r.def }}</text>
        <text x="0" y="86" style="font-size:21px;font-weight:700">{{ r.a }}</text>
        <text x="860" y="52" text-anchor="end" :style="'font-family:El Messiri,serif;font-size:50px;font-weight:700;fill:' + ($clicks === i + 1 ? 'var(--dm-navy)' : 'var(--dm-muted)')">{{ r.n }}</text>
        <text x="0" y="118" style="font-size:18px;fill:var(--dm-muted)">Read it when <tspan style="font-weight:700;fill:var(--dm-navy)">{{ r.when }}</tspan></text>
      </g>
    </g>
  </template>
  <text v-if="$clicks === 0" x="300" y="39" style="font-size:22px;font-weight:700">3 of 4 trials pass</text>
</svg>
