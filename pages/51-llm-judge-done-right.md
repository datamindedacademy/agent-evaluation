---
layout: default
outline: 51
tag: 'Judging: code, LLM or human'
---

# A good judge answers <span class="dm-accent">yes or no</span>

<!--
Some things code can't check. Is this answer grounded in the papers it cites? For those we use an LLM judge: a second model that reads the answer and gives a verdict, pass or fail. It works, if you ask it the right way.

[click] Ask for pass or fail, not a score from 1 to 5. Give a person a five-point scale and they pick the safe 3. A model does the same, and the 3s of Monday are not the 3s of Friday.

[click] One judge per question. "Is it accurate, complete and polite?" in one prompt gets you a muddy answer; three yes or no judges tell you which one failed.

[click] And let the judge say "Unknown". Like a referee who can say "I couldn't see it", it's better than a coin flip. Unknown goes to a human. You don't have to build these from scratch: next, a library that ships them ready-made.
-->

<svg class="dg" viewBox="0 0 860 290">
  <g v-click>
    <g>
      <text x="40" y="52" style="font-size:24px;fill:var(--dm-muted)">1</text><text x="90" y="52" style="font-size:24px;fill:var(--dm-muted)">2</text><text x="140" y="52" style="font-size:24px;fill:var(--dm-muted)">3</text><text x="190" y="52" style="font-size:24px;fill:var(--dm-muted)">4</text><text x="240" y="52" style="font-size:24px;fill:var(--dm-muted)">5</text>
    </g>
    <path d="M28 44 H262" style="stroke:var(--dm-muted);stroke-width:2.5" fill="none"/>
    <g class="dg-node"><rect x="420" y="26" width="100" height="40" rx="3"/><rect x="540" y="26" width="100" height="40" rx="3"/></g>
    <text x="470" y="52" text-anchor="middle" class="dg-cap" style="font-size:12px">PASS</text>
    <text x="590" y="52" text-anchor="middle" class="dg-cap" style="font-size:12px">FAIL</text>
  </g>
  <g v-click>
    <g class="dg-node">
      <rect x="20" y="110" width="260" height="170" rx="3"/><rect x="300" y="110" width="260" height="170" rx="3"/><rect x="580" y="110" width="260" height="170" rx="3"/>
    </g>
    <text x="36" y="134" class="dg-cap">JUDGE</text><text x="316" y="134" class="dg-cap">JUDGE</text><text x="596" y="134" class="dg-cap">JUDGE</text>
    <g>
      <text x="36" y="172" style="font-size:20px;font-weight:700">Grounded?</text><text x="316" y="172" style="font-size:20px;font-weight:700">Complete?</text><text x="596" y="172" style="font-size:20px;font-weight:700">Polite?</text>
    </g>
    <!-- chips: PASS, FAIL; the verdict is filled -->
    <g style="font-size:11px;font-weight:700;letter-spacing:0.08em">
      <rect x="36" y="206" width="60" height="30" rx="3" fill="var(--dm-navy)"/><text x="66" y="226" text-anchor="middle" style="fill:#fff">PASS</text>
      <rect x="104" y="206" width="60" height="30" rx="3" fill="#fff" style="stroke:var(--dm-muted)"/><text x="134" y="226" text-anchor="middle" style="fill:var(--dm-muted)">FAIL</text>
      <rect x="316" y="206" width="60" height="30" rx="3" fill="#fff" style="stroke:var(--dm-muted)"/><text x="346" y="226" text-anchor="middle" style="fill:var(--dm-muted)">PASS</text>
      <rect x="384" y="206" width="60" height="30" rx="3" fill="var(--dm-coral)"/><text x="414" y="226" text-anchor="middle" style="fill:#fff">FAIL</text>
      <rect x="596" y="206" width="60" height="30" rx="3" fill="var(--dm-navy)"/><text x="626" y="226" text-anchor="middle" style="fill:#fff">PASS</text>
      <rect x="664" y="206" width="60" height="30" rx="3" fill="#fff" style="stroke:var(--dm-muted)"/><text x="694" y="226" text-anchor="middle" style="fill:var(--dm-muted)">FAIL</text>
    </g>
  </g>
  <g v-click>
    <g style="font-size:11px;font-weight:700;letter-spacing:0.08em">
      <rect x="172" y="206" width="92" height="30" rx="3" fill="#fff" stroke="var(--dm-purple)" stroke-dasharray="4 3"/><text x="218" y="226" text-anchor="middle" style="fill:var(--dm-purple)">UNKNOWN</text>
      <rect x="452" y="206" width="92" height="30" rx="3" fill="#fff" stroke="var(--dm-purple)" stroke-dasharray="4 3"/><text x="498" y="226" text-anchor="middle" style="fill:var(--dm-purple)">UNKNOWN</text>
      <rect x="732" y="206" width="92" height="30" rx="3" fill="#fff" stroke="var(--dm-purple)" stroke-dasharray="4 3"/><text x="778" y="226" text-anchor="middle" style="fill:var(--dm-purple)">UNKNOWN</text>
    </g>
    <g>
      <text x="218" y="262" text-anchor="middle" style="font-size:12px;font-weight:700;fill:var(--dm-purple)">→ human</text><text x="498" y="262" text-anchor="middle" style="font-size:12px;font-weight:700;fill:var(--dm-purple)">→ human</text><text x="778" y="262" text-anchor="middle" style="font-size:12px;font-weight:700;fill:var(--dm-purple)">→ human</text>
    </g>
  </g>
</svg>

<div v-click="3" class="flex items-center justify-center gap-3 text-sm" style="color: var(--dm-muted)"><img src="/tools/deepeval.svg" alt="DeepEval" style="height: 1.3rem" /> ready-made judges, next slide</div>
