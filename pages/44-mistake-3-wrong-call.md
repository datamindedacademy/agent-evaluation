---
layout: default
outline: 44
tag: 'Why?'
whatif: acts
clicks: 4
---

# Mistake 3: right tool, wrong arguments

<!--
Now the stage our agent doesn't have yet: what if it acts, and shares documents for you? An employee says "share the Q3 report with my team", and the agent calls the share tool with "all of finance". It's the right table joined on the wrong key: the query runs, rows come back, nothing errors, and the result is wrong.

[click] Two flavours. The agent picks the wrong tool, or it picks the right one and fills in the arguments badly, like here. In τ-bench, a 2024 benchmark, a manual look at one model's failures in its retail tasks found wrong arguments or wrong information behind about 55% of them, the biggest group. Wrong decisions were 25%.

[click] In the trace you see a tool span with a wrong or malformed argument, a tool error right after, or many invalid-parameter errors on one tool, which usually means its description is poor.

[click] To catch it: check every call's arguments against the tool's schema, and count errors per tool. "All of finance" is well formed, so for this one you compare the argument with the request, the way the stand-in employee's checks did before the break. The fix is usually a better tool description. Phoenix also ships ready-made judges for tool choice and for arguments, judges like the ones we tested.

[click] And there's a quieter wrong call, the one in our trace: the call that should have happened and didn't. A check on each call never sees it, because there's no call to check. So how do we catch that one, and the thin evidence, on every run?
-->

<div style="filter: grayscale(1); opacity: 0.6; position: absolute; top: -1.2rem; right: 0"><DmAgents tile="acts" /></div>

<svg class="dg mt-6" viewBox="0 0 860 142">
  <defs>
    <marker id="arr-41" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g transform="translate(22 30)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="22" y="56" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
  <rect x="48" y="8" width="318" height="44" rx="12" style="fill:var(--dm-surface)"/>
  <text x="64" y="36" style="font-size:16px">Share the Q3 report with my team</text>
  <path d="M370 30 H414" class="dg-line" marker-end="url(#arr-41)"/>
  <g class="dg-node"><rect x="420" y="8" width="440" height="44" rx="3"/></g>
  <text x="436" y="36" style="font-size:15px;font-family:ui-monospace,Menlo,monospace">share("Q3 report", with=<tspan style="fill:var(--dm-coral);font-weight:700">"all of finance"</tspan>)</text>
  <g v-click>
    <text x="0" y="82" class="dg-cap" style="font-size:12px">WRONG CALL</text>
    <rect x="0" y="92" width="270" height="46" rx="8" style="fill:var(--dm-surface)"/>
    <text x="135" y="121" text-anchor="middle" style="font-size:17px;font-weight:700;fill:var(--dm-muted)">wrong tool</text>
    <rect x="290" y="92" width="280" height="46" rx="8" :style="$clicks >= 4 ? 'fill:var(--dm-surface)' : 'fill:#e9edff;stroke:var(--dm-purple);stroke-width:1.5'"/>
    <text x="430" y="121" text-anchor="middle" style="font-size:17px;font-weight:700" :style="{ fill: $clicks >= 4 ? 'var(--dm-muted)' : 'var(--dm-purple)' }">right tool, wrong arguments</text>
  </g>
  <g v-click="4">
    <rect x="590" y="92" width="270" height="46" rx="8" style="fill:#e9edff;stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="725" y="111" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-purple)">needed call, never made</text>
    <text x="725" y="130" text-anchor="middle" style="font-size:13px;font-family:ui-monospace,Menlo,monospace;text-decoration:line-through;fill:var(--dm-muted)">fetch_document</text>
  </g>
</svg>

<div v-click class="mt-4 px-5 py-4 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9.5rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple)">IN THE TRACE</div>
  <div style="font-size: 1.1rem">bad argument in a tool span · error right after · many invalid-parameter errors</div>
</div>
<div v-click class="mt-3 px-5 py-4 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9.5rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple)">CATCH IT WITH</div>
  <div style="font-size: 1.1rem">schema check · argument vs request · errors per tool</div>
</div>
