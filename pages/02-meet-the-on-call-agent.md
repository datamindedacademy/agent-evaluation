---
layout: default
outline: 2
tag: 'The question'
clicks: 4
---

# Meet the on-call agent

<!--
One agent for the whole morning: an on-call agent for a data platform. It's made up, but not far-fetched; large cloud operators already run agents that investigate incidents. Imagine we're its engineers, so we can look inside everything, and its numbers today are ours to invent.

[click] It gets an **input**: here, a question from an analyst, "Why is the sales dashboard empty this morning?"

[click] It works in an **environment**: it can search the runbooks and the data catalog, run SQL or Python against the warehouse, and call the orchestrator to check a job, rerun it or open a ticket. A model with instructions and tools, deciding by itself what to call next, in a loop.

[click] And it leaves an **outcome**: the answer it gives, and whatever it changed on the way.

[click] A good run: it finds the runbook page on late loads, sees zero rows in yesterday's partition, asks the orchestrator, finds the failed ingest job and reruns it. "The load failed at 02:10, I reran it, data is back." Keep the three words, input, environment, outcome. Everything we measure today is one of them.

Sources: Google Cloud Blog, How Google SRE is using agentic AI to improve operations, 2026-05-29, https://cloud.google.com/blog/products/devops-sre/how-google-sre-is-using-agentic-ai-to-improve-operations ("created agents to investigate incidents, and in some cases to autonomously mitigate issues"). Anthropic, Building effective agents, 2024-12-19, https://www.anthropic.com/engineering/building-effective-agents ("LLMs using tools based on environmental feedback in a loop"). OpenAI, A practical guide to building agents, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf (model, tools, instructions). Input, environment, outcome is our own framing. The on-call agent itself is made up.

TODO: [speaker: the words the earlier agentic AI modules use for agent, tool and environment] VERIFY: reuse them, don't redefine them.
-->

<svg class="dg" viewBox="0 0 860 244" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arr-02l" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#cacdf9"/></marker>
  </defs>
  <!-- the agent, from arrival: robot badge, navy, a small loop arrow -->
  <rect x="310" y="26" width="240" height="80" rx="12" style="fill:var(--dm-navy)"/>
  <foreignObject x="326" y="48" width="36" height="36"><div class="oc2-fo" style="color:#fff"><i class="i-ph-robot-bold"/></div></foreignObject>
  <text x="370" y="73" style="font-size:19px;font-weight:700;fill:#fff">On-call agent</text>
  <path d="M514 86 C 540 86, 540 46, 514 46" style="fill:none;stroke:var(--dm-lilac);stroke-width:3" marker-end="url(#arr-02l)"/>
  <!-- click 1: the input, the analyst's question -->
  <g v-click="1">
    <text x="0" y="14" class="oc2-term" :class="$clicks >= 4 ? 'oc2-old' : $clicks >= 2 ? 'oc2-was' : ''">INPUT</text>
    <g transform="translate(20 66) scale(1.2)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <path d="M64 26 h170 a10 10 0 0 1 10 10 v60 a10 10 0 0 1 -10 10 h-170 a10 10 0 0 1 -10 -10 v-26 l-10 -6 l10 -2 v-26 a10 10 0 0 1 10 -10 z" style="fill:#fff;stroke:var(--dm-navy);stroke-width:2"/>
    <text x="68" y="51" class="oc2-q">Why is the sales</text>
    <text x="68" y="72" class="oc2-q">dashboard empty</text>
    <text x="68" y="93" class="oc2-q">this morning?</text>
    <path d="M250 66 H304" class="dg-line" style="stroke-width:2" marker-end="url(#arr-02)"/>
  </g>
  <!-- click 2: the environment, three tools, both ways -->
  <g v-click="2">
    <path d="M410 108 V138" class="dg-line" style="stroke-width:2" marker-end="url(#arr-02)"/>
    <path d="M450 140 V110" class="dg-line" style="stroke-width:2" marker-end="url(#arr-02)"/>
    <rect x="0" y="144" width="860" height="98" rx="10" style="fill:var(--dm-surface)"/>
    <text x="16" y="167" class="oc2-term" :class="$clicks >= 4 ? 'oc2-old' : $clicks >= 3 ? 'oc2-was' : ''">ENVIRONMENT</text>
    <g :class="{ 'dg-dim': $clicks >= 4 }">
      <g v-for="t in [
          { x: 16, name: 'SEARCH', sub: 'runbooks, catalog', icon: 'i-ph-magnifying-glass-bold' },
          { x: 298, name: 'QUERY', sub: 'SQL, Python', icon: 'i-ph-terminal-window-bold' },
          { x: 580, name: 'ORCHESTRATOR', sub: 'status, rerun, ticket', icon: 'i-ph-flow-arrow-bold' },
        ]" :key="t.name">
        <rect :x="t.x" y="180" width="264" height="54" rx="8" style="fill:#fff;stroke:var(--dm-navy);stroke-width:2"/>
        <foreignObject :x="t.x + 14" y="189" width="36" height="36"><div class="oc2-fo" style="color:var(--dm-purple)"><i :class="t.icon"/></div></foreignObject>
        <text :x="t.x + 62" y="202" style="font-size:14px;font-weight:700;letter-spacing:0.08em">{{ t.name }}</text>
        <text :x="t.x + 62" y="225" style="font-size:17px">{{ t.sub }}</text>
      </g>
    </g>
  </g>
  <!-- click 3: the outcome -->
  <g v-click="3">
    <path d="M552 66 H612" class="dg-line" style="stroke-width:2" marker-end="url(#arr-02)"/>
    <text x="620" y="14" class="oc2-term" :class="$clicks >= 4 ? 'oc2-old' : ''">OUTCOME</text>
    <g :class="{ 'dg-dim': $clicks >= 4 }">
      <rect x="620" y="26" width="240" height="80" rx="8" style="fill:#fff;stroke:var(--dm-navy);stroke-width:2"/>
      <foreignObject x="634" y="36" width="28" height="28"><div class="oc2-fo oc2-fo-s" style="color:var(--dm-purple)"><i class="i-ph-chat-text-bold"/></div></foreignObject>
      <text x="672" y="57" style="font-size:17px">the answer</text>
      <foreignObject x="634" y="70" width="28" height="28"><div class="oc2-fo oc2-fo-s" style="color:var(--dm-purple)"><i class="i-ph-database-bold"/></div></foreignObject>
      <text x="672" y="91" style="font-size:17px">what it changed</text>
    </g>
  </g>
</svg>

<!-- click 4: the good run, four steps, ending in the answer -->
<div v-click="4" class="oc2-run">
  <div class="oc2-cap">A GOOD RUN</div>
  <div class="oc2-row">
    <div class="oc2-step"><span class="i-ph-magnifying-glass-bold" /><span>runbook<br>“late load”</span></div>
    <span class="i-ph-arrow-right-bold oc2-arr" />
    <div class="oc2-step"><span class="i-ph-terminal-window-bold" /><span>yesterday:<br>0 rows</span></div>
    <span class="i-ph-arrow-right-bold oc2-arr" />
    <div class="oc2-step"><span class="i-ph-flow-arrow-bold" /><span>ingest failed,<br>rerun</span></div>
    <span class="i-ph-arrow-right-bold oc2-arr" />
    <div class="oc2-answer"><span class="oc2-bot i-ph-robot-bold" /><span>“The load failed at 02:10, I reran it, data is back.”</span></div>
  </div>
</div>

<style>
.oc2-fo { display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; font-size: 30px; }
.oc2-fo-s { width: 28px; height: 28px; font-size: 24px; }
.dg .oc2-term { font-size: 16px; font-weight: 700; letter-spacing: 0.12em; fill: var(--dm-purple); transition: fill 0.3s; }
.dg .oc2-term.oc2-was { fill: var(--dm-navy); }
.dg .oc2-term.oc2-old { fill: var(--dm-muted); }
.dg .oc2-q { font-size: 17px; font-weight: 700; }
.oc2-run { margin-top: 0.7rem; }
.oc2-cap { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 1.05rem; letter-spacing: 0.08em; color: var(--dm-purple); margin-bottom: 0.4rem; }
.oc2-row { display: flex; align-items: center; gap: 0.35rem; }
.oc2-step { flex: 0 1 auto; display: flex; align-items: center; gap: 0.4rem; padding: 0.4rem 0.55rem; border: 2px solid var(--dm-purple); border-radius: 8px; background: #fff; color: var(--dm-navy); font-size: 1.1rem; line-height: 1.2; }
.oc2-step > span:first-child { flex: none; color: var(--dm-purple); font-size: 1.5rem; }
.oc2-arr { flex: none; color: var(--dm-navy); font-size: 1.1rem; }
.oc2-answer { flex: 1 1 0; min-width: 0; display: flex; align-items: center; gap: 0.55rem; padding: 0.4rem 0.75rem; border: 2px solid var(--dm-navy); border-radius: 14px; border-bottom-left-radius: 4px; background: #fff; color: var(--dm-navy); font-size: 1.1rem; font-weight: 700; line-height: 1.25; }
.oc2-bot { flex: none; font-size: 1.6rem; color: var(--dm-navy); }
</style>
