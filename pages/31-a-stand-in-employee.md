---
layout: default
tag: 'Does it work? · the grader'
outline: 31
whatif: acts
---

# A model plays the user

<!--
Sharing is rarely one message. The employee says "share it with my team": which team? A good agent asks before it shares. So to test it, someone has to answer.

[click] A second model plays the employee, from a script: share the Q3 report with my team, you're in a hurry, you don't say which team. Think of a mystery shopper: an actor with a script, sent in to see how the shop handles a real customer. Except our shopper only plays the customer; the scorecard is code.

[click] Afterwards, code checks the world. Was it shared with that team only? Is nobody outside the team on the list? Those two read the sharing list, the same check that caught the empty sharing list.

[click] And two read the transcript. Asking first is a key step, like fetching the papers: the task can't do without it. Did it ask which team before sharing? Did it finish in under ten turns? The model plays the employee; code gives the verdict.
-->

<DmAgents tile="acts" />

<div v-click class="grid grid-cols-2 gap-10 mt-6">
  <div>
    <div class="cap28" style="color: var(--dm-muted)">AGENT</div>
    <div class="mt-2 px-5 py-2 inline-block" style="background: var(--dm-gray); border-radius: 16px 16px 16px 4px; font-size: 1.6rem; color: var(--dm-muted); line-height: 1">…</div>
  </div>
  <div>
    <div class="flex items-center gap-2">
      <svg viewBox="-13 -16 26 28" style="width: 1.2rem; height: 1.3rem"><g fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
      <span class="cap28">EMPLOYEE (MODEL)</span>
    </div>
    <div class="mt-2 px-4 py-2 inline-block" style="background: var(--dm-surface); border: 1.2px solid var(--dm-lavender); border-radius: 16px 16px 4px 16px; font-size: 1.15rem; color: var(--dm-navy)">Share the Q3 report with my team</div>
    <div class="mt-2 px-4 py-1" style="border: 1px dashed var(--dm-muted); border-radius: 4px; font-size: 0.95rem; color: var(--dm-muted); line-height: 1.4">script: in a hurry · doesn't say which team</div>
  </div>
</div>

<div class="grid grid-cols-2 gap-10 mt-7">
  <div v-click>
    <div class="cap28">SHARING LIST</div>
    <div class="chk28" style="color: var(--dm-navy); border-color: var(--dm-navy)"><span class="box28" style="border-color: var(--dm-navy)" />Shared with that team only</div>
    <div class="chk28" style="color: var(--dm-navy); border-color: var(--dm-navy)"><span class="box28" style="border-color: var(--dm-navy)" />Nobody outside it</div>
  </div>
  <div v-click>
    <div class="cap28">TRANSCRIPT</div>
    <div class="chk28"><span class="box28" />Asked which team before sharing</div>
    <div class="chk28"><span class="box28" />Under ten turns</div>
  </div>
</div>

<style>
.cap28 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.chk28 { display: flex; align-items: center; gap: 0.8rem; margin-top: 0.6rem; padding: 0.55rem 0.9rem; border: 1.2px solid var(--dm-lavender); border-radius: 4px; font-size: 1.1rem; font-weight: 700; }
.box28 { width: 1rem; height: 1rem; border: 1.8px solid var(--dm-muted); border-radius: 2px; flex: none; }
</style>
