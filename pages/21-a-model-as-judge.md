---
layout: default
outline: 21
tag: 'Grading'
loop: broken
clicks: 4
---

# A model as judge

<!--
The explanation: "The load failed at 02:10, I reran it, data is back." Code can't tell if that's right.

[click] So you use a **model judge**: a second model that gets the answer and the reference and says pass or fail. Three rules.

[click] Pass or fail, not a score from one to five; nobody agrees on what a three means.

[click] One thing per judge: one judge asks "does it name the failed load as the cause?", another "does it say the data is back?".

[click] And check the judge against a person. Grade a handful of runs yourself, let the judge grade the same ones, and compare. Until they agree, the judge is a guess.

Sources: Anthropic Claude docs, Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests (a binary yes/no judge prompt ending "Output only 'yes' or 'no'."). Anthropic, Demystifying evals for AI agents, 9 Jan 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ("grade each dimension with an isolated LLM-as-judge rather than using one to grade all dimensions"). Hamel Husain, Using LLM-as-a-Judge For Evaluation: A Complete Guide, 29 Oct 2024, https://hamel.dev/blog/posts/llm-judge/ ("Just a clear pass or fail decision"; agreement with the domain expert).
-->

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 2rem">
  <defs>
    <marker id="arr-20" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-navy)"/></marker>
  </defs>
  <!-- state 01: the answer -->
  <rect x="0" y="0" width="300" height="86" rx="14" style="fill:var(--dm-gray)"/>
  <text x="18" y="24" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">ANSWER</text>
  <text x="18" y="50" style="font-size:17px;font-weight:700">“The load failed at 02:10,</text>
  <text x="18" y="73" style="font-size:17px;font-weight:700">I reran it, data is back.”</text>
  <!-- click 1: the reference feeds the judge -->
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <rect x="0" y="130" width="300" height="86" rx="6" style="fill:var(--dm-surface)"/>
    <text x="18" y="154" class="dg-cap" style="font-size:12px">REFERENCE</text>
    <text x="18" y="180" style="font-size:16px">cause: the ingest load failed</text>
    <text x="18" y="203" style="font-size:16px">after the rerun, data is back</text>
    <path d="M302 43 H330 M302 173 H330 M330 43 V178" class="dg-line"/>
  </g>
  <g v-if="$clicks >= 1 && $clicks < 3">
    <path d="M330 108 H366" class="dg-line" marker-end="url(#arr-20)"/>
    <rect x="370" y="80" width="150" height="56" rx="8" style="fill:var(--dm-purple)"/>
    <g transform="translate(398 110)"><rect x="-11" y="-8" width="22" height="17" rx="4" style="fill:none;stroke:#fff;stroke-width:2"/><circle cx="-5" cy="0" r="2" style="fill:#fff"/><circle cx="5" cy="0" r="2" style="fill:#fff"/><path d="M0 -8 V-13" style="stroke:#fff;stroke-width:2"/></g>
    <text x="422" y="115" style="font-size:16px;font-weight:700;letter-spacing:0.1em;fill:#fff">JUDGE</text>
  </g>
  <!-- click 2: pass or fail, not 1 to 5 -->
  <g v-if="$clicks === 2">
    <path d="M522 108 H552" class="dg-line" marker-end="url(#arr-20)"/>
    <rect x="558" y="70" width="96" height="34" rx="17" style="fill:var(--dm-navy)"/>
    <text x="606" y="93" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">PASS</text>
    <rect x="558" y="112" width="96" height="34" rx="17" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2"/>
    <text x="606" y="135" text-anchor="middle" style="font-size:16px;font-weight:700;fill:var(--dm-coral)">FAIL</text>
    <text x="700" y="120" style="font-size:34px;font-weight:700;fill:var(--dm-muted)">1–5</text>
    <path d="M692 108 H770" style="stroke:var(--dm-muted);stroke-width:3"/>
  </g>
  <!-- click 3: one thing per judge -->
  <g v-if="$clicks >= 3">
    <path d="M330 44 H366" class="dg-line" marker-end="url(#arr-20)"/>
    <path d="M330 178 H366" class="dg-line" marker-end="url(#arr-20)"/>
    <template v-for="(q, i) in ['names the failed load as the cause?', 'says the data is back?']" :key="q">
      <rect x="370" :y="20 + i * 134" width="130" height="48" rx="8" style="fill:var(--dm-purple)"/>
      <g :transform="`translate(394 ${46 + i * 134})`"><rect x="-11" y="-8" width="22" height="17" rx="4" style="fill:none;stroke:#fff;stroke-width:2"/><circle cx="-5" cy="0" r="2" style="fill:#fff"/><circle cx="5" cy="0" r="2" style="fill:#fff"/><path d="M0 -8 V-13" style="stroke:#fff;stroke-width:2"/></g>
      <text x="416" :y="50 + i * 134" style="font-size:15px;font-weight:700;letter-spacing:0.1em;fill:#fff">JUDGE</text>
      <text x="516" :y="51 + i * 134" style="font-size:18px;font-weight:700">{{ q }}</text>
    </template>
  </g>
  <!-- click 4: a person grades the same runs -->
  <g v-if="$clicks >= 4">
    <path d="M435 206 V236" style="stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:4 4"/>
    <text x="450" y="228" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">agree?</text>
    <g transform="translate(435 262) scale(1.3)" style="fill:var(--dm-navy)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="462" y="272" style="font-size:16px;fill:var(--dm-muted)">a person grades the same runs</text>
  </g>
</svg>
