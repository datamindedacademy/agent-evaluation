---
layout: default
outline: 33
tag: 'Why?'
practice: true
clicks: 5
---

# Where the 2023 paper got lost

<!--
Why did it fail? Her row in the sheet has a trace id, so we follow it into Phoenix.

[click] The run starts: `search_source` picks where to look and finds 2 sources [speaker: what a source is].

[click] Then `query_source` pulls 5 chunks, and all 5 come from one 2024 paper: poor context, the model was handed one paper and wrote about one paper.

[click] And look at what isn't there: `fetch_document`, the tool that reads a whole paper, was never called. A comparison needs it: a skipped call. Everything after built on that: one slip, then another.

[click] Two named mistakes, so two detectors: count the distinct papers in what came back, and check that `fetch_document` ran. We run them over every production trace, to flag the runs worth reading first.

[click] The fix, another module's job: better tools, in the form of a "compare papers" skill. A skill is a bundle of instructions and a small procedure the agent can load when the task calls for it; this one lists every matching paper first, then fetches each one. Next: better or worse?
-->

<svg class="dg mt-2" viewBox="0 0 860 358" style="max-height: 25rem">
  <defs>
    <marker id="arr-p32" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- state 01 to click 3: the sheet of the beta tester sessions (callback, grey), her row lit; gives way to the detectors at click 4 -->
  <g :style="{ opacity: $clicks >= 4 ? 0 : 1 }" style="transition: opacity 0.3s">
    <text x="0" y="24" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">BETA TESTER SESSION · 18 AUG</text>
    <rect x="0" y="34" width="440" height="34" style="fill:var(--dm-surface)"/>
    <text x="14" y="56" class="dg-cap" style="font-size:13px;font-weight:700;fill:var(--dm-muted)">QUESTION</text>
    <text x="214" y="56" class="dg-cap" style="font-size:13px;font-weight:700;fill:var(--dm-muted)">VERDICT</text>
    <text x="324" y="56" class="dg-cap" style="font-size:13px;font-weight:700;fill:var(--dm-muted)">TRACE ID</text>
    <g v-for="r in 2" :key="r">
      <line x1="0" :y1="68 + r * 40" x2="440" :y2="68 + r * 40" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
      <rect x="14" :y="42 + r * 40" width="170" height="10" rx="5" style="fill:#e2e1ea"/>
      <rect x="214" :y="42 + r * 40" width="80" height="10" rx="5" style="fill:#e2e1ea"/>
      <rect x="324" :y="42 + r * 40" width="90" height="10" rx="5" style="fill:#e2e1ea"/>
    </g>
    <!-- her row: the coral cross, and the trace id lit -->
    <rect x="0" y="152" width="440" height="40" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2.5"/>
    <rect x="14" y="167" width="170" height="10" rx="5" style="fill:#c4c3d0"/>
    <path d="M218 164 L234 180 M234 164 L218 180" style="stroke:var(--dm-coral);stroke-width:4;stroke-linecap:round"/>
    <text x="324" y="177" style="font-size:15px;font-weight:700;fill:var(--dm-purple);font-family:ui-monospace,Menlo,monospace">7f3a…c2</text>
    <path d="M408 172 H496" style="fill:none;stroke:var(--dm-purple);stroke-width:1.5" marker-end="url(#arr-p32)"/>
  </g>

  <!-- the trace panel, from state 01 -->
  <text x="500" y="24" class="dg-cap" style="font-size:12px">PHOENIX · TRACE 7f3a…c2</text>
  <rect x="500" y="34" width="360" height="282" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.5"/>
  <text x="516" y="62" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">agent.run</text>
  <g v-click="1">
    <text x="532" y="96" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">search_source</text>
    <text x="844" y="96" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">2 sources</text>
  </g>
  <!-- click 2: poor context, framed -->
  <g v-click="2">
    <rect x="520" y="112" width="336" height="82" rx="3" style="fill:none;stroke:var(--dm-coral);stroke-width:2"/>
    <text x="532" y="132" class="dg-cap" style="font-size:12px;font-weight:700">POOR CONTEXT</text>
    <text x="532" y="158" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">query_source</text>
    <text x="844" y="158" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">5 chunks</text>
    <text x="548" y="182" style="font-size:14px;fill:var(--dm-coral)">all 5 from one 2024 paper</text>
  </g>
  <!-- click 3: a skipped call, framed; then the answer -->
  <g v-click="3">
    <rect x="520" y="204" width="336" height="76" rx="3" style="fill:none;stroke:var(--dm-coral);stroke-width:2"/>
    <text x="532" y="224" class="dg-cap" style="font-size:12px;font-weight:700">A SKIPPED CALL</text>
    <g class="dg-ghost"><rect x="526" y="236" width="324" height="34" rx="3"/></g>
    <text x="532" y="258" style="font-size:14px;font-family:ui-monospace,Menlo,monospace;text-decoration:line-through;fill:var(--dm-muted)">fetch_document</text>
    <text x="844" y="258" text-anchor="end" style="font-size:14px;font-weight:700;fill:var(--dm-coral)">never called</text>
    <text x="532" y="302" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">answer</text>
    <text x="844" y="302" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">1 paper cited</text>
  </g>

  <!-- click 4: one detector per named mistake, where the sheet was -->
  <g v-click="4">
    <path d="M520 153 H470 V96 H442" style="fill:none;stroke:var(--dm-coral);stroke-width:1.5"/>
    <rect x="0" y="68" width="440" height="56" rx="3" style="fill:var(--dm-surface)"/>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:14px">
      <text x="14" y="91">papers = {c.paper for c in chunks}</text>
      <text x="14" y="113">if len(papers) == 1: flag("1 paper")</text>
    </g>
    <path d="M520 242 H470 V198 H442" style="fill:none;stroke:var(--dm-coral);stroke-width:1.5"/>
    <rect x="0" y="170" width="440" height="56" rx="3" style="fill:var(--dm-surface)"/>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:14px">
      <text x="14" y="193">if "fetch_document" not in names:</text>
      <text x="38" y="215">flag("skipped call")</text>
    </g>
  </g>

  <!-- click 5: one violet takeaway line, the fix (another module's job) -->
  <text v-click="5" x="0" y="330" style="font-size:23px;font-weight:700;fill:var(--dm-purple)">Better tools: a ‘compare papers’ skill</text>
</svg>
