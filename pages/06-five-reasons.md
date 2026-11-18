---
layout: default
outline: 6
tag: 'Measuring'
clicks: 5
---

# Five reasons an agent is hard to measure

<!--
Five reasons, each living in a box of the picture you just saw, and this is the one place we go through them. From here on I'll point back to them by their tags.

[click] One, in the outcome: only an expert can tell. Give the same answer to three reviewers, a researcher, a manager, a lawyer, and they don't agree: two say yes, one says no. There is often no single right reference. Think of a teacher with 6,000 essays: only an expert can mark them, experts are few and busy, and two markers don't always give the same mark.

[click] Two, in the input: you don't know the tasks. People can type anything, and the more they use the agent, the more new uses they find. Your test set is a guess at what they'll ask.

[click] Three, in the model: same input, different output. Run the same question three times and you can get A, A, B. Setting the temperature to zero doesn't fix it: Thinking Machines Lab sampled 1,000 completions at temperature zero from one model, same prompt, and got 80 different outputs. It's a flaky test you can't fix, because the randomness is part of the product.

[click] Four, in the environment: everything moves. In one week, new documents land on Monday, an API changes on Wednesday, a tool is renamed on Friday, and your score changes without a line of your code changing. The dashboard number that moved overnight because late data landed.

[click] Five, in the loop: errors compound. An agent is a chain of steps. Right 95% of the time per step sounds great; over ten steps it's about 60%, and a slip early on only shows as a wrong answer at the end. A pipeline of ten steps that each silently drop 5% of the rows. So how do you hold a system like that still long enough to measure it?
-->

<div class="grid grid-cols-5 gap-4 mt-8">
  <!-- one: only an expert can tell -->
  <div v-click="1">
    <div class="h7-tag"><DmHard kind="expert" wrap /></div>
    <div class="h7-box">OUTCOME</div>
    <div :class="{ 'dg-dim': $clicks > 1 }"><svg class="dg" viewBox="0 0 170 220">
      <rect x="45" y="6" width="80" height="54" rx="4" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/>
      <rect x="57" y="20" width="56" height="5" rx="2" style="fill:var(--dm-lilac)"/>
      <rect x="57" y="31" width="48" height="5" rx="2" style="fill:var(--dm-lilac)"/>
      <rect x="57" y="42" width="38" height="5" rx="2" style="fill:var(--dm-lilac)"/>
      <path d="M85 60 L30 100 M85 60 V100 M85 60 L140 100" style="stroke:var(--dm-lilac);stroke-width:1.6;fill:none"/>
      <g v-for="x in [30, 85, 140]" :key="x" :transform="`translate(${x} 124) scale(1.4)`" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
      <text x="30" y="188" text-anchor="middle" style="font-size:28px;font-weight:700">✓</text>
      <text x="85" y="188" text-anchor="middle" style="font-size:28px;font-weight:700;fill:var(--dm-purple)">✗</text>
      <text x="140" y="188" text-anchor="middle" style="font-size:28px;font-weight:700">✓</text>
    </svg></div>
  </div>
  <!-- two: you don't know the tasks -->
  <div v-click="2">
    <div class="h7-tag"><DmHard kind="tasks" wrap /></div>
    <div class="h7-box">INPUT</div>
    <div :class="{ 'dg-dim': $clicks > 2 }"><svg class="dg" viewBox="0 0 170 220">
      <ellipse cx="85" cy="118" rx="82" ry="86" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.6;stroke-dasharray:5 4"/>
      <text x="85" y="22" text-anchor="middle" style="font-size:16px;fill:var(--dm-muted)">real use</text>
      <text v-for="(q, i) in [[50, 62], [96, 54], [134, 84], [72, 98], [116, 116], [148, 136], [100, 160], [130, 182], [40, 84], [28, 120]]" :key="i" :x="q[0]" :y="q[1]" text-anchor="middle" style="font-size:19px;font-weight:700;fill:#c4c3d0">?</text>
      <rect x="14" y="132" width="76" height="56" rx="4" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/>
      <text x="52" y="154" text-anchor="middle" style="font-size:15px">test set</text>
      <circle v-for="x in [30, 46, 62, 78]" :key="x" :cx="x" cy="172" r="4.5" style="fill:var(--dm-navy)"/>
    </svg></div>
  </div>
  <!-- three: same input, different output -->
  <div v-click="3">
    <div class="h7-tag"><DmHard kind="answers" wrap /></div>
    <div class="h7-box">MODEL</div>
    <div :class="{ 'dg-dim': $clicks > 3 }"><svg class="dg" viewBox="0 0 170 220">
      <defs>
        <marker id="arr-06" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
      </defs>
      <rect x="4" y="88" width="56" height="44" rx="4" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/>
      <text x="32" y="117" text-anchor="middle" style="font-size:19px;font-weight:700">Q</text>
      <path v-for="d in ['M60 110 L114 58', 'M60 110 H114', 'M60 110 L114 162']" :key="d" :d="d" style="stroke:var(--dm-navy);stroke-width:1.6;fill:none" marker-end="url(#arr-06)"/>
      <circle cx="140" cy="50" r="20" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/><text x="140" y="57" text-anchor="middle" style="font-size:19px;font-weight:700">A</text>
      <circle cx="140" cy="110" r="20" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.6"/><text x="140" y="117" text-anchor="middle" style="font-size:19px;font-weight:700">A</text>
      <circle cx="140" cy="170" r="20" style="fill:var(--dm-purple)"/><text x="140" y="177" text-anchor="middle" style="font-size:19px;font-weight:700;fill:#fff">B</text>
      <text x="32" y="156" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">same</text>
      <text x="32" y="176" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">question</text>
      <text x="140" y="214" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">3 runs</text>
    </svg></div>
  </div>
  <!-- four: everything moves -->
  <div v-click="4">
    <div class="h7-tag"><DmHard kind="moves" wrap /></div>
    <div class="h7-box">ENVIRONMENT</div>
    <div :class="{ 'dg-dim': $clicks > 4 }"><svg class="dg" viewBox="0 0 170 220">
      <path d="M22 26 V206" style="stroke:var(--dm-lilac);stroke-width:3"/>
      <circle v-for="y in [76, 156]" :key="y" cx="22" :cy="y" r="5" style="fill:var(--dm-lilac)"/>
      <g v-for="(d, i) in [['MON', 'new docs'], ['WED', 'API change'], ['FRI', 'tool renamed']]" :key="d[0]">
        <circle cx="22" :cy="36 + i * 80" r="9" style="fill:var(--dm-purple)"/>
        <text x="42" :y="30 + i * 80" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;letter-spacing:0.12em;fill:var(--dm-muted)">{{ d[0] }}</text>
        <text x="42" :y="52 + i * 80" style="font-size:17px">{{ d[1] }}</text>
      </g>
    </svg></div>
  </div>
  <!-- five: errors compound -->
  <div v-click="5">
    <div class="h7-tag"><DmHard kind="steps" wrap /></div>
    <div class="h7-box">THE LOOP</div>
    <div :class="{ 'dg-dim': $clicks > 5 }"><svg class="dg" viewBox="0 0 170 220">
      <text x="85" y="56" text-anchor="middle" style="font-size:20px;font-weight:700">95% each</text>
      <path d="M13 100 H157" style="stroke:var(--dm-lilac);stroke-width:2"/>
      <circle v-for="i in 10" :key="i" :cx="13 + (i - 1) * 16" cy="100" r="6" :style="i === 2 || i === 10 ? 'fill:var(--dm-coral)' : 'fill:var(--dm-navy)'"/>
      <text x="13" y="128" style="font-size:14px;fill:var(--dm-muted)">step 1</text>
      <text x="157" y="128" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">10</text>
      <text x="85" y="176" text-anchor="middle" style="font-size:22px;font-weight:700;fill:var(--dm-purple)">→ about 60%</text>
    </svg></div>
  </div>
</div>

<style>
.h7-tag { height: 3.4rem; display: flex; align-items: flex-start; }
.h7-box { margin: 0.1rem 0 0.5rem 0.2rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; color: var(--dm-muted); }
.h7-tag :deep(.dm-hard) { font-size: 0.92rem; }
</style>
