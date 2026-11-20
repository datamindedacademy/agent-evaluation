---
layout: default
outline: 13
tag: 'One run'
loop: broken
clicks: 4
---

# The reference comes from the last ticket

<!--
For our question, where does the reference come from? From the last time it happened. The data owner closed a ticket when the sales dashboard went empty, and the ticket says what mattered.

[click] The cause: the ingest load failed.

[click] The action: rerun it, once.

[click] The state now: yesterday's data is back. Those are the must-haves.

[click] The job id, the list of affected tables: useful, but they depend on who asks, so they stay out of the must-haves.
-->

<div class="flex items-start gap-6 mt-8">
  <!-- state 01: the closed ticket; a line lights as it lifts into the reference -->
  <div class="px-6 py-5 rounded-xl" style="width: 22rem; flex: none; background: var(--dm-surface)">
    <div class="flex items-center gap-3">
      <span class="cap13" style="color: var(--dm-muted)">TICKET</span>
      <span class="px-2 rounded-full text-sm font-bold" style="background: #e2e1ea; color: var(--dm-muted)">closed</span>
    </div>
    <div class="font-bold mt-2" style="font-size: 1.3rem; color: var(--dm-navy)">Sales dashboard empty</div>
    <div class="text-sm" style="color: var(--dm-muted)">closed by the data owner</div>
    <div class="flex flex-col gap-3 mt-5">
      <div v-for="(b, i) in [['80%', 1], ['92%', 0], ['64%', 2], ['86%', 3], ['58%', 0]]" :key="i" class="rounded-full" :style="{ width: b[0], height: '0.7rem', background: b[1] && $clicks >= b[1] ? 'var(--dm-purple)' : '#d8d7e0', opacity: b[1] && $clicks > b[1] ? 0.45 : 1, transition: 'all 0.3s' }" />
    </div>
  </div>
  <div class="self-center text-4xl" style="color: var(--dm-muted)">→</div>
  <!-- the reference card, filled one must-have per click -->
  <div style="width: 25rem; flex: none">
    <div class="px-6 py-5 rounded-xl" style="background: #fff; border: 2px solid var(--dm-purple); min-height: 14.5rem">
      <div class="cap13">REFERENCE</div>
      <div class="cap13 mt-3" style="color: var(--dm-muted)">MUST HAVE</div>
      <div class="flex flex-col gap-3 mt-3">
        <div v-for="(r, i) in [['CAUSE', 'ingest load failed'], ['ACTION', 'rerun once'], ['STATE', 'data back']]" :key="r[0]" v-click="i + 1">
          <div class="grid items-baseline" style="grid-template-columns: 6rem 1fr">
            <span class="cap13">{{ r[0] }}</span>
            <span class="font-bold" style="font-size: 1.3rem; color: var(--dm-navy)">{{ r[1] }}</span>
          </div>
        </div>
      </div>
    </div>
    <div v-click="4" class="mt-4 pt-3" style="border-top: 1.5px dashed #b9b8c9; color: var(--dm-muted)">
      <div class="font-bold">extras: job id, affected tables</div>
      <div class="text-sm">depends on who asks</div>
    </div>
  </div>
</div>

<style>
.cap13 { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 0.75rem; letter-spacing: 0.08em; color: var(--dm-purple); }
</style>
