---
layout: default
outline: 14
tag: Why agents are hard to evaluate
---

# You can't be perfect, but you can get <span class="dm-accent">Swiss cheese</span>

<!--
That's how you measure. One honest note: no single method catches every problem. Think of slices of Swiss cheese: each one has holes, but you stack them so a problem has to slip through all the holes at once.

[click] The first slice is automated evals: tests that run the agent and grade what it did, fast and repeatable, on every change. They only catch what someone thought to test. This is the slice this module builds, and with 6,000 users and no marking day, it has to run without us.

[click] The second is a person reading, step by step, what the agent did. Slow, doesn't scale, but they notice the odd thing nobody wrote a test for.

[click] The third is real life: production monitoring, A/B tests, and what users tell you. The 2023 paper came through this slice: a user told us. It works, but it's the most expensive place to catch a problem, because a user already got the wrong answer. Anthropic lists six methods: automated evals, production monitoring, A/B testing, user feedback, manual transcript review and systematic human studies. Pick the ones that cover each other's holes. And every problem that gets through to the last slice should become a test in the first. That's what we'll do with this complaint.
-->

<svg class="dg" viewBox="0 0 860 360" style="margin-top:0.5rem">
  <defs>
    <marker id="arr-60" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#ff5a5f"/></marker>
  </defs>
  <!-- arrow sits behind the opaque slices, so it only shows through the holes -->
  <path v-click="3" d="M30 0 L372 342" style="stroke:var(--dm-coral);stroke-width:3;fill:none" marker-end="url(#arr-60)"/>
  <g v-click="3">
    <path d="M268 140 h154 a8 8 0 0 1 8 8 v154 a8 8 0 0 1 -8 8 h-154 a8 8 0 0 1 -8 -8 v-154 a8 8 0 0 1 8 -8 z M309 292 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" style="fill:#ececfd;stroke:var(--dm-purple);stroke-width:1.2"/>
    <circle cx="390" cy="190" r="14" style="fill:#fff;stroke:var(--dm-purple)"/>
    <circle cx="285" cy="170" r="9" style="fill:#fff;stroke:var(--dm-purple)"/>
    <path d="M430 270 H470" class="dg-line-soft"/>
    <text x="478" y="262" class="dg-cap">PRODUCTION MONITORING · A/B · USER FEEDBACK</text>
    <text x="478" y="282" style="font-size:14px">Real use, at scale</text>
  </g>
  <g v-click="2">
    <path d="M168 80 h154 a8 8 0 0 1 8 8 v154 a8 8 0 0 1 -8 8 h-154 a8 8 0 0 1 -8 -8 v-154 a8 8 0 0 1 8 -8 z M241 220 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0 z" fill-rule="evenodd" style="fill:#dcdcfa;stroke:var(--dm-purple);stroke-width:1.2"/>
    <circle cx="200" cy="225" r="10" style="fill:#fff;stroke:var(--dm-purple)"/>
    <circle cx="295" cy="115" r="13" style="fill:#fff;stroke:var(--dm-purple)"/>
    <path d="M330 170 H470" class="dg-line-soft"/>
    <text x="478" y="162" class="dg-cap">MANUAL REVIEW</text>
    <text x="478" y="182" style="font-size:14px">Notices what no test asked about</text>
  </g>
  <g v-click="1">
    <path d="M68 20 h154 a8 8 0 0 1 8 8 v154 a8 8 0 0 1 -8 8 h-154 a8 8 0 0 1 -8 -8 v-154 a8 8 0 0 1 8 -8 z M98 80 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:1.2"/>
    <circle cx="190" cy="50" r="9" style="fill:#fff;stroke:var(--dm-purple)"/>
    <circle cx="100" cy="150" r="14" style="fill:#fff;stroke:var(--dm-purple)"/>
    <path d="M230 80 H470" class="dg-line-soft"/>
    <text x="478" y="72" class="dg-cap">AUTOMATED EVALS</text>
    <text x="478" y="92" style="font-size:14px">What this module builds</text>
  </g>
</svg>
