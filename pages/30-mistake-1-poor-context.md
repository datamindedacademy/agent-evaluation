---
layout: default
outline: 30
tag: 'Why?'
practice: true
clicks: 4
---

# Turn each mistake into a check

<!--
Back to her trace. Two things went wrong, and each gets a name and a check that would have caught it before she did. Think of a row-count anomaly check on a load: it doesn't fix the data, it tells you which load to look at.

[click] The first is poor context. The model can only work with what's in front of it, and here that was five chunks, all from one paper: thin evidence, and the model trusted it. To catch ours, a few lines of code count the distinct papers in what came back. Five chunks, one paper: the count is 1, so it flags the run.

[click] The second is a skipped call. A comparison needs `fetch_document`, and the trace has none. A check on each call never sees it, because there's no call to check. So check that the calls the task needs actually happened: no `fetch_document`, flag. That's the key-steps check from the grader part, and her task didn't have one: only the answer key. We added this check after reading the trace. In a test it fails the task. Here we run it over every production trace, where there's no answer key, so it can't fail anything: it flags.

[click] These checks are detectors: a script over the spans you already collect, no new platform. A flag isn't a verdict; it points an engineer at the runs worth reading first.

[click] Now we know why. The fix itself is another module's job: we added a "compare papers" skill that lists every matching paper first, then fetches each one. Next question: better or worse?
-->

<div v-if="$clicks < 4">
<svg class="dg mt-4" viewBox="0 0 860 330" style="max-height: 24rem">
  <!-- callback: the 2023-paper trace panel, grey, same position and geometry as on "Where the 2023 paper got lost" -->
  <text x="500" y="40" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">PHOENIX · TRACE 7f3a…c2</text>
  <rect x="500" y="50" width="360" height="224" style="fill:#fff;stroke:#c4c3d0;stroke-width:1.5"/>
  <g class="tr29" style="font-size:14px">
    <text x="516" y="80" style="font-family:ui-monospace,Menlo,monospace">agent.run</text>
    <text x="532" y="114" style="font-family:ui-monospace,Menlo,monospace">search_source</text>
    <text x="844" y="114" text-anchor="end">2 sources</text>
    <text x="532" y="148" style="font-family:ui-monospace,Menlo,monospace">query_source</text>
    <text x="844" y="148" text-anchor="end">5 chunks</text>
    <text x="548" y="172">all 5 from one 2024 paper</text>
    <text x="532" y="210" style="font-family:ui-monospace,Menlo,monospace;text-decoration:line-through">fetch_document</text>
    <text x="844" y="210" text-anchor="end">never called</text>
    <text x="532" y="250" style="font-family:ui-monospace,Menlo,monospace">answer</text>
    <text x="844" y="250" text-anchor="end">1 paper cited</text>
  </g>
  <g class="dg-ghost"><rect x="524" y="188" width="328" height="34" rx="3"/></g>
  <!-- mistake 1: poor context, and its detector; dims when mistake 2 arrives -->
  <g :class="$clicks >= 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
  <g v-click="1">
    <rect x="520" y="128" width="336" height="54" rx="3" style="fill:none;stroke:var(--dm-coral);stroke-width:2"/>
    <path d="M520 155 H470 V104 H442" style="fill:none;stroke:var(--dm-coral);stroke-width:1.5"/>
    <text x="0" y="40" class="dg-cap" style="font-size:13px;fill:var(--dm-purple)">POOR CONTEXT</text>
    <text x="0" y="64" style="font-size:16px">thin evidence: 5 chunks, 1 paper</text>
    <rect x="0" y="76" width="440" height="56" rx="3" style="fill:var(--dm-surface)"/>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:14px">
      <text x="14" y="99">papers = {c.paper for c in chunks}</text>
      <text x="14" y="121">if len(papers) == 1: flag("1 paper")</text>
    </g>
  </g>
  </g>
  <!-- mistake 2: a skipped call, and its detector -->
  <g v-click="2">
    <rect x="520" y="184" width="336" height="42" rx="3" style="fill:none;stroke:var(--dm-coral);stroke-width:2"/>
    <path d="M520 205 H470 V248 H442" style="fill:none;stroke:var(--dm-coral);stroke-width:1.5"/>
    <text x="0" y="184" class="dg-cap" style="font-size:13px;fill:var(--dm-purple)">A SKIPPED CALL</text>
    <text x="0" y="208" style="font-size:16px">the step the task needs never ran</text>
    <rect x="0" y="220" width="440" height="56" rx="3" style="fill:var(--dm-surface)"/>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:14px">
      <text x="14" y="243">if "fetch_document" not in names:</text>
      <text x="38" y="265">flag("skipped call")</text>
    </g>
  </g>
  <text v-click="3" x="0" y="316" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">A flag says: read this run first</text>
</svg>
</div>
<EvalLoop v-else uid="29" compact next="better" fix style="width: 62%; margin: 1.5rem auto 0" />

<style>
.dg .tr29 text { fill: var(--dm-muted); }
</style>
