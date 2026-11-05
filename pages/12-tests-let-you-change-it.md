---
layout: default
outline: 12
tag: Why agents are hard to evaluate
atlas: true
clicks: 4
---

# Tests are what let you <span class="dm-accent">change it</span>

<!--
So it varies, it moves, and it compounds. It's tempting to skip testing, ship it, and let the users tell you. Here's where that ends.

[click] Someone reports a problem, you fix it, and something that used to work quietly breaks. Nobody notices.

[click] Until the day users say "it got worse". And nobody can check, because nobody measured what "better" was. The researcher's complaint is a small version of this.

[click] Tests are the way out, and they do more than catch breakage: evaluation is how you make the agent better. Think of a recipe you want to tweak. You can only tell whether the extra salt helped if you taste the same dish the same way. Atlas will keep changing: a new tool, new kinds of documents, a new model. So you change one thing and run the same tests. Then two questions: did it get better where I aimed, and does everything that worked still work? If both answers are yes, you ship. If either is no, you find out before the users do.

[click] Without that, every feature is a leap of faith, and the team slows down because everyone is afraid to touch anything. How to build those tests is the rest of the module.
-->

<svg class="dg mt-4" viewBox="0 0 860 330">
  <defs>
    <marker id="arr-13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arr-13c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <g :class="$clicks >= 3 ? 'dg-dim' : ''" transform="translate(0 -30) scale(0.75)">
    <g v-if="$clicks >= 1">
      <g class="dg-node"><rect x="60" y="40" width="170" height="52" rx="3"/><text x="145" y="72" text-anchor="middle" style="font-size:15px">Fix one thing</text></g>
      <g class="dg-node"><rect x="60" y="130" width="170" height="52" rx="3"/><text x="145" y="162" text-anchor="middle" style="font-size:15px">Break another</text></g>
      <path d="M230 66 C 290 66, 290 156, 236 156" class="dg-line" marker-end="url(#arr-13)"/>
      <path d="M60 156 C 10 156, 10 66, 54 66" class="dg-line" marker-end="url(#arr-13)"/>
    </g>
    <g v-if="$clicks >= 2">
      <path d="M292 110 H 400" class="dg-line" marker-end="url(#arr-13)"/>
      <g class="dg-node"><rect x="404" y="82" width="190" height="52" rx="26"/><text x="499" y="114" text-anchor="middle" style="font-size:15px">"It got worse"</text></g>
      <path d="M596 108 H 636" class="dg-line" style="stroke:var(--dm-coral)"/>
      <text x="644" y="114" style="font-size:18px;font-weight:700;fill:var(--dm-coral)">Nobody can check</text>
    </g>
  </g>
  <g v-if="$clicks >= 3" transform="translate(0 130)">
    <g class="dg-node"><rect x="0" y="70" width="150" height="52" rx="3"/><text x="75" y="102" text-anchor="middle" style="font-size:15px">Change one thing</text></g>
    <path d="M152 96 H182" class="dg-line" marker-end="url(#arr-13)"/>
    <g class="dg-node"><rect x="186" y="70" width="170" height="52" rx="3"/><text x="271" y="102" text-anchor="middle" style="font-size:15px">Run the same tests</text></g>
    <path d="M358 86 C 380 86, 380 40, 402 40" class="dg-line" marker-end="url(#arr-13)"/>
    <path d="M358 106 C 380 106, 380 152, 402 152" class="dg-line" marker-end="url(#arr-13)"/>
    <text x="410" y="46" style="font-size:16px;font-weight:700"><tspan style="fill:var(--dm-green)">✓ </tspan>Better where I aimed?</text>
    <text x="410" y="158" style="font-size:16px;font-weight:700"><tspan style="fill:var(--dm-green)">✓ </tspan>Nothing else broke?</text>
    <path d="M640 40 C 668 40, 668 90, 686 90" class="dg-line"/>
    <path d="M640 152 C 668 152, 668 102, 686 102" class="dg-line"/>
    <g class="dg-node"><rect x="688" y="72" width="90" height="48" rx="24"/><text x="733" y="101" text-anchor="middle" style="font-size:14px">both yes?</text></g>
    <path d="M780 96 H806" class="dg-line" marker-end="url(#arr-13)"/>
    <text x="810" y="102" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">Ship</text>
    <path d="M733 122 V186 H75 V126" style="stroke:var(--dm-coral);stroke-width:1.8;fill:none;stroke-dasharray:6 5" marker-end="url(#arr-13c)"/>
    <text x="404" y="180" text-anchor="middle" style="font-size:14px;fill:var(--dm-coral)">no: fix it first</text>
  </g>
</svg>

<div class="mt-2" :class="$clicks >= 4 ? '' : 'invisible'" style="font-size:1.25rem;font-weight:700;color:var(--dm-purple)">No tests, no safe change</div>
