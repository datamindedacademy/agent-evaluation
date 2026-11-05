---
layout: default
outline: 42
tag: The typical mistakes, in traces
atlas: true
---

# "Misses the 2023 paper": read the trace, find <span class="dm-accent">two mistakes</span>

<!--
Back to our researcher.

[click] The spreadsheet row says what the user thought: red, "Misses the 2023 paper". The task was to compare recipes across papers, so the answer needed several. The row carries a trace id, so we follow it.

[click] `search_source` found 2 sources.

[click] `query_source` returned 5 chunks, and all 5 came from one 2024 paper. That is poor context: five chunks look like plenty, but the variety is missing.

[click] The answer cites 1 paper, and `fetch_document` was never called. That is a skipped step the task needed, and a check on each call would not have seen it, because every call that did happen was fine.

[click] Atlas showed this as one case. Splitting it into two mistakes is our labelling, but it is useful: two causes, two different fixes. This is one trace. Next, a few other things you will see in others.
-->

<svg class="dg mt-4" viewBox="0 0 880 370" style="max-height: 26rem">
  <defs>
    <marker id="arr-35" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g v-click>
    <text x="0" y="40" class="dg-cap" style="font-size:12px">user-test_2026-08-18.xlsx</text>
    <rect x="0" y="50" width="486" height="30" style="fill:var(--dm-surface)"/>
    <text x="12" y="70" style="font-size:14px;fill:var(--dm-muted)">#</text>
    <text x="44" y="70" style="font-size:14px;fill:var(--dm-muted)">Question</text>
    <text x="252" y="70" style="font-size:14px;fill:var(--dm-muted)">Comment</text>
    <text x="418" y="70" style="font-size:14px;fill:var(--dm-muted)">trace_id</text>
    <rect x="0" y="80" width="486" height="46" style="fill:#e9edff;stroke:var(--dm-card-border)"/>
    <text x="12" y="108" style="font-size:14px;fill:var(--dm-muted)">12</text>
    <text x="44" y="108" style="font-size:14px">Compare HfO₂ ALD recipes…</text>
    <circle cx="238" cy="103" r="5" style="fill:var(--dm-coral)"/>
    <text x="252" y="108" style="font-size:14px">Misses the 2023 paper</text>
    <text x="418" y="108" style="font-size:14px;font-weight:700;fill:var(--dm-purple);font-family:ui-monospace,Menlo,monospace">7f3a…c2</text>
    <path d="M0 140 H486" class="dg-line" style="stroke:var(--dm-purple)"/>
    <text x="0" y="164" style="font-size:15px;fill:var(--dm-muted)">What the user thought.</text>
  </g>
  <g v-click>
    <path d="M486 103 H500" class="dg-line" style="stroke:var(--dm-purple)" marker-end="url(#arr-35)"/>
    <text x="504" y="40" class="dg-cap" style="font-size:12px">PHOENIX · TRACE 7f3a…c2</text>
    <rect x="504" y="50" width="376" height="272" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="520" y="80" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">agent.run</text>
    <text x="864" y="80" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">31.2 s</text>
    <text x="536" y="112" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">search_source</text>
    <text x="864" y="112" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">2 sources</text>
  </g>
  <g v-click>
    <text x="536" y="144" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">query_source</text>
    <text x="864" y="144" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">5 chunks</text>
    <text x="552" y="168" style="font-size:14px;fill:var(--dm-coral)">all 5 from one 2024 paper</text>
    <text x="552" y="192" class="dg-cap" style="font-size:13px">POOR CONTEXT</text>
  </g>
  <g v-click>
    <text x="536" y="228" style="font-size:14px;font-family:ui-monospace,Menlo,monospace">answer</text>
    <text x="864" y="228" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">1 paper cited</text>
    <text x="536" y="260" style="font-size:14px;font-family:ui-monospace,Menlo,monospace;text-decoration:line-through;fill:var(--dm-muted)">fetch_document</text>
    <text x="864" y="260" text-anchor="end" style="font-size:14px;fill:var(--dm-coral)">never called</text>
    <text x="552" y="284" class="dg-cap" style="font-size:13px">SKIPPED CALL</text>
  </g>
  <g v-click>
    <path d="M504 336 H880" class="dg-line" style="stroke:var(--dm-purple)"/>
    <text x="504" y="360" style="font-size:15px;fill:var(--dm-muted)">Why the agent got there.</text>
    <text x="0" y="230" class="dg-cap" style="font-size:13px">OUR LABELLING: 2 MISTAKES</text>
    <rect x="0" y="246" width="230" height="40" rx="3" style="fill:#fff;stroke:var(--dm-coral)"/>
    <text x="115" y="271" text-anchor="middle" style="font-size:16px">1 · Poor context</text>
    <rect x="246" y="246" width="230" height="40" rx="3" style="fill:#fff;stroke:var(--dm-coral)"/>
    <text x="361" y="271" text-anchor="middle" style="font-size:16px">2 · Skipped call</text>
  </g>
</svg>
