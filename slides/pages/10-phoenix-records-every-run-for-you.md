---
layout: default
outline: 10
tag: 'One run'
loop: broken
clicks: 3
---

# Phoenix records every run for you

<!--
You don't draw these by hand. A tracing tool records them, and the one we use, here and in the lab, is Phoenix. It's open source, you can run it on your own machine, and it's built on OpenTelemetry, the standard you may know from your services. Setting it up is a few lines: you register Phoenix as the place traces go, switch on its instrumentation for your agent framework or model client, and from then on every run lands in Phoenix as a trace. What you see here is our on-call agent's run drawn the way Phoenix shows a trace; it's a redraw, not a screenshot.

[click] At the top, the run as a whole: did it finish, how long it took, what it cost. (The bars are illustrative; we draw no numbers here.)

[click] On the left, the span tree: the agent at the top, under it each turn, each model response, each tool call.

[click] And on each model call, how many tokens it used. That's all we need from it now; when we read failures later, we come back to it, and in the lab you get your hands on it.

Sources: Arize Phoenix docs, span kinds, https://www.arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/span-kinds (the span kinds and the trace view this redraw is modelled on; the docs screenshot's alt text: "Trace in Phoenix from the OpenAI Agents SDK example, showing agent, chain, tool, and LLM spans nested together"). Setup using phoenix.otel, https://arize.com/docs/phoenix/tracing/how-to-tracing/setup-tracing/setup-using-phoenix-otel (register(project_name=..., auto_instrument=True) "automatically instruments supported libraries like OpenAI and LangChain"). register() reference, https://arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/phoenix-otel-helpers (OpenInference auto-instrumentors; default collector http://localhost:6006).

TODO: [speaker: a real Phoenix screenshot of the on-call agent's own trace, if the lab produces one]
-->

<div class="flex items-center gap-2 mb-2" style="font-size: 1.1rem">
  <img src="/tools/phoenix.svg" style="height: 1.6rem" />
  <span class="font-bold" style="color: var(--dm-navy)">Phoenix</span>
  <span style="color: var(--dm-muted)">open source · OpenTelemetry</span>
</div>

<svg class="dg" viewBox="0 0 1200 470" style="display: block; width: 100%; max-height: 21.5rem">
  <!-- a redraw of the Phoenix trace view, in the on-call vocabulary; the bars are illustrative -->
  <rect x="0.5" y="0.5" width="759" height="460" rx="8" style="fill:#fff;stroke:#d8d7e0;stroke-width:1"/>
  <path d="M0.5 64 V8.5 a8 8 0 0 1 8 -8 H751.5 a8 8 0 0 1 8 8 V64 Z" style="fill:var(--dm-surface)"/>
  <text x="20" y="40" style="font-size:22px;font-weight:700">Why is the sales dashboard empty this morning?</text>
  <rect x="560" y="16" width="52" height="32" rx="16" style="fill:var(--dm-navy)"/>
  <text x="586" y="39" text-anchor="middle" style="font-size:19px;font-weight:700;fill:#fff">OK</text>
  <text x="626" y="39" style="font-size:20px;fill:var(--dm-muted)">time · cost</text>
  <rect x="24" y="86" width="84" height="40" rx="6" style="fill:var(--dm-navy)"/><text x="66" y="113" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">AGENT</text>
  <text x="120" y="114" style="font-size:22px">agent</text>
  <rect x="430" y="94" width="310" height="24" rx="4" style="fill:var(--dm-lilac)"/>
  <path d="M36 132 V158 H56" style="fill:none;stroke:#d8d7e0;stroke-width:2"/>
  <rect x="56" y="138" width="84" height="40" rx="6" style="fill:var(--dm-purple)"/><text x="98" y="165" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">LLM</text>
  <text x="152" y="166" style="font-size:22px">model call</text>
  <rect x="436" y="146" width="64" height="24" rx="4" style="fill:var(--dm-purple)"/>
  <path d="M36 184 V210 H56" style="fill:none;stroke:#d8d7e0;stroke-width:2"/>
  <rect x="56" y="190" width="84" height="40" rx="6" style="fill:var(--dm-muted)"/><text x="98" y="217" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">TOOL</text>
  <text x="152" y="218" style="font-size:22px">search_runbooks</text>
  <rect x="506" y="198" width="60" height="24" rx="4" style="fill:var(--dm-lilac)"/>
  <path d="M36 236 V262 H56" style="fill:none;stroke:#d8d7e0;stroke-width:2"/>
  <rect x="56" y="242" width="84" height="40" rx="6" style="fill:var(--dm-muted)"/><text x="98" y="269" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">TOOL</text>
  <text x="152" y="270" style="font-size:22px">run_sql</text>
  <rect x="572" y="250" width="52" height="24" rx="4" style="fill:var(--dm-lilac)"/>
  <path d="M36 288 V314 H56" style="fill:none;stroke:#d8d7e0;stroke-width:2"/>
  <rect x="56" y="294" width="84" height="40" rx="6" style="fill:var(--dm-muted)"/><text x="98" y="321" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">TOOL</text>
  <text x="152" y="322" style="font-size:22px">orchestrator_status</text>
  <rect x="630" y="302" width="34" height="24" rx="4" style="fill:var(--dm-lilac)"/>
  <path d="M36 340 V366 H56" style="fill:none;stroke:#d8d7e0;stroke-width:2"/>
  <rect x="56" y="346" width="84" height="40" rx="6" style="fill:var(--dm-muted)"/><text x="98" y="373" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">TOOL</text>
  <text x="152" y="374" style="font-size:22px">orchestrator_rerun</text>
  <rect x="670" y="354" width="34" height="24" rx="4" style="fill:var(--dm-lilac)"/>
  <path d="M36 392 V418 H56" style="fill:none;stroke:#d8d7e0;stroke-width:2"/>
  <rect x="56" y="398" width="84" height="40" rx="6" style="fill:var(--dm-purple)"/><text x="98" y="425" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">LLM</text>
  <text x="152" y="426" style="font-size:22px">answer</text>
  <rect x="708" y="406" width="32" height="24" rx="4" style="fill:var(--dm-purple)"/>

  <!-- click 1: the span tree -->
  <g v-click="2">
    <rect x="10" y="78" width="388" height="368" rx="6" :style="{ fill: 'none', stroke: $clicks > 2 ? '#9b9ab0' : '#543edc', strokeWidth: 3, transition: 'all 0.3s' }"/>
    <g :style="{ fill: $clicks > 2 ? '#9b9ab0' : '#543edc', transition: 'all 0.3s' }">
      <circle cx="804" cy="170" r="17"/>
      <text x="836" y="168" style="font-size:28px;font-weight:700">span tree</text>
      <text x="836" y="198" style="font-size:22px">agent → model calls,</text>
      <text x="836" y="226" style="font-size:22px">tool calls, answer</text>
    </g>
    <text x="804" y="177" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#fff">2</text>
  </g>

  <!-- click 2: the run as a whole -->
  <g v-click="1">
    <rect x="2" y="2" width="756" height="62" rx="6" :style="{ fill: 'none', stroke: $clicks > 1 ? '#9b9ab0' : '#543edc', strokeWidth: 3, transition: 'all 0.3s' }"/>
    <g :style="{ fill: $clicks > 1 ? '#9b9ab0' : '#543edc', transition: 'all 0.3s' }">
      <circle cx="804" cy="40" r="17"/>
      <text x="836" y="38" style="font-size:28px;font-weight:700">the run</text>
      <text x="836" y="68" style="font-size:22px">status, time, cost</text>
    </g>
    <text x="804" y="47" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#fff">1</text>
  </g>

  <!-- click 3: tokens per model call -->
  <g v-click="3">
    <g v-for="y in [132, 392]" :key="y">
      <rect :x="y === 132 ? 280 : 240" :y="y + 7" width="100" height="34" rx="17" style="fill:#fff;stroke:#543edc;stroke-width:3"/>
      <text :x="y === 132 ? 330 : 290" :y="y + 31" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#543edc">tokens</text>
    </g>
    <g style="fill:#543edc">
      <circle cx="804" cy="300" r="17"/>
      <text x="836" y="298" style="font-size:28px;font-weight:700">tokens</text>
      <text x="836" y="328" style="font-size:22px">per model call</text>
    </g>
    <text x="804" y="307" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#fff">3</text>
  </g>
</svg>

<div style="font-size: 1rem; color: var(--dm-muted); margin-top: 0.3rem">A redraw of the Phoenix trace view for our agent, not a screenshot. Bars are illustrative.</div>
