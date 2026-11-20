---
layout: default
outline: 18
tag: 'Grading'
loop: broken
clicks: 4
---

# One grader per checkpoint

<!--
Back to our four checkpoints.

[click] The search: code. Is the late-load page in the top three results?

[click] The query: code again. Does it return the same rows as a query we trust?

[click] The rerun: code, but look in the right place. Ask the orchestrator how many times the job ran; don't believe the agent's words.

[click] The explanation: code can't judge that, and that's where the model comes in. Three of the four checkpoints are plain code, and that's usual. And no, the test doesn't rerun your production jobs; we'll get to where it runs.
-->

<svg class="dg" viewBox="0 0 860 310" style="margin-top: 1.4rem">
  <defs>
    <marker id="arr-17" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-muted)"/></marker>
  </defs>
  <text x="0" y="14" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">ONE GOOD RUN</text>
  <text x="0" y="42" style="font-size:19px;fill:var(--dm-muted)">“Why is the sales dashboard empty this morning?”</text>
  <!-- the trace from the four checkpoints, in grey -->
  <template v-for="(s, i) in [['SEARCH', '“late load” page'], ['QUERY', 'yesterday: 0 rows'], ['ORCHESTRATOR', 'ingest failed, rerun'], ['ANSWER', '“…data is back”']]" :key="s[0]">
    <rect :x="i * 221" y="146" width="197" height="70" rx="3" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.2"/>
    <text :x="i * 221 + 16" y="172" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">{{ s[0] }}</text>
    <text :x="i * 221 + 16" y="200" style="font-size:17px;font-weight:700;fill:var(--dm-muted)">{{ s[1] }}</text>
    <path v-if="i < 3" :d="`M${i * 221 + 199} 181 H${i * 221 + 219}`" style="stroke:var(--dm-muted);stroke-width:1.2;fill:none" marker-end="url(#arr-17)"/>
  </template>
  <template v-for="(p, i) in ['right page?', 'right rows?', 'rerun once?', 'right explanation?']" :key="p">
    <rect :x="i * 221 + 5" y="70" width="187" height="40" rx="20" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.2"/>
    <text :x="i * 221 + 98.5" y="96" text-anchor="middle" style="font-size:17px;font-weight:700;fill:var(--dm-muted)">{{ p }}</text>
    <path :d="`M${i * 221 + 98.5} 110 V140`" style="stroke:var(--dm-muted);stroke-width:2"/>
    <circle :cx="i * 221 + 98.5" cy="146" r="6" style="fill:var(--dm-muted);stroke:#fff;stroke-width:2"/>
  </template>
  <!-- a grader tag lands under each checkpoint, one per click -->
  <template v-for="(g, i) in [['CODE', 'top 3'], ['CODE', 'same rows'], ['CODE', 'orchestrator: 1 rerun'], ['MODEL', '?']]" :key="i">
    <g :style="{ opacity: $clicks >= i + 1 ? 1 : 0, transition: 'opacity 0.3s' }">
      <path :d="`M${i * 221 + 98.5} 216 V238`" :style="'stroke-width:2;' + (i === 3 ? 'stroke:var(--dm-purple)' : 'stroke:var(--dm-navy)')"/>
      <rect :x="i * 221" y="238" width="197" height="66" rx="6" :style="i === 3 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-navy)'"/>
      <text :x="i * 221 + 16" y="262" class="dg-cap" style="font-size:12px" :style="i === 3 ? 'fill:#fff' : 'fill:#b3a7f2'">{{ g[0] }}</text>
      <text :x="i * 221 + 16" :y="i === 3 ? 294 : 290" :style="i === 3 ? 'font-size:28px;font-weight:700;fill:#fff' : 'font-size:16px;font-weight:700;fill:#fff'">{{ g[1] }}</text>
    </g>
  </template>
</svg>
