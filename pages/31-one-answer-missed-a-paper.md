---
layout: default
outline: 31
tag: 'Does it work?'
practice: true
clicks: 2
---

# One answer missed a paper

<!--
One of the rows in that sheet is the one we read next. An employee asked the knowledge agent to compare the methods in our papers from 2023 to 2025. It answered with one method, from a 2024 paper, and said no others exist.

[click] She co-wrote the 2023 paper. Her verdict: "Misses the 2023 paper".

[click] Who else could have caught it? Not us, the engineers: we don't know their papers. Not a model judge: it can't see a paper the agent never found. Not our benchmark: it never had this question. Only her: only an expert can tell, as it happens.
-->

<svg class="dg mt-2" viewBox="0 0 860 388" style="max-height: 25rem">
  <!-- her question and the agent's answer (state 01) -->
  <g transform="translate(46 60) scale(2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <path d="M110 24 h640 a14 14 0 0 1 14 14 v44 a14 14 0 0 1 -14 14 h-640 a14 14 0 0 1 -14 -14 v-20 l-16 -6 l16 -6 v-12 a14 14 0 0 1 14 -14 z" style="fill:var(--dm-purple)"/>
  <text x="120" y="68" style="font-size:21px;fill:#fff">Compare the methods in our papers from 2023 to 2025</text>
  <path d="M234 116 h486 a14 14 0 0 1 14 14 v12 l16 6 l-16 6 v20 a14 14 0 0 1 -14 14 h-486 a14 14 0 0 1 -14 -14 v-44 a14 14 0 0 1 14 -14 z" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2"/>
  <text x="244" y="160" style="font-size:21px">One method, from a 2024 paper. No others exist.</text>
  <foreignObject x="784" y="104" width="56" height="56"><div style="display:flex;align-items:center;justify-content:center;width:56px;height:56px;font-size:44px;color:var(--dm-navy)"><i class="i-ph-books-bold"/></div></foreignObject>
  <text x="812" y="182" text-anchor="middle" class="dg-note" style="font-size:15px">Knowledge agent</text>

  <!-- click 1: her verdict -->
  <g v-click="1" transform="translate(0 204)">
    <g transform="translate(46 70) scale(2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="46" y="128" text-anchor="middle" class="dg-note" style="font-size:16px">she co-wrote</text>
    <text x="46" y="148" text-anchor="middle" class="dg-note" style="font-size:16px">the 2023 paper</text>
    <path d="M110 34 h340 a14 14 0 0 1 14 14 v44 a14 14 0 0 1 -14 14 h-340 a14 14 0 0 1 -14 -14 v-20 l-16 -6 l16 -6 v-12 a14 14 0 0 1 14 -14 z" style="fill:#fff;stroke:var(--dm-coral);stroke-width:3"/>
    <path d="M122 60 L140 78 M140 60 L122 78" style="stroke:var(--dm-coral);stroke-width:4;stroke-linecap:round"/>
    <text x="154" y="78" style="font-size:22px;font-weight:700">Misses the 2023 paper</text>
  </g>

  <!-- click 2: who else could have caught it -->
  <g v-click="2">
    <text x="540" y="260" class="dg-cap" style="font-size:13px;font-weight:700;fill:var(--dm-muted)">WHO COULD HAVE CAUGHT IT?</text>
    <g v-for="(w, i) in ['Engineers', 'Model judge', 'Benchmark']" :key="w">
      <text x="540" :y="288 + i * 26" style="font-size:18px;fill:var(--dm-muted)">{{ w }}</text>
      <text x="690" :y="288 + i * 26" style="font-size:18px;font-weight:700;fill:var(--dm-muted)">✗</text>
    </g>
    <line x1="540" y1="354" x2="710" y2="354" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
    <text x="540" y="372" style="font-size:19px;font-weight:700;fill:var(--dm-purple)">The employee</text>
    <text x="690" y="372" style="font-size:19px;font-weight:700;fill:var(--dm-purple)">✓</text>
  </g>
</svg>
