---
layout: default
outline: 60
tag: What's underneath, and the tools
atlas: true
---

# We fixed it... or did we?

<!--
Remember the Tuesday question from the first section: was it your change, or the world? Here it is for real. Back to the researcher who said the answer misses the 2023 paper. On 18 August it missed it. On 12 September it found both. Looks fixed.

[click] But look at what happened in between.

[click] We changed the agent: we added a "compare papers" skill, which was our fix.

[click] And the sources changed too: 80 new papers, re-chunked, because ingestion ran as usual. That's the environment box moving, while we changed the agent box. Two things moved. It's like a recipe that tasted better, and you changed the oven and the flour on the same day. Which one fixed it?
-->

<svg class="dg mt-8" viewBox="0 0 860 260">
  <line x1="80" y1="110" x2="780" y2="110" class="dg-line"/>
  <text x="80" y="62" text-anchor="middle" class="dg-cap">18 AUG</text>
  <circle cx="80" cy="110" r="24" style="fill: var(--dm-coral)"/>
  <text x="80" y="119" text-anchor="middle" style="font-size:24px;font-weight:700;fill:#fff">✗</text>
  <text x="80" y="160" text-anchor="middle" style="font-size:15px">Misses the 2023 paper</text>
  <text x="780" y="62" text-anchor="middle" class="dg-cap">12 SEP</text>
  <circle cx="780" cy="110" r="24" style="fill: var(--dm-green)"/>
  <text x="780" y="119" text-anchor="middle" style="font-size:24px;font-weight:700;fill:#fff">✓</text>
  <text x="780" y="160" text-anchor="middle" style="font-size:15px">Found both papers</text>
  <g v-click>
    <text x="430" y="40" text-anchor="middle" style="font-size:17px;font-weight:700">Between these dates, two things changed</text>
  </g>
  <g v-click>
    <circle cx="300" cy="110" r="7" style="fill: var(--dm-purple)"/>
    <text x="300" y="156" text-anchor="middle" class="dg-cap">AGENT</text>
    <text x="300" y="180" text-anchor="middle" style="font-size:15px">+ a “compare papers” skill</text>
    <text x="300" y="200" text-anchor="middle" class="dg-note">our fix</text>
  </g>
  <g v-click>
    <circle cx="560" cy="110" r="7" style="fill: var(--dm-muted)"/>
    <text x="560" y="156" text-anchor="middle" class="dg-cap" style="fill: var(--dm-muted)">SOURCES</text>
    <text x="560" y="180" text-anchor="middle" style="font-size:15px">+80 papers, re-chunked</text>
    <text x="560" y="200" text-anchor="middle" class="dg-note">ingestion ran as usual</text>
  </g>
</svg>
