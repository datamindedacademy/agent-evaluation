---
layout: default
outline: 3
tag: 'Intro'
practice: true
clicks: 4
---

# The knowledge agent

<!--
Our team really built this one. A large organisation had a problem most of you will recognise: what they know is buried, in slide decks, publications, project reports, HR data.

[click] Ask "who has worked on this topic before?" and the answer exists, somewhere, in a deck nobody remembers.

[click] So we built an agent you can talk to about all of it. From here on I'll call it the knowledge agent. The employees wanted to find relevant information, easily. About 6,000 of them use it.

[click] And it searches about 100,000 documents, and counting. This is not a demo anymore. [speaker: confirm about 6,000 users and about 100,000 documents are current, and that "not a demo anymore" still holds]

[click] Which means nobody can read every answer. So after a change, you can't just read the answers to see whether it got better. And this agent has both situations from a moment ago: some answers users aren't happy with, and a team that wants it to do more.
-->

<svg class="dg" viewBox="0 0 860 330" style="max-height: 19rem">
  <defs>
    <marker id="arr-03" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arr-03b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- the documents: a grey stack on the right -->
  <g style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2">
    <rect x="642" y="118" width="120" height="96" rx="6"/>
    <rect x="630" y="130" width="120" height="96" rx="6"/>
    <rect x="618" y="142" width="120" height="96" rx="6"/>
  </g>
  <g style="stroke:var(--dm-lilac);stroke-width:4;stroke-linecap:round">
    <path d="M638 168 H718 M638 186 H718 M638 204 H698"/>
  </g>
  <text x="684" y="272" text-anchor="middle" style="font-size:17px;fill:var(--dm-muted)">Decks · publications · reports · HR data</text>
  <!-- click 1: an employee asks the question nobody can answer -->
  <g v-click>
    <g transform="translate(92 150) scale(2.4)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <path d="M32 18 h356 a12 12 0 0 1 12 12 v34 a12 12 0 0 1 -12 12 h-264 l-22 26 l-2 -26 h-68 a12 12 0 0 1 -12 -12 v-34 a12 12 0 0 1 12 -12 z" style="fill:var(--dm-surface)"/>
    <text x="210" y="54" text-anchor="middle" style="font-size:18px;font-weight:700">Who has worked on this topic before?</text>
  </g>
  <!-- click 2: the knowledge agent between the employees and the documents -->
  <g v-click>
    <path d="M140 170 H320" style="stroke:var(--dm-purple);stroke-width:3;fill:none" marker-end="url(#arr-03)"/>
    <rect x="328" y="134" width="222" height="72" rx="10" style="fill:var(--dm-navy)"/>
    <foreignObject x="344" y="152" width="36" height="36"><div class="ka-fo"><i class="i-ph-books-bold"/></div></foreignObject>
    <text x="388" y="177" style="font-size:18px;font-weight:700;fill:#fff">Knowledge agent</text>
    <path d="M552 170 H606" style="stroke:var(--dm-navy);stroke-width:3;fill:none" marker-end="url(#arr-03b)"/>
    <text x="40" y="248" class="dg-cap" style="font-size:14px">EMPLOYEES</text>
    <text x="40" y="272" style="font-size:16px">Find relevant information, easily</text>
    <text x="40" y="310" style="font-size:24px;font-weight:700">About 6,000 users</text>
  </g>
  <!-- click 3: the size of the pile -->
  <g v-click>
    <text x="684" y="310" text-anchor="middle" style="font-size:24px;font-weight:700">About 100,000 documents</text>
  </g>
</svg>

<div v-click class="text-center font-bold" style="font-size: 1.6rem; color: var(--dm-purple); margin-top: 0.6rem">Nobody can read every answer</div>

<style>
.ka-fo { display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; font-size: 30px; color: #fff; }
</style>
