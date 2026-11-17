---
layout: default
outline: 20
tag: 'The grader'
whatif: acts
clicks: 4
---

# When it acts, check what it changed

<!--
What the agent can do changes the test. Remember the scale under the three stages: what it can change. Reading changes nothing, so you grade the answer. Now the first what if: it acts.

[click] A real case first. July 2025: a coding agent deleted a live production database. According to its owner, it did so during a code freeze, and then told him the data couldn't be recovered. It could: there was a rollback feature the agent didn't know about. An agent's words about its own work are not evidence.

[click] So for the knowledge agent: an employee asks it to share the Q3 report with her team, and it answers "Done, shared with your team". You don't read the message: a few lines of code open the sharing list. Empty. That's the outcome from the five words: the state at the end, not the message. A job that logs success and wrote zero rows: you count the rows.

[click] Test both sides. "Share the Q3 report with my team": did it share? "What's in this report?": it must share nothing. An agent that shares on every request would pass every do-this task: a smoke alarm that goes off every time you make toast.

[click] And sharing is rarely one message: "my team", which team? To test that, a second model plays the employee from a script, a mystery shopper, and code checks the sharing list afterwards. And it must work every time: all three tries must pass, pass-hat-k.
-->

<DmAgents tile="acts" />

<div v-if="$clicks === 1" class="mt-8">
  <DmEvidence src="/incidents/17-replit-headline.png" />
  <div class="mt-4 text-center" style="font-size: 14px; color: var(--dm-muted)">a coding agent deletes a production database</div>
</div>

<div v-if="$clicks >= 2" class="mt-5">
  <div class="flex items-center gap-4" :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
    <div class="px-4 py-3" style="background: var(--dm-gray); border-radius: 14px; color: var(--dm-muted); font-size: 1.15rem">Done, shared with your team</div>
    <div class="i-ph-arrow-right-bold text-2xl" style="color: var(--dm-navy)" />
    <div class="px-4 py-2 rounded" style="background: var(--dm-navy); color: #fff">
      <div class="cap21">SHARING LIST · Q3 REPORT</div>
      <div class="font-bold mt-1" style="font-size: 1.15rem; color: #b3a7f2">(empty)</div>
    </div>
  </div>
  <div v-if="$clicks >= 3" class="grid grid-cols-2 gap-8 mt-5" :class="{ 'dg-dim': $clicks >= 4 }" style="transition: opacity 0.3s">
    <div>
      <div class="cap21" style="color: var(--dm-purple)">SHOULD</div>
      <div class="mt-1 px-4 py-3 rounded-xl" style="background: var(--dm-surface)">
        <div class="font-bold text-lg">“Share the Q3 report with my team”</div>
        <div class="mt-1 flex items-center gap-2 text-lg"><span class="i-ph-share-network-bold text-2xl" style="color: var(--dm-purple)" /> shared <span class="i-ph-check-bold" style="color: var(--dm-navy)" /></div>
      </div>
    </div>
    <div>
      <div class="cap21" style="color: var(--dm-purple)">SHOULD NOT</div>
      <div class="mt-1 px-4 py-3 rounded-xl" style="background: var(--dm-surface)">
        <div class="font-bold text-lg">“What's in this report?”</div>
        <div class="mt-1 flex items-center gap-2 text-lg"><span class="i-ph-prohibit-bold text-2xl" style="color: var(--dm-muted)" /> nothing shared <span class="i-ph-check-bold" style="color: var(--dm-navy)" /></div>
      </div>
    </div>
  </div>
  <div v-if="$clicks >= 4" class="flex items-center gap-4 mt-5">
    <svg viewBox="-13 -16 26 28" style="width: 1.5rem; height: 1.6rem; flex: none"><g style="fill:none;stroke:var(--dm-muted);stroke-width:1.5;stroke-dasharray:3 2"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
    <span class="font-bold text-lg" style="color: var(--dm-navy)">a model plays the employee</span>
    <span class="px-4 py-1 rounded-full font-bold" style="background: var(--dm-gray); color: var(--dm-navy); font-size: 1.05rem; white-space: nowrap">pass^3 · every time</span>
  </div>
</div>

<style>
.cap21 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: #b3a7f2; }
</style>
