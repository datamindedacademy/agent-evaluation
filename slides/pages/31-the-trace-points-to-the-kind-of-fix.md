---
layout: default
outline: 31
tag: 'Improve it'
loop: fix
clicks: 5
---

# The trace points to the kind of fix

<!--
Last slide's count is still on top: the wrong runbook page three times, the wrong date filter once. The count tells you where to look; the trace tells you what kind of fix.

[click] A wrong tool, or a tool used wrongly: fix the tools, often just their descriptions.

[click] The right tool, but information missing from what the agent sees: fix the context.

[click] The information itself wrong or missing: fix the data.

[click] Everything right in front of it and still bad reasoning: then, and only then, the model.

[click] For us: the most common first mistake, the wrong runbook page, points straight at the tools card, and the others step back. A late-load question got the dashboard-refresh page. That's a tool problem, not a prompt problem. The fix is a better description for the search tool, so the agent searches for the data, not the dashboard. The prompt line from Monday can go.

Source: Anthropic, Writing effective tools for agents, 11 Sep 2025, https://www.anthropic.com/engineering/writing-tools-for-agents ("lots of tool errors for invalid parameters might suggest tools could use clearer descriptions or better examples"). The four kinds are our own grouping.
TODO: [speaker: the four kinds of fix (tools, context, data, model) as your own grouping]
VERIFY: the four kinds of fix as the speaker's own grouping.
-->

<div class="grid grid-cols-4 gap-x-5 fix29" style="margin-top: 0.8rem">
  <!-- the tally from the last slide, as the starting point -->
  <div class="tally29 col-span-2" :style="{ opacity: $clicks >= 5 ? 1 : 0.9 }">
    <span class="tl29" style="color: var(--dm-purple)">wrong runbook page</span>
    <span class="tl29" style="color: var(--dm-purple)">×3</span>
    <svg viewBox="0 0 40 24" width="40" height="24"><path d="M6 2 V22 M18 2 V22 M30 2 V22" style="stroke:var(--dm-purple);stroke-width:3;stroke-linecap:round"/></svg>
  </div>
  <div class="tally29 col-span-2 dg-dim">
    <span class="tl29" style="color: var(--dm-muted)">wrong date filter</span>
    <span class="tl29" style="color: var(--dm-muted)">×1</span>
    <svg viewBox="0 0 40 24" width="40" height="24"><path d="M6 2 V22" style="stroke:var(--dm-muted);stroke-width:3;stroke-linecap:round"/></svg>
  </div>
  <!-- click 5: the most common first mistake points at one kind of fix -->
  <div class="link29"><div v-click="5" class="stem29" /></div>
  <div class="col-span-3" />
  <div v-for="(f, i) in [
    ['i-ph-wrench-bold', 'TOOLS', 'wrong tool, or used wrongly'],
    ['i-ph-stack-bold', 'CONTEXT', 'missing from what it sees'],
    ['i-ph-database-bold', 'DATA', 'wrong or missing at the source'],
    ['i-ph-cpu-bold', 'MODEL', 'all there, still bad reasoning']
  ]" :key="f[1]" v-click="i + 1">
    <div class="card29" :class="{ 'dg-dim': $clicks >= 5 && i > 0, lit29: $clicks >= 5 && i === 0, now29: $clicks === i + 1 }">
      <div :class="f[0]" class="text-4xl" />
      <div class="cap29">{{ f[1] }}</div>
      <div class="sign29">{{ f[2] }}</div>
    </div>
  </div>
  <div v-click="5" class="fixline29 col-span-4">Fix: search tool, better description</div>
</div>

<style>
.fix29 .tally29 { display: flex; align-items: center; gap: 0.7rem; }
.fix29 .tl29 { font-size: 1.3rem; font-weight: 700; }
.fix29 .link29 { height: 2.4rem; display: flex; justify-content: center; }
.fix29 .stem29 { width: 3px; height: 100%; background: var(--dm-purple); }
.fix29 .card29 { height: 10.5rem; padding: 1.1rem 1rem; border: 2px solid var(--dm-navy); border-radius: 0.75rem; background: #fff; color: var(--dm-navy); transition: border-color 0.3s, background 0.3s, color 0.3s, opacity 0.3s; }
.fix29 .card29.now29 { border-color: var(--dm-purple); color: var(--dm-purple); }
.fix29 .card29.lit29 { border-color: var(--dm-purple); background: var(--dm-authentic); color: var(--dm-purple); }
.fix29 .card29.dg-dim { border-color: var(--dm-muted); color: var(--dm-muted); }
.fix29 .cap29 { margin-top: 0.7rem; font-family: 'DM Sans', Arial, sans-serif; font-size: 0.95rem; font-weight: 700; letter-spacing: 0.08em; }
.fix29 .sign29 { margin-top: 0.5rem; font-size: 1.05rem; line-height: 1.3; color: var(--dm-navy); }
.fix29 .card29.dg-dim .sign29 { color: var(--dm-muted); }
.fixline29 { margin-top: 0.9rem; font-size: 1.5rem; font-weight: 700; line-height: 1.3; color: var(--dm-purple); }
</style>
