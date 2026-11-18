---
layout: default
outline: 22
tag: 'Why?'
clicks: 5
---

# Name the mistake, then check for it

<!--
Reading finds the mistakes; naming them lets you find them again without reading. Four come back often.

[click] Poor context. The model only works with what's in front of it. The search handed back five pieces, all from one document: thin evidence, and the model trusted it. The check: count the distinct sources in what came back.

[click] A skipped call. A step the task needs never happened: a comparison that never opened the documents it compares. A check on each call never sees it, because there's no call to check. So check that the calls the task needs happened: that's the key step from the grader.

[click] A premature "done". The agent stops early, or checks its work against its own misreading. The job that logs success and wrote zero rows.

[click] An ignored tool error. A tool returns an error or nothing, and the next step carries on as if all is well, like a pipeline step that swallows an exception and passes an empty table on.

[click] Each check is a detector: a few lines of script over the spans you already collect, no new platform. In a test it fails the task. Over production traces, where there's no reference, it can't fail anything: it flags the run. Think of a row-count anomaly check on a load: it doesn't fix the data, it tells you which load to look at.
-->

<div class="grid grid-cols-2 gap-4 mt-6 mist22">
  <div v-click="1"><div class="card22" :class="{ 'dg-dim': $clicks >= 2 }">
    <div class="cap22">POOR CONTEXT</div>
    <div class="line22">5 pieces, 1 source</div>
    <div class="code22">if len({c.source for c in chunks}) == 1: flag()</div>
  </div></div>
  <div v-click="2"><div class="card22" :class="{ 'dg-dim': $clicks >= 3 }">
    <div class="cap22">A SKIPPED CALL</div>
    <div class="line22">the step the task needs never ran</div>
    <svg class="dg strip22" viewBox="0 0 420 40">
      <defs>
        <marker id="arr-22" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
      </defs>
      <rect x="0" y="3" width="80" height="34" rx="3" class="s22"/><text x="40" y="25" text-anchor="middle">search</text>
      <path d="M80 20 H100" class="dg-line" marker-end="url(#arr-22)"/>
      <rect x="104" y="3" width="90" height="34" rx="3" class="s22-ghost"/><text x="149" y="25" text-anchor="middle" class="t22-ghost" style="text-decoration: line-through">fetch</text>
      <path d="M194 20 H214" class="dg-line" marker-end="url(#arr-22)"/>
      <g class="dg-solid"><rect x="218" y="3" width="110" height="34" rx="3"/><text x="273" y="25" text-anchor="middle">final answer</text></g>
    </svg>
    <div class="code22">if "fetch" not in calls: flag()</div>
  </div></div>
  <div v-click="3"><div class="card22" :class="{ 'dg-dim': $clicks >= 4 }">
    <div class="cap22">PREMATURE DONE</div>
    <div class="line22">no real check ran before the answer</div>
    <svg class="dg strip22" viewBox="0 0 420 56">
      <rect x="0" y="19" width="80" height="34" rx="3" class="s22"/><text x="40" y="41" text-anchor="middle">search</text>
      <path d="M80 36 H100" class="dg-line" marker-end="url(#arr-22)"/>
      <rect x="104" y="19" width="80" height="34" rx="3" class="s22"/><text x="144" y="41" text-anchor="middle">draft</text>
      <path d="M184 36 H204" class="dg-line" marker-end="url(#arr-22)"/>
      <rect x="208" y="19" width="80" height="34" rx="3" class="s22-ghost"/><text x="248" y="41" text-anchor="middle" class="t22-ghost">check</text>
      <text x="248" y="14" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-coral)">✗</text>
      <path d="M288 36 H308" class="dg-line" marker-end="url(#arr-22)"/>
      <g class="dg-solid"><rect x="312" y="19" width="108" height="34" rx="3"/><text x="366" y="41" text-anchor="middle">final answer</text></g>
    </svg>
  </div></div>
  <div v-click="4"><div class="card22">
    <div class="cap22">IGNORED ERROR</div>
    <div class="line22">an error, then business as usual</div>
    <svg class="dg strip22" viewBox="0 0 420 40">
      <rect x="0" y="3" width="130" height="34" rx="3" style="fill:var(--dm-coral)"/><text x="65" y="25" text-anchor="middle" style="font-weight:700;fill:#fff">tool: ERROR</text>
      <path d="M130 20 H150" class="dg-line" marker-end="url(#arr-22)"/>
      <rect x="154" y="3" width="80" height="34" rx="3" class="s22"/><text x="194" y="25" text-anchor="middle">draft</text>
      <path d="M234 20 H254" class="dg-line" marker-end="url(#arr-22)"/>
      <g class="dg-solid"><rect x="258" y="3" width="110" height="34" rx="3"/><text x="313" y="25" text-anchor="middle">final answer</text></g>
    </svg>
  </div></div>
</div>

<div v-click="5" class="mt-4 text-xl font-bold" style="color: var(--dm-purple)">A flag says: read this run first</div>

<style>
.mist22 .card22 { height: 9rem; padding: 0.8rem 1.1rem; border-radius: 0.75rem; background: var(--dm-surface); transition: opacity 0.3s; }
.mist22 .cap22 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; font-weight: 700; color: var(--dm-purple); }
.mist22 .line22 { margin-top: 0.2rem; color: var(--dm-muted); font-size: 1rem; }
.mist22 .code22 { margin-top: 0.6rem; padding: 0.4rem 0.6rem; border-radius: 4px; background: #fff; font-family: ui-monospace, Menlo, monospace; font-size: 0.72rem; white-space: nowrap; }
.mist22 .strip22 { display: block; margin-top: 0.5rem; width: 92%; height: auto; }
.mist22 .strip22 text { font-size: 15px; }
.mist22 .strip22 .s22 { fill: #fff; stroke: var(--dm-navy); stroke-width: 1.2; }
.mist22 .strip22 .s22-ghost { fill: none; stroke: var(--dm-muted); stroke-width: 1.2; stroke-dasharray: 5 4; }
.mist22 .strip22 .t22-ghost { fill: var(--dm-muted); }
</style>
