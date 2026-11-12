---
layout: default
tag: 'Does it work? · the grader'
outline: 32
clicks: 3
---

# A model as judge

<!--
One step up the ladder: some things code can't check. Is the answer grounded in the papers it cites, or did it add a method none of them describes? For that we use a model judge: a second model that reads the answer and the sources and gives a verdict. It works if you ask it the right way.

[click] Ask for pass or fail, not a score from 1 to 5. Think of the hired marker: ask for 1 to 5 and you get the safe 3. A model does the same, and Monday's 3 is not Friday's 3.

[click] One judge per thing you check. Grounded, answers the question, clear: three yes-or-no judges tell you which one failed, where one prompt asking all three gets you a muddy answer.

[click] And let the judge say "unknown". A marker who can write "can't tell, ask the teacher" beats a coin flip, and the unknowns go to a person.
-->

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-solid"><rect x="0" y="0" width="330" height="56" rx="3"/></g>
  <text x="16" y="34" style="font-size:18px;font-weight:700;fill:#fff">Grounded in the papers it cites?</text>
  <g v-click="1"><g :class="{ 'dg-dim': $clicks >= 2 }">
    <g style="fill:var(--dm-muted)">
      <text x="400" y="38" style="font-size:24px;fill:var(--dm-muted)">1</text><text x="436" y="38" style="font-size:24px;fill:var(--dm-muted)">2</text><text x="472" y="38" style="font-size:24px;fill:var(--dm-muted)">3</text><text x="508" y="38" style="font-size:24px;fill:var(--dm-muted)">4</text><text x="544" y="38" style="font-size:24px;fill:var(--dm-muted)">5</text>
    </g>
    <path d="M390 29 H568" style="stroke:var(--dm-muted);stroke-width:2.5" fill="none"/>
    <g class="dg-node"><rect x="620" y="8" width="104" height="40" rx="3"/><rect x="736" y="8" width="104" height="40" rx="3"/></g>
    <text x="672" y="34" text-anchor="middle" style="font-size:15px;font-weight:700;letter-spacing:0.08em">PASS</text>
    <text x="788" y="34" text-anchor="middle" style="font-size:15px;font-weight:700;letter-spacing:0.08em">FAIL</text>
  </g></g>
  <g v-click="2">
    <g class="dg-node"><rect x="0" y="86" width="270" height="140" rx="3"/><rect x="295" y="86" width="270" height="140" rx="3"/><rect x="590" y="86" width="270" height="140" rx="3"/></g>
    <text x="16" y="110" class="dg-cap" style="font-size:11px">JUDGE</text><text x="311" y="110" class="dg-cap" style="font-size:11px">JUDGE</text><text x="606" y="110" class="dg-cap" style="font-size:11px">JUDGE</text>
    <text x="16" y="142" style="font-size:19px;font-weight:700">Grounded?</text><text x="311" y="142" style="font-size:19px;font-weight:700">Answers the question?</text><text x="606" y="142" style="font-size:19px;font-weight:700">Clear?</text>
    <g style="font-size:12px;font-weight:700;letter-spacing:0.08em">
      <rect x="16" y="166" width="66" height="32" rx="3" fill="#fff" style="stroke:var(--dm-navy)"/><text x="49" y="187" text-anchor="middle">PASS</text>
      <rect x="90" y="166" width="66" height="32" rx="3" fill="#fff" style="stroke:var(--dm-navy)"/><text x="123" y="187" text-anchor="middle">FAIL</text>
      <rect x="311" y="166" width="66" height="32" rx="3" fill="#fff" style="stroke:var(--dm-navy)"/><text x="344" y="187" text-anchor="middle">PASS</text>
      <rect x="385" y="166" width="66" height="32" rx="3" fill="#fff" style="stroke:var(--dm-navy)"/><text x="418" y="187" text-anchor="middle">FAIL</text>
      <rect x="606" y="166" width="66" height="32" rx="3" fill="#fff" style="stroke:var(--dm-navy)"/><text x="639" y="187" text-anchor="middle">PASS</text>
      <rect x="680" y="166" width="66" height="32" rx="3" fill="#fff" style="stroke:var(--dm-navy)"/><text x="713" y="187" text-anchor="middle">FAIL</text>
    </g>
  </g>
  <g v-click="3">
    <g style="font-size:12px;font-weight:700;letter-spacing:0.08em">
      <rect x="164" y="166" width="94" height="32" rx="3" fill="#fff" stroke="var(--dm-purple)" stroke-dasharray="4 3"/><text x="211" y="187" text-anchor="middle" style="fill:var(--dm-purple)">UNKNOWN</text>
      <rect x="459" y="166" width="94" height="32" rx="3" fill="#fff" stroke="var(--dm-purple)" stroke-dasharray="4 3"/><text x="506" y="187" text-anchor="middle" style="fill:var(--dm-purple)">UNKNOWN</text>
      <rect x="754" y="166" width="94" height="32" rx="3" fill="#fff" stroke="var(--dm-purple)" stroke-dasharray="4 3"/><text x="801" y="187" text-anchor="middle" style="fill:var(--dm-purple)">UNKNOWN</text>
    </g>
    <path d="M211 200 C 211 280, 360 290, 404 290" class="dg-line-soft" style="stroke-width:1.4" marker-end="url(#arr-29)"/>
    <path d="M506 200 C 506 250, 440 260, 430 268" class="dg-line-soft" style="stroke-width:1.4" marker-end="url(#arr-29)"/>
    <path d="M801 200 C 801 280, 520 290, 456 290" class="dg-line-soft" style="stroke-width:1.4" marker-end="url(#arr-29)"/>
    <g transform="translate(430 290)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="430" y="322" text-anchor="middle" class="dg-note" style="font-size:14px">a person</text>
  </g>
</svg>
