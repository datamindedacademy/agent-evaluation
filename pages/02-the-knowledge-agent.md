---
layout: default
outline: 2
tag: 'Intro'
practice: true
---

# 6,000 users, one agent

<!--
First, the agent this whole module hangs on. A large organisation had a problem most of you will recognise: what they know is buried, in slide decks, publications, project reports, HR data.

[click] Ask "who has worked on this topic before?" and the answer exists, somewhere, in a deck nobody remembers. So we built an agent you can talk to about all of it. From here on I'll call it the knowledge agent.

[click] The employees wanted to find relevant information, easily. About 6,000 of them use it.

[click] And it searches about 100,000 documents, and counting. This is not a demo anymore. [speaker: confirm about 6,000 users and about 100,000 documents are current, and that "not a demo anymore" still holds]

[click] Which means nobody can read every answer. Think of a teacher with 6,000 essays and no marking day. So two things matter: did this answer do the job, and is the next version better? Let me show you one of each. One note on the label in the corner: IN PRACTICE means something our team really built or measured. No label means the idea applies to any agent, including yours.
-->

<svg class="dg" viewBox="0 0 860 330" style="max-height: 19rem">
  <defs>
    <marker id="arr-02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the documents: a grey stack in the centre -->
  <g style="fill:#fff;stroke:var(--dm-lilac);stroke-width:2">
    <rect x="452" y="118" width="120" height="96" rx="6"/>
    <rect x="440" y="130" width="120" height="96" rx="6"/>
    <rect x="428" y="142" width="120" height="96" rx="6"/>
  </g>
  <g style="stroke:var(--dm-lilac);stroke-width:4;stroke-linecap:round">
    <path d="M448 168 H528 M448 186 H528 M448 204 H508"/>
  </g>
  <text x="494" y="272" text-anchor="middle" style="font-size:17px;fill:var(--dm-muted)">Decks · publications · reports · HR data</text>
  <!-- click 1: an employee asks the question nobody can answer -->
  <g v-click>
    <g transform="translate(92 150) scale(2.4)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <path d="M32 18 h356 a12 12 0 0 1 12 12 v34 a12 12 0 0 1 -12 12 h-264 l-22 26 l-2 -26 h-68 a12 12 0 0 1 -12 -12 v-34 a12 12 0 0 1 12 -12 z" style="fill:var(--dm-surface)"/>
    <text x="210" y="54" text-anchor="middle" style="font-size:18px;font-weight:700">Who has worked on this topic before?</text>
  </g>
  <!-- click 2: the employees -->
  <g v-click>
    <g transform="translate(158 156)" style="fill:none;stroke:var(--dm-purple);stroke-width:5;stroke-linecap:round"><circle r="16"/><path d="M12 12 L26 26"/></g>
    <text x="40" y="226" class="dg-cap" style="font-size:14px">EMPLOYEES</text>
    <text x="40" y="250" style="font-size:16px">Find relevant information, easily</text>
    <text x="40" y="288" style="font-size:24px;font-weight:700">About 6,000 users</text>
    <path d="M206 170 H414" style="stroke:var(--dm-purple);stroke-width:3;fill:none" marker-end="url(#arr-02)"/>
  </g>
  <!-- click 3: the size of the pile -->
  <g v-click>
    <text x="494" y="310" text-anchor="middle" style="font-size:24px;font-weight:700">About 100,000 documents</text>
  </g>
</svg>

<div v-click class="text-center font-bold" style="font-size: 1.6rem; color: var(--dm-purple); margin-top: 0.6rem">Nobody can read every answer</div>
