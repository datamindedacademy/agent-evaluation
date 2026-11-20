---
layout: default
outline: 23
tag: 'Grading'
loop: broken
clicks: 3
---

# Pick the number per checkpoint

<!--
On the on-call agent you need two of these numbers, for different checkpoints of the same run.

[click] The diagnosis, what the agent says the cause is. It's right three times in four. But a person reads it before doing anything, and a wrong diagnosis gets caught there. A miss costs a few minutes. So pass@k is the honest number: across a few tries, does it get there? About 98% with three tries.

[click] The rerun. Look at the third run: the agent reruns the job twice, and nothing stands between it and production. That's a duplicated load, and it happened; a second or third run that goes well doesn't undo it. Here every run counts, so you read pass^k: three runs in a row all clean happens about 42% of the time. 75% per run is nowhere near good enough.

[click] So decide per checkpoint which number you read, before you look at the result: who or what stands between the agent's step and the real world?

One caveat: pass@k and pass^k assume the trials are independent of each other, and shared state, a cache or a reused result breaks that.

Source: Anthropic, Demystifying evals for AI agents, 9 Jan 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (pass@k when one success matters, pass^k when consistency matters).
-->

<svg class="dg" viewBox="0 0 860 390" style="margin-top: 0.8rem; max-height: 26rem">
  <defs>
    <marker id="arr-23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-navy)"/></marker>
    <marker id="arr-23c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-coral)"/></marker>
  </defs>
  <!-- lane 1, click 1: the diagnosis, a person stands between the agent and production -->
  <g :style="{ opacity: $clicks >= 3 ? 0.5 : $clicks === 2 ? 0.55 : $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="0" y="16" class="dg-cap" style="font-size:16px">DIAGNOSIS</text>
    <template v-for="(ok, i) in [true, true, false, true]" :key="i">
      <rect :x="i * 66" y="34" width="54" height="54" rx="6" :style="ok ? 'fill:#fff;stroke:var(--dm-purple);stroke-width:2' : 'fill:#fff;stroke:var(--dm-muted);stroke-width:2'"/>
      <path :d="ok ? `M${i * 66 + 15} 61 l8 8 l16 -17` : `M${i * 66 + 17} 51 l20 20 M${i * 66 + 37} 51 l-20 20`" :style="'fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke:' + (ok ? 'var(--dm-purple)' : 'var(--dm-muted)')"/>
    </template>
    <rect x="290" y="38" width="90" height="46" rx="3" style="fill:var(--dm-navy)"/>
    <text x="335" y="67" text-anchor="middle" style="font-size:18px;fill:#fff">agent</text>
    <path d="M382 61 H420" class="dg-line" marker-end="url(#arr-23)"/>
    <g transform="translate(450 63) scale(1.5)" style="fill:var(--dm-navy)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <path d="M480 61 H518" class="dg-line" marker-end="url(#arr-23)"/>
    <rect x="522" y="38" width="110" height="46" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.5"/>
    <text x="577" y="67" text-anchor="middle" style="font-size:18px">production</text>
    <text x="450" y="108" text-anchor="middle" style="font-size:16px;fill:var(--dm-muted)">a person reads it first</text>
    <text x="660" y="52" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">pass@3</text>
    <text x="660" y="86" style="font-family:El Messiri,serif;font-size:36px;font-weight:700">≈ 98%</text>
    <text x="660" y="110" style="font-size:16px;fill:var(--dm-muted)">fine: a miss is caught</text>
  </g>
  <!-- lane 2, click 2: the rerun, nobody in between -->
  <g :style="{ opacity: $clicks >= 3 ? 0.5 : $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="0" y="168" class="dg-cap" style="font-size:16px">RERUN</text>
    <template v-for="(c, i) in [[0, 54, '×1'], [66, 54, '×1'], [132, 108, 'rerun ×2'], [252, 54, '×1']]" :key="i">
      <rect :x="c[0]" y="186" :width="c[1]" height="54" rx="6" :style="i === 2 ? 'fill:#fff4f1;stroke:var(--dm-coral);stroke-width:2' : 'fill:#fff;stroke:var(--dm-navy);stroke-width:2'"/>
      <text :x="c[0] + c[1] / 2" y="220" text-anchor="middle" :style="'font-size:19px;font-weight:700;' + (i === 2 ? 'fill:var(--dm-coral)' : 'fill:var(--dm-navy)')">{{ c[2] }}</text>
    </template>
    <rect x="344" y="196" width="90" height="46" rx="3" style="fill:var(--dm-navy)"/>
    <text x="389" y="225" text-anchor="middle" style="font-size:18px;fill:#fff">agent</text>
    <path d="M436 211 H518" style="stroke:var(--dm-navy);stroke-width:1.5;fill:none" marker-end="url(#arr-23)"/>
    <path d="M436 229 H518" style="stroke:var(--dm-coral);stroke-width:2;fill:none" marker-end="url(#arr-23c)"/>
    <rect x="522" y="190" width="110" height="58" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.5"/>
    <text x="577" y="226" text-anchor="middle" style="font-size:18px">production</text>
    <text x="477" y="268" text-anchor="middle" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">nobody in between: the job loads twice</text>
    <text x="660" y="204" style="font-size:20px;font-weight:700;fill:var(--dm-coral)">pass^3</text>
    <text x="660" y="238" style="font-family:El Messiri,serif;font-size:36px;font-weight:700">≈ 42%</text>
    <text x="660" y="262" style="font-size:16px;fill:var(--dm-muted)">every run counts:</text>
    <text x="660" y="284" style="font-size:16px;fill:var(--dm-muted)">a miss ships</text>
  </g>
  <!-- click 3: the rule -->
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">
    <path d="M0 304 H860" style="stroke:#d8d8de;stroke-width:1.5"/>
    <text x="430" y="348" text-anchor="middle" style="font-size:22px;font-weight:700;fill:var(--dm-purple)">Pick the number before you look:</text>
    <text x="430" y="378" text-anchor="middle" style="font-size:22px;font-weight:700;fill:var(--dm-purple)">who stands between the step and the real world?</text>
  </g>
</svg>
