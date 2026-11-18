---
layout: default
outline: 28
practice: true
clicks: 4
---

# How one team did it: the knowledge agent

<!--
From here on, everything is what our team really did, with one agent: you'll see the IN PRACTICE label on every slide. A large organisation had a problem most of you will recognise: what they know is buried in slide decks, publications, project reports, HR data. Ask "who has worked on this topic before?" and the answer exists, somewhere, in a deck nobody remembers.

[click] So we built an agent you can talk to about all of it: the knowledge agent. About 6,000 employees use it, and it searches about 100,000 documents, and counting. It only reads: it searches documents and queries data, read-only. [speaker: confirm about 6,000 users and about 100,000 documents are current, and that it still only reads]

[click] The goal: one real complaint, once round the loop. And we didn't build every slice at once: start small and cheap, and add the next check when a hole asks for it. Where we stood: the first slice, automated tests, existed as a benchmark on one tool.

[click] The second, beta tester sessions with our employees, is where we learned most.

[click] The third, A/B testing in production, we don't run yet. [speaker: confirm the status of each slice] The complaint came out of the second slice, so first, where the team started: with the tools.
-->

<!-- the scene gives way at click 2 to the cheese at full size, one slice and its status per click -->
<div v-if="$clicks < 2" style="margin-top: 0.4rem">
<svg class="dg mx-auto" viewBox="0 0 470 310" style="max-height: 22rem">
  <defs>
    <marker id="arr-28" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arr-28b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- an employee asks the question nobody can answer -->
  <path d="M12 6 h374 a12 12 0 0 1 12 12 v34 a12 12 0 0 1 -12 12 h-322 l-18 26 l-4 -26 h-30 a12 12 0 0 1 -12 -12 v-34 a12 12 0 0 1 12 -12 z" style="fill:var(--dm-surface)"/>
  <text x="199" y="42" text-anchor="middle" style="font-size:18px;font-weight:700">Who has worked on this topic before?</text>
  <g transform="translate(40 150) scale(2.2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <!-- the documents: a grey stack on the right -->
  <g style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2">
    <rect x="374" y="118" width="92" height="76" rx="6"/>
    <rect x="364" y="128" width="92" height="76" rx="6"/>
    <rect x="354" y="138" width="92" height="76" rx="6"/>
  </g>
  <g style="stroke:var(--dm-lilac);stroke-width:4;stroke-linecap:round">
    <path d="M370 160 H430 M370 176 H430 M370 192 H414"/>
  </g>
  <text x="408" y="242" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">Decks · publications</text>
  <text x="408" y="262" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">reports · HR data</text>
  <!-- click 1: the knowledge agent between the employees and the documents, and the figures -->
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <path d="M70 158 H94" style="stroke:var(--dm-purple);stroke-width:3;fill:none" marker-end="url(#arr-28)"/>
    <rect x="100" y="128" width="218" height="60" rx="10" style="fill:var(--dm-navy)"/>
    <foreignObject x="110" y="140" width="36" height="36"><div class="ka-fo"><i class="i-ph-books-bold"/></div></foreignObject>
    <text x="152" y="164" style="font-size:18px;font-weight:700;fill:#fff">Knowledge agent</text>
    <path d="M320 158 H348" style="stroke:var(--dm-navy);stroke-width:3;fill:none" marker-end="url(#arr-28b)"/>
    <text x="0" y="302" style="font-size:20px;font-weight:700">About 6,000 users</text>
    <text x="470" y="302" text-anchor="end" style="font-size:20px;font-weight:700">About 100,000 documents</text>
  </g>
</svg>
</div>

<DmCheese v-else uid="28" :show="$clicks - 1" :tones="['navy', 'violet', 'dashed']" style="max-height: 25rem; margin-top: -0.4rem">
  <g v-for="(s, i) in [
      { x: 145, name: 'AUTOMATED TESTS', line: 'a benchmark on one tool', cap: 'var(--dm-navy)', fill: 'var(--dm-navy)' },
      { x: 430, name: 'BETA TESTER SESSIONS', line: 'with employees', cap: 'var(--dm-purple)', fill: 'var(--dm-purple)' },
      { x: 715, name: 'PRODUCTION', line: 'A/B tests: not yet', cap: 'var(--dm-muted)', fill: 'var(--dm-muted)' },
    ]" :key="s.name" :style="{ opacity: $clicks - 1 > i ? 1 : 0, transition: 'opacity 0.4s' }">
    <text :x="s.x" y="240" text-anchor="middle" class="dg-cap" :style="`font-size:16px;font-weight:700;fill:${s.cap}`">{{ s.name }}</text>
    <text :x="s.x" y="270" text-anchor="middle" :style="`font-size:20px;font-weight:700;fill:${s.fill}`">{{ s.line }}</text>
  </g>
</DmCheese>

<style>
.ka-fo { display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; font-size: 30px; color: #fff; }
</style>
