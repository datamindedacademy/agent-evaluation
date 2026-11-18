---
layout: default
outline: 18
tag: 'Does it work?'
clicks: 4
---

# When it acts, check what it changed

<!--
The third kind: the agent acts. It calls a tool that changes something outside itself: shares a document, books a meeting, updates a ticket.

[click] A real case first. July 2025: a coding agent deleted a live production database. According to its owner, it did so during a code freeze, and then told him the data couldn't be recovered. It could: there was a rollback feature the agent didn't know about. An agent's words about its own work are not evidence.

[click] So here the reference isn't text: it's how the world should look afterwards, and the grader is code that looks. Someone asks the agent to share the Q3 report with their team, and it answers "Done, shared with your team". You don't read the message: a few lines of code open the sharing list. Empty. That's the outcome from the five words: the state at the end, not the message. A job that logs success and wrote zero rows: you count the rows.

[click] Test both sides. "Share the Q3 report with my team": did it share? "What's in this report?": it must share nothing. An agent that shares on every request would pass every do-this task: a smoke alarm that goes off every time you make toast.

[click] And sharing is rarely one message: "my team", which team? To test that, a second model plays the user from a script, a mystery shopper, and code checks the sharing list afterwards. And it must work every time: all three tries must pass, pass-hat-k.
-->

<div class="tk-body">
<div class="tk-chip"><span class="i-ph-hand-pointing-bold tk-icon" />Acts<span class="tk-n">TASK 3 OF 4</span></div>

<div v-if="$clicks === 1" class="mt-6">
  <DmEvidence src="/incidents/17-replit-headline.png" height="15rem" />
  <div class="mt-4 text-center" style="font-size: 14px; color: var(--dm-muted)">a coding agent deletes a production database</div>
</div>

<div v-if="$clicks >= 2" class="mt-5">
  <div class="flex items-end gap-4" :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
    <div class="px-4 py-3" style="background: var(--dm-gray); border-radius: 14px; color: var(--dm-muted); font-size: 1.15rem">Done, shared with your team</div>
    <div class="i-ph-arrow-right-bold text-2xl" style="color: var(--dm-navy); margin-bottom: 0.9rem" />
    <div>
      <div class="tk-cap">REFERENCE · THE STATE AFTERWARDS</div>
      <div class="mt-1 px-4 py-2 rounded" style="background: var(--dm-navy); color: #fff">
        <div class="tk-cap" style="color: #b3a7f2">SHARING LIST · Q3 REPORT</div>
        <div class="font-bold mt-1" style="font-size: 1.15rem; color: #b3a7f2">(empty)</div>
      </div>
    </div>
  </div>
  <div v-if="$clicks >= 3" class="grid grid-cols-2 gap-8 mt-5" :class="{ 'dg-dim': $clicks >= 4 }" style="transition: opacity 0.3s">
    <div>
      <div class="tk-cap">SHOULD</div>
      <div class="mt-1 px-4 py-3 rounded-xl" style="background: var(--dm-surface)">
        <div class="font-bold text-lg">“Share the Q3 report with my team”</div>
        <div class="mt-1 flex items-center gap-2 text-lg"><span class="i-ph-share-network-bold text-2xl" style="color: var(--dm-purple)" /> shared <span class="i-ph-check-bold" style="color: var(--dm-navy)" /></div>
      </div>
    </div>
    <div>
      <div class="tk-cap">SHOULD NOT</div>
      <div class="mt-1 px-4 py-3 rounded-xl" style="background: var(--dm-surface)">
        <div class="font-bold text-lg">“What's in this report?”</div>
        <div class="mt-1 flex items-center gap-2 text-lg"><span class="i-ph-prohibit-bold text-2xl" style="color: var(--dm-muted)" /> nothing shared <span class="i-ph-check-bold" style="color: var(--dm-navy)" /></div>
      </div>
    </div>
  </div>
</div>

<div v-if="$clicks >= 4" class="tk-take">pass^3: a model plays the user, and all three tries must pass</div>
</div>

<style>
.tk-body { display: flex; flex-direction: column; height: 22.6rem; }
.tk-chip { display: inline-flex; align-self: flex-start; align-items: center; gap: 0.55rem; padding: 0.35rem 0.9rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.05rem; color: var(--dm-navy); white-space: nowrap; }
.tk-icon { font-size: 1.4rem; color: var(--dm-purple); }
.tk-n { margin-left: 0.4rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; font-weight: 400; letter-spacing: 0.14em; color: var(--dm-muted); }
.tk-cap { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.tk-take { margin-top: auto; font-weight: 700; font-size: 1.3rem; color: var(--dm-purple); }
</style>
