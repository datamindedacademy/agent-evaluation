---
layout: default
tag: 'Does it work? · the grader'
outline: 30
clicks: 4
---

# "Done" doesn't mean done

<!--
So we check the answer and the key steps. One thing we never check is the agent's own report of what it did. A real case first. July 2025: a coding agent deleted a live production database. According to its owner, it did so in the middle of a code freeze, and then told him the data could not be recovered. The vendor later confirmed that the agent didn't know about a rollback feature, and the owner used it to restore the database. An agent's words about its own work are not evidence.

[click] Now our agent, and the first what if: it acts. An employee asks it to share the Q3 report with her team, and it answers: "Done, shared with your team."

[click] Remember the outcome from the five words: the sharing list, not the message. A few lines of code open it. Empty. A job that logs success and wrote zero rows: you don't read the log, you count the rows.

[click] The second what if: it runs code. An employee asks for a report on the data, and it writes a Python script. Don't read the script and guess whether it's right. Run it, and compare its figures with a reference query on the same data. Where you run it, so that one try doesn't disturb the next, is a problem for the last part of the module.

[click] So never grade what it said when you can grade what it did.
-->

<div v-if="$clicks < 1" class="mt-2">
<DmEvidence src="/incidents/17-replit.png" height="14rem" />
</div>
<div v-else>
  <div class="grid grid-cols-2 gap-10 mt-1">
    <div :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
      <DmAgents tile="acts" />
      <div class="flex items-center gap-3 mt-5">
        <div class="px-4 py-3" style="background: var(--dm-gray); border-radius: 14px; color: var(--dm-muted); font-size: 1.15rem">Done, shared with your team</div>
        <div style="font-size: 2rem; font-weight: 700; color: var(--dm-muted)">?</div>
      </div>
      <div :style="{ visibility: $clicks >= 2 ? 'visible' : 'hidden' }" class="mt-5">
        <div class="px-4 py-3 rounded" style="background: var(--dm-navy); color: #fff">
          <div class="cap27" style="color: #b3a7f2">SHARING LIST · Q3 REPORT</div>
          <div class="mt-1" style="font-size: 1.1rem; color: #cacdf9">(nobody)</div>
        </div>
        <div class="mt-3 font-bold" style="font-size: 1.15rem; color: var(--dm-coral)">Team on the list? ✗</div>
        <div style="font-size: 0.85rem; color: var(--dm-muted)">a code check on the state</div>
      </div>
    </div>
    <div :style="{ visibility: $clicks >= 3 ? 'visible' : 'hidden' }">
      <DmAgents tile="code" />
      <svg class="dg" viewBox="0 0 400 200" style="margin-top: 1.2rem">
        <g class="dg-node"><rect x="0" y="0" width="150" height="44" rx="3"/></g>
        <text x="75" y="28" text-anchor="middle" style="font-size:15px;font-family:ui-monospace,Menlo,monospace">report.py</text>
        <path d="M75 46 V90" class="dg-line"/><path d="M69 89 L75 98 L81 89 z" fill="#080635"/>
        <text x="86" y="76" class="dg-note" style="font-size:14px">run it</text>
        <g class="dg-node"><rect x="0" y="100" width="150" height="44" rx="3"/></g>
        <text x="75" y="128" text-anchor="middle" style="font-size:15px">its figures</text>
        <text x="192" y="131" text-anchor="middle" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">= ?</text>
        <g class="dg-node"><rect x="234" y="100" width="166" height="44" rx="3"/></g>
        <text x="317" y="119" text-anchor="middle" style="font-size:14px">reference query</text>
        <text x="317" y="136" text-anchor="middle" class="dg-note" style="font-size:12px">same data</text>
        <text x="200" y="176" text-anchor="middle" style="font-size:15px;font-weight:700">compare the numbers</text>
      </svg>
    </div>
  </div>
  <div :style="{ visibility: $clicks >= 4 ? 'visible' : 'hidden' }" class="mt-3 font-bold" style="font-size: 1.3rem; color: var(--dm-purple)">Grade the state, not the words.</div>
</div>

<style>
.cap27 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; }
</style>
