---
layout: default
outline: 16
tag: 'Grading'
loop: broken
clicks: 4
---

# Four things to check in one run

<!--
You have references. Now you have to check runs against them: many runs, several trials each. By hand, that doesn't scale. And look at one good run: there isn't one thing to check.

[click] Did the search find the right runbook page?

[click] Did the query return the right rows?

[click] Did it rerun the job, and only once?

[click] Is the explanation right? Four checkpoints in one run. Who checks each one?
-->

<svg class="dg" viewBox="0 0 860 220" style="margin-top: 3.6rem">
  <defs>
    <marker id="arr-15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-navy)"/></marker>
  </defs>
  <text x="0" y="14" class="dg-cap" style="font-size:12px;fill:var(--dm-muted)">ONE GOOD RUN</text>
  <text x="0" y="42" style="font-size:19px;fill:var(--dm-muted)">“Why is the sales dashboard empty this morning?”</text>
  <!-- the four spans -->
  <template v-for="(s, i) in [['SEARCH', '“late load” page'], ['QUERY', 'yesterday: 0 rows'], ['ORCHESTRATOR', 'ingest failed, rerun'], ['ANSWER', '“…data is back”']]" :key="s[0]">
    <rect :x="i * 221" y="146" width="197" height="70" rx="3" style="fill:var(--dm-navy)"/>
    <text :x="i * 221 + 16" y="172" class="dg-cap" style="font-size:12px;fill:#b3a7f2">{{ s[0] }}</text>
    <text :x="i * 221 + 16" y="200" style="font-size:17px;font-weight:700;fill:#fff">{{ s[1] }}</text>
    <path v-if="i < 3" :d="`M${i * 221 + 199} 181 H${i * 221 + 219}`" class="dg-line" marker-end="url(#arr-15)"/>
  </template>
  <!-- a checkpoint pin per span, one per click; the newest violet, earlier ones grey -->
  <template v-for="(p, i) in ['right page?', 'right rows?', 'rerun once?', 'right explanation?']" :key="p">
    <g :style="{ opacity: $clicks >= i + 1 ? 1 : 0, transition: 'opacity 0.3s' }">
      <rect :x="i * 221 + 5" y="70" width="187" height="40" rx="20" :style="$clicks === i + 1 ? 'fill:var(--dm-purple);stroke:none' : 'fill:#fff;stroke:var(--dm-muted);stroke-width:1.2'"/>
      <text :x="i * 221 + 98.5" y="96" text-anchor="middle" :style="'font-size:17px;font-weight:700;' + ($clicks === i + 1 ? 'fill:#fff' : 'fill:var(--dm-muted)')">{{ p }}</text>
      <path :d="`M${i * 221 + 98.5} 110 V140`" :style="'stroke-width:2;' + ($clicks === i + 1 ? 'stroke:var(--dm-purple)' : 'stroke:var(--dm-muted)')"/>
      <circle :cx="i * 221 + 98.5" cy="146" r="6" :style="$clicks === i + 1 ? 'fill:var(--dm-purple);stroke:#fff;stroke-width:2' : 'fill:var(--dm-muted);stroke:#fff;stroke-width:2'"/>
    </g>
  </template>
</svg>
