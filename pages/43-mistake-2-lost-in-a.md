---
layout: default
outline: 43
tag: 'Why?'
clicks: 3
---

# Mistake 2: lost in a long task

<!--
Remember the ten steps at 95% each: one early slip carries all the way to the end, so the longer the run, the more steps there are to slip on. Two slips show up again and again.

[click] It shows in two ways. The agent repeats itself, or it doesn't know when to stop. A 2025 study of 1,642 multi-agent traces found repetition in about one in six and not knowing when to stop in about one in eight. Here's one, from a user bug report on a coding agent, 31 December 2025: a sub-agent ran the same `npm install` command more than 300 times, for about 4.6 hours and, by the reporter's own estimate, about 27 million tokens, before it timed out. A long run, and nothing noticing it was going nowhere.

[click] In the trace you see the same call with the same arguments again and again, a step count far above normal for that kind of task, or a final answer to a different question than the one asked.

[click] To catch it: hash each tool call with its arguments and flag repeats, and flag runs whose step count is far above the median for that kind of question. The fix, a step limit and a notes file the agent re-reads, belongs to the agent. The test is what tells you it's needed. The third mistake is the one where the agent does something.
-->

<svg class="dg" viewBox="0 -6 860 164">
  <defs>
    <marker id="arr-40" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- callback: the ten boxes of "95% per step", grey, same geometry -->
  <g style="opacity:0.55">
    <g class="dg-node" style="--x:0">
      <rect x="0" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="72" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="144" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="216" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="288" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="360" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="432" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="504" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="576" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/><rect x="648" y="40" width="62" height="62" rx="3" style="stroke:var(--dm-muted)"/>
    </g>
    <g style="font-size:13px" text-anchor="middle">
      <text x="31" y="77">step 1</text><text x="103" y="77">step 2</text><text x="175" y="77">step 3</text><text x="247" y="77">step 4</text><text x="319" y="77">step 5</text><text x="391" y="77">step 6</text><text x="463" y="77">step 7</text><text x="535" y="77">step 8</text><text x="607" y="77">step 9</text><text x="679" y="77">step 10</text>
    </g>
    <g v-if="$clicks < 1">
      <text x="734" y="72" style="font-size:22px;font-weight:700">≈ 60%</text>
      <text x="734" y="94" style="font-size:13px">end to end</text>
    </g>
  </g>
  <g v-click>
    <path d="M463 38 C 450 2, 332 2, 321 34" class="dg-line" style="stroke:var(--dm-purple);stroke-width:2;fill:none" marker-end="url(#arr-40)"/>
    <text x="391" y="8" text-anchor="middle" style="font-size:14px;font-weight:700;fill:var(--dm-purple)">same call again</text>
    <g style="fill:none;stroke:var(--dm-purple);stroke-width:1.2;stroke-dasharray:4 3">
      <rect x="720" y="40" width="62" height="62" rx="3"/><rect x="792" y="40" width="62" height="62" rx="3"/>
    </g>
    <text x="751" y="77" text-anchor="middle" style="font-size:13px;fill:var(--dm-purple)">step 11</text>
    <text x="823" y="77" text-anchor="middle" style="font-size:16px;fill:var(--dm-purple)">…</text>
    <text x="787" y="30" text-anchor="middle" style="font-size:14px;font-weight:700;fill:var(--dm-purple)">doesn't stop</text>
    <rect x="0" y="112" width="410" height="46" rx="8" style="fill:#e9edff"/>
    <text x="205" y="141" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">repeats itself</text>
    <rect x="450" y="112" width="410" height="46" rx="8" style="fill:#e9edff"/>
    <text x="655" y="141" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-purple)">doesn't know when to stop</text>
  </g>
</svg>

<div v-if="$clicks === 1" style="position: absolute; left: 0; right: 0; top: 15.6rem; z-index: 2">
  <DmEvidence src="/incidents/40-loop.png" height="14rem" style="width: 62%" />
</div>

<div v-click class="mt-4 px-5 py-4 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9.5rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple)">IN THE TRACE</div>
  <div style="font-size: 1.1rem">same call, same arguments · step count far above median · off-question answer</div>
</div>
<div v-click class="mt-3 px-5 py-4 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9.5rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple)">CATCH IT WITH</div>
  <div style="font-size: 1.1rem">repeated-call hash · step-count outlier</div>
</div>
