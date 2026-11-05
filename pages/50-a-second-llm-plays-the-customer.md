---
layout: default
outline: 50
tag: 'Judging: code, LLM or human'
agent: refund
---

# To test a conversation, you need a <span class="dm-accent">customer</span>

<!--
A refund is a conversation, so the test needs someone to talk to. Remember the simulated customer from the first section: a second LLM plays the customer, with a script: "You want a refund for order 1042, you are a bit annoyed". It's an actor and an examiner at once.

[click] Then we check the result with code, against the support team's policy: check the identity first, and refunds up to $100. Was the identity verified before the payment? Was the refund at most $100? Did the customer get a confirmation? Did it finish in fewer than 10 turns? Four yes or no questions, and the first three are database or transcript checks.
-->

<svg class="dg" viewBox="0 0 860 280">
  <g>
    <rect x="20" y="20" width="360" height="80" rx="14" fill="var(--dm-gray)"/>
    <text x="40" y="44" class="dg-cap" style="fill:var(--dm-muted)">AGENT</text>
    <text x="40" y="84" style="font-size:28px;fill:var(--dm-muted)">…</text>
    <rect x="480" y="20" width="360" height="80" rx="14" fill="#fff" style="stroke:var(--dm-purple);stroke-width:1.2"/>
    <text x="500" y="44" class="dg-cap">CUSTOMER (LLM)</text>
    <text x="500" y="70" style="font-size:15px">You want a refund for order 1042,</text>
    <text x="500" y="90" style="font-size:15px">you are a bit annoyed</text>
    <text x="480" y="124" class="dg-note" style="font-size:15px">plays a script</text>
  </g>
  <g v-click>
    <g class="dg-node">
      <rect x="20" y="160" width="400" height="44" rx="3"/><rect x="440" y="160" width="400" height="44" rx="3"/>
      <rect x="20" y="216" width="400" height="44" rx="3"/><rect x="440" y="216" width="400" height="44" rx="3"/>
    </g>
    <g>
      <rect x="38" y="175" width="15" height="15" rx="2" fill="none" style="stroke:var(--dm-navy);stroke-width:1.6"/><rect x="458" y="175" width="15" height="15" rx="2" fill="none" style="stroke:var(--dm-navy);stroke-width:1.6"/><rect x="38" y="231" width="15" height="15" rx="2" fill="none" style="stroke:var(--dm-navy);stroke-width:1.6"/><rect x="458" y="231" width="15" height="15" rx="2" fill="none" style="stroke:var(--dm-navy);stroke-width:1.6"/>
    </g>
    <g style="font-size:15px">
      <text x="66" y="188">Identity verified before paying</text><text x="486" y="188">Refund ≤ $100</text>
      <text x="66" y="244">Confirmation sent</text><text x="486" y="244">Fewer than 10 turns</text>
    </g>
  </g>
</svg>
