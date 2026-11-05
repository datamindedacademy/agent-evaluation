---
layout: default
outline: 49
tag: 'Judging: code, LLM or human'
agent: refund
---

# Never believe what it says it <span class="dm-accent">did</span>

<!--
Remember the refund agent, the cashier who can open the till. Atlas only reads, so it leaves nothing behind but an answer. The refund agent acts. A customer writes in, it looks up the order and pays through the payments API. Now what does "it worked" mean?

[click] Not what the agent says. A chat can end with "Your refund is on its way!" while the payment was never made. Like a waiter who says the kitchen has your order, when nobody told the kitchen.

[click] The outcome is the state of the database: is there one refund row, for the right order, for the right amount? That is a code grader, and it is as cheap and exact as the one for Atlas retrieval.
-->

<svg class="dg" viewBox="0 -40 860 240">
  <g v-click>
    <rect x="20" y="50" width="340" height="76" rx="14" fill="var(--dm-gray)"/>
    <text x="40" y="76" class="dg-cap" style="fill:var(--dm-muted)">AGENT</text>
    <text x="40" y="106" style="font-size:18px;fill:var(--dm-muted)">Your refund is on its way!</text>
    <text x="395" y="106" text-anchor="middle" style="font-family:'El Messiri',serif;font-size:56px;font-weight:700;fill:var(--dm-muted)">?</text>
  </g>
  <g v-click>
    <text x="470" y="42" class="dg-cap">PAYMENTS</text>
    <g class="dg-node"><rect x="470" y="50" width="380" height="76" rx="3"/></g>
    <text x="490" y="95" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">order 1042 · refund · $40</text>
    <text x="826" y="98" text-anchor="middle" style="font-size:26px;font-weight:700;fill:var(--dm-green)">✓</text>
    <text x="470" y="156" class="dg-cap">OUTCOME: THE DATABASE STATE</text>
  </g>
</svg>
