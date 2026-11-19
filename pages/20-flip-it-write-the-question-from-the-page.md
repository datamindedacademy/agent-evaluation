---
layout: default
outline: 20
tag: 'Grading'
loop: broken
clicks: 4
---

# Flip it: write the question from the page

<!--
One checkpoint deserves a trick: the search.

[click] A reference needs a question and its right answer, and users give you plenty of questions, but no answers.

[click] So flip it. Take one runbook page and have a model write a question that page answers, with real user questions as examples so the generated ones sound like your users.

[click] Now every question knows its right page, and code scores the search tool alone: is that page in the top results, and at what rank? LlamaIndex and Ragas both work this way.

[click] The limit: one right page per question. Real questions often need several pages, so this tests the search tool, not the agent.

Sources: LlamaIndex, fine-tuning embeddings, https://developers.llamaindex.ai/python/examples/finetuning/embeddings/finetune_embedding/ ("we use an LLM (gpt-3.5-turbo) to generate questions using each text chunk in the corpus as context"; hit rate). LlamaIndex retrieval metrics (hit rate, MRR), https://github.com/run-llama/llama_index/blob/main/llama-index-core/llama_index/core/evaluation/retrieval/metrics.py. Ragas, test data generation, https://docs.ragas.io/en/stable/concepts/test_data_generation/rag/ (single-hop and multi-hop queries, query style). "Real questions set the style" and the one-page limit are our own reasoning.
-->

<svg class="dg" viewBox="0 0 860 340" style="margin-top: 1rem; max-height: 22.4rem">
  <defs>
    <marker id="arr-19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-navy)"/></marker>
  </defs>
  <!-- click 1: a user question, no right answer -->
  <g :style="{ opacity: $clicks >= 2 ? 0.5 : $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <rect x="0" y="0" width="360" height="54" rx="6" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.2"/>
    <g transform="translate(26 29)" style="fill:var(--dm-navy)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="50" y="34" style="font-size:17px;font-weight:700">“Why is the sales dashboard empty?”</text>
    <path d="M366 27 H540" class="dg-line" marker-end="url(#arr-19)"/>
    <rect x="548" y="0" width="170" height="54" rx="6" style="fill:none;stroke:var(--dm-muted);stroke-width:1.5;stroke-dasharray:5 4"/>
    <text x="633" y="34" text-anchor="middle" style="font-size:17px;font-style:italic;fill:var(--dm-muted)">right page?</text>
  </g>
  <!-- click 2: the flip, page → model → question -->
  <g :style="{ opacity: $clicks >= 4 ? 0.5 : $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <path d="M548 84 H700 L718 102 V144 H548 Z" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.5"/>
    <path d="M700 84 V102 H718" style="fill:none;stroke:var(--dm-navy);stroke-width:1.5"/>
    <text x="564" y="108" class="dg-cap" style="font-size:12px">RUNBOOK PAGE</text>
    <text x="564" y="133" style="font-size:18px;font-weight:700">late load</text>
    <path d="M544 114 H502" class="dg-line" marker-end="url(#arr-19)"/>
    <rect x="416" y="95" width="80" height="38" rx="19" style="fill:var(--dm-purple)"/>
    <text x="456" y="120" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">model</text>
    <path d="M412 114 H368" class="dg-line" marker-end="url(#arr-19)"/>
    <rect x="0" y="84" width="360" height="60" rx="6" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2"/>
    <text x="16" y="105" class="dg-cap" style="font-size:12px">GENERATED QUESTION</text>
    <text x="16" y="131" style="font-size:17px;font-weight:700">“The nightly load is late. Now what?”</text>
  </g>
  <!-- click 3: the question goes through search, the source page ranks second -->
  <g :style="{ opacity: $clicks >= 4 ? 0.5 : $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">
    <path d="M60 146 V188" class="dg-line" marker-end="url(#arr-19)"/>
    <rect x="0" y="192" width="120" height="50" rx="3" style="fill:var(--dm-navy)"/>
    <text x="60" y="223" text-anchor="middle" style="font-size:17px;fill:#fff">search</text>
    <path d="M122 217 H150" class="dg-line" marker-end="url(#arr-19)"/>
    <template v-for="(t, k) in ['refresh fails', 'late load', 'access', 'schema', 'costs']" :key="t">
      <text :x="205 + k * 106" y="184" text-anchor="middle" style="font-size:13px;font-variant-numeric:tabular-nums;font-family:'DM Sans', Arial, sans-serif;fill:var(--dm-muted)">{{ k + 1 }}</text>
      <rect :x="156 + k * 106" y="192" width="98" height="50" rx="3" :style="k === 1 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2.4' : 'fill:#fff;stroke:var(--dm-muted);stroke-width:1.2'"/>
      <text :x="205 + k * 106" y="222" text-anchor="middle" :style="k === 1 ? 'font-size:15px;font-weight:700;fill:var(--dm-purple)' : 'font-size:15px;fill:var(--dm-muted)'">{{ t }}</text>
    </template>
    <text x="696" y="212" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">in top 3</text>
    <path d="M780 205 l5 5 l10 -11" style="fill:none;stroke:var(--dm-purple);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round"/>
    <text x="696" y="236" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">rank 2</text>
  </g>
  <!-- click 4: a question that needs two pages -->
  <g :style="{ opacity: $clicks >= 4 ? 1 : 0, transition: 'opacity 0.3s' }">
    <rect x="0" y="278" width="360" height="56" rx="6" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.2"/>
    <g transform="translate(26 306)" style="fill:var(--dm-navy)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="50" y="312" style="font-size:16px;font-weight:700">“Why empty, and who owns the job?”</text>
    <path d="M364 306 H388" class="dg-line" marker-end="url(#arr-19)"/>
    <rect x="394" y="281" width="98" height="50" rx="3" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
    <text x="443" y="311" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-purple)">late load</text>
    <rect x="500" y="281" width="98" height="50" rx="3" style="fill:none;stroke:var(--dm-coral);stroke-width:2;stroke-dasharray:5 4"/>
    <text x="549" y="311" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">job owners</text>
    <text x="616" y="312" style="font-size:16px;font-weight:700">tests the tool, not the agent</text>
  </g>
</svg>
