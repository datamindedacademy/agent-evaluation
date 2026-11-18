---
layout: default
outline: 34
tag: 'Improve it'
loop: broken
clicks: 2
---

# Green tests, and users still find the bug

<!--
Everything is green, and then a user finds a bug. It happens to the best. In September 2025 Anthropic published a postmortem: users had been reporting worse answers for weeks.

[click] In their words: "The evaluations we ran simply didn't capture the degradation users were reporting." Your tests only check the tasks you thought of. You don't know the tasks.

[click] That's the gate from the last slide, all green, and the users are on the other side of it, still seeing worse answers.

Source: Anthropic, A postmortem of three recent issues, 17 Sep 2025, https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues ("In early August, a number of users began reporting degraded responses"; "The evaluations we ran simply didn't capture the degradation users were reporting").
-->

<div class="flex items-center gap-10 mt-4">
  <figure class="src34" :style="{ marginLeft: $clicks >= 1 ? '0' : '28%' }">
    <div class="crop34" style="aspect-ratio: 640 / 62"><img src="/incidents/49-postmortem.png" alt="" style="top: -40.3%" /></div>
    <div class="crop34" style="aspect-ratio: 640 / 140; margin-top: 0.5rem"><img src="/incidents/49-postmortem.png" alt="" style="top: -464.3%" /></div>
    <figcaption style="font-size: 0.8rem">Anthropic, A postmortem of three recent issues, 17 Sep 2025</figcaption>
  </figure>
  <div v-click="1" class="quote34">
    <p>“The evaluations we ran simply didn’t capture the degradation users were reporting.”</p>
    <p class="punch34">You don’t know the tasks</p>
  </div>
</div>

<div v-click="2" style="width: 72%; margin: 0.6rem auto 0">
<svg class="dg" viewBox="0 0 860 150">
  <!-- the gate from slide 31, now all green -->
  <path d="M0 126 H860" class="dg-line"/>
  <rect x="402" y="26" width="10" height="100" style="fill:var(--dm-navy)"/>
  <rect x="478" y="26" width="10" height="100" style="fill:var(--dm-navy)"/>
  <rect x="396" y="20" width="98" height="10" rx="3" style="fill:var(--dm-navy)"/>
  <g v-for="x in [40, 100, 160, 220, 280, 340, 445]" :key="x">
    <circle :cx="x" cy="108" r="11" style="fill:#2e9e5b"/>
    <path :d="`M${x - 5} 108 l3.5 3.5 l6 -7`" style="fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round"/>
  </g>
  <text x="190" y="82" text-anchor="middle" style="font-size:22px;font-weight:700;fill:#2e9e5b">Our tests: all green</text>
  <g transform="translate(556 100) scale(1.9)" style="fill:var(--dm-navy)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="590" y="104" style="font-size:22px;font-weight:700;fill:var(--dm-coral)">Users: worse answers</text>
</svg>
</div>

<style>
.src34 { width: 42%; flex: none; margin: 0; transition: margin-left 0.6s cubic-bezier(0.16, 1, 0.3, 1); }
.src34 .crop34 { position: relative; overflow: hidden; background: #faf9f5; border-radius: 4px; box-shadow: 0 4px 14px rgba(8, 6, 53, 0.14); }
.src34 .crop34 img { position: absolute; display: block; width: 225%; left: -62.5%; max-width: none; }
.src34 figcaption { margin-top: 0.5rem; font-size: 0.9rem; color: var(--dm-muted); }
.quote34 p { margin: 0; font-size: 2rem; line-height: 1.25; font-weight: 700; color: var(--dm-navy); }
.quote34 .punch34 { margin-top: 1rem; font-size: 1.5rem; color: var(--dm-purple); }
</style>
