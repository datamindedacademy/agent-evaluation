---
layout: default
outline: 57
tag: 'Judging: code, LLM or human'
---

# One run is not a <span class="dm-accent">result</span>

<!--
We changed Atlas: call the old version v13 and the new one v14, and one answer is fixed. Is v14 really better? Run the same question five times on v13 and it passes 3 times.

[click] Run v13 again, the same version, and it passes 4 times. Nothing changed, and we got a gap. That is non-determinism, the A, A, B from the first section: repeat what you can't hold still. On SWE-bench Verified, a single run's pass rate varies by 2.2 to 6.0 points for the same agent, from luck alone.

[click] Now v14 gets 4 out of 5 against v13's 3 out of 5. Is that a fix? Here is the rule: if you can get this gap by re-running the same version, it is noise. So you repeat. And once you repeat, how do you count?
-->

<svg class="dg" viewBox="0 0 860 280">
  <text x="20" y="22" class="dg-cap">QUESTION A</text>
  <text x="840" y="22" text-anchor="end" class="dg-cap" style="fill:var(--dm-muted)">EXAMPLE</text>
  <!-- row 1: v13 first batch, 3 passes -->
  <text x="20" y="80" style="font-size:15px;font-weight:700">v13, first batch</text>
  <g v-for="(p, i) in [1, 1, 0, 1, 0]" :key="'a' + i">
    <rect :x="200 + i * 64" y="52" width="56" height="44" rx="3" fill="#fff" stroke="var(--dm-muted)"/>
    <text :x="228 + i * 64" y="82" text-anchor="middle" :style="p ? 'font-size:22px;font-weight:700;fill:var(--dm-green)' : 'font-size:22px;font-weight:700;fill:var(--dm-coral)'">{{ p ? '✓' : '✗' }}</text>
  </g>
  <text x="524" y="80" class="dg-note">3/5</text>
  <g v-click>
    <text x="20" y="150" style="font-size:15px;font-weight:700">v13, again</text>
    <g v-for="(p, i) in [1, 1, 1, 0, 1]" :key="'b' + i">
      <rect :x="200 + i * 64" y="122" width="56" height="44" rx="3" fill="#fff" stroke="var(--dm-muted)"/>
      <text :x="228 + i * 64" y="152" text-anchor="middle" :style="p ? 'font-size:22px;font-weight:700;fill:var(--dm-green)' : 'font-size:22px;font-weight:700;fill:var(--dm-coral)'">{{ p ? '✓' : '✗' }}</text>
    </g>
    <text x="524" y="150" class="dg-note">4/5</text>
    <path d="M556 58 H566 V158 H556" class="dg-line"/>
    <text x="576" y="112" style="font-size:13px;font-weight:700;fill:var(--dm-purple)">Same version,</text>
    <text x="576" y="128" style="font-size:13px;font-weight:700;fill:var(--dm-purple)">gap of 1</text>
  </g>
  <g v-click>
    <text x="20" y="220" style="font-size:15px;font-weight:700">v14</text>
    <g v-for="(p, i) in [1, 1, 1, 1, 0]" :key="'c' + i">
      <rect :x="200 + i * 64" y="192" width="56" height="44" rx="3" fill="#fff" stroke="var(--dm-muted)"/>
      <text :x="228 + i * 64" y="222" text-anchor="middle" :style="p ? 'font-size:22px;font-weight:700;fill:var(--dm-green)' : 'font-size:22px;font-weight:700;fill:var(--dm-coral)'">{{ p ? '✓' : '✗' }}</text>
    </g>
    <text x="524" y="220" class="dg-note">4/5</text>
    <path d="M730 74 H740 V214 H730" class="dg-line"/>
    <text x="750" y="140" style="font-size:13px;font-weight:700;fill:var(--dm-purple)">Same gap:</text>
    <text x="750" y="156" style="font-size:13px;font-weight:700;fill:var(--dm-purple)">noise</text>
  </g>
</svg>
