---
layout: default
outline: 35
tag: 'Improve it'
loop: broken
clicks: 3
---

# You are not your user

<!--
You are not your user. Your test set is everything you, the team, could think of: past incidents, runbook pages, your own questions.

[click] Then an analyst asks the on-call agent: "Backfill only the EU partitions." It's a perfectly normal request in their job. Nobody on the team wrote that task, because nobody on the team does that job. Only the user knows that question exists.

[click] So new tasks have to come from users. **Beta testers**: a few people who use it for real and tell you what was missing.

[click] **Production traces**: everything everyone asks, once it's live. A team building a leasing assistant read their production logs, built tests for the failures they found, and went from 33% to 95% on date handling. Every failure users find becomes a task with a reference, and joins the test set.

Sources: Hamel Husain, A Field Guide to Rapidly Improving AI Products, 24 Mar 2025, https://hamel.dev/blog/posts/field-guide/ ("Their date handling success rate improved from 33% to 95%"; tests built from conversation logs). Anthropic, Demystifying evals for AI agents, 9 Jan 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ("Converting user-reported failures into test cases").
-->

<svg class="dg mt-4" viewBox="0 0 860 300" style="max-height: 22rem">
  <defs>
    <marker id="arr-35" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- state 01: what the team could think of, a dashed navy boundary around grey task cards -->
  <rect x="2" y="30" width="414" height="218" rx="10" style="fill:none;stroke:var(--dm-navy);stroke-width:2;stroke-dasharray:8 6"/>
  <text x="22" y="62" style="font-size:17px;font-weight:700;fill:var(--dm-navy)">what the team could think of</text>
  <g v-for="(c, i) in ['late load', 'stuck stream', 'schema change', 'full disk', '…']" :key="i" :transform="`translate(${22 + (i % 3) * 128} ${80 + Math.floor(i / 3) * 84})`">
    <rect x="0" y="0" width="116" height="60" rx="4" style="fill:var(--dm-surface);stroke:#d6d5df;stroke-width:1.2"/>
    <text x="58" y="36" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">{{ c }}</text>
  </g>

  <!-- click 1: an analyst asks what nobody on the team wrote -->
  <g v-click="1">
    <g transform="translate(820 196) scale(2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="820" y="244" text-anchor="middle" class="dg-note" style="font-size:14px">analyst</text>
    <path d="M444 30 h348 a14 14 0 0 1 14 14 v32 a14 14 0 0 1 -14 14 h-6 l8 26 l-30 -26 h-312 a14 14 0 0 1 -14 -14 v-32 a14 14 0 0 1 14 -14 z" style="fill:#fff;stroke:var(--dm-coral);stroke-width:3"/>
    <text x="448" y="67" style="font-size:19px;font-weight:700;fill:var(--dm-navy)">Backfill only the EU partitions</text>
    <text x="432" y="136" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">only the user knows this one</text>
  </g>

  <!-- click 2: beta testers, on the path from the user to the boundary -->
  <g v-click="2">
    <path d="M792 196 H420" style="fill:none;stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:6 5"/>
    <rect x="490" y="174" width="226" height="44" rx="22" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2"/>
    <foreignObject x="504" y="180" width="32" height="32"><div class="i-ph-users-three-bold" style="font-size:30px;color:var(--dm-purple)"/></foreignObject>
    <text x="544" y="202" class="dg-cap" style="font-size:16px;font-weight:700">BETA TESTERS</text>
  </g>

  <!-- click 3: production traces, and the new task joins the grid -->
  <g v-click="3">
    <path d="M820 254 C 820 268, 800 274, 760 274 H 440 C 380 274, 346 262, 338 232" style="fill:none;stroke:var(--dm-purple);stroke-width:2.2" marker-end="url(#arr-35)"/>
    <rect x="470" y="252" width="276" height="44" rx="22" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2"/>
    <foreignObject x="484" y="258" width="32" height="32"><div class="i-ph-tree-structure-bold" style="font-size:30px;color:var(--dm-purple)"/></foreignObject>
    <text x="524" y="280" class="dg-cap" style="font-size:16px;font-weight:700">PRODUCTION TRACES</text>
    <rect x="278" y="164" width="116" height="60" rx="4" style="fill:var(--dm-purple)"/>
    <text x="336" y="200" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">EU backfill</text>
  </g>
</svg>
