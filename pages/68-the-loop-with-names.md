---
layout: default
outline: 68
tag: Wrap-up
atlas: true
---

# Every unhappy answer goes through the same loop

<!--
Now back to the researcher. At the start we had three questions and no way to answer them. Here is the loop that answers them, every step named with what we learned.

[click] Step one: pick an unhappy answer. That's a task from a real failure, with an answer key. Designing the test set.

[click] Step two: find the reason. We opened the trace and saw the agent returned five chunks, all from one paper, and never called the tool that fetches the whole document. Poor context, and a skipped call.

[click] Step three: build the fix. A new instruction for the agent, a "compare papers" skill, that lists every matching paper first, then fetches each.

[click] Step four: check, and you've seen each of these pieces. On the same snapshot of the sources, the old agent still misses the 2023 paper and the new one finds both. Then re-run every question users were happy with, a few times each. 41 out of 41 still pass.

[click] If something regresses you go back to step three, and nothing ships with a regression. So: was it broken? Yes. Why? We saw it in the trace. Better or worse? Better: the old version missed the paper, the new one finds it, and nothing that worked broke. That is what lets us keep changing Atlas with confidence. And that's the Swiss cheese at work: a hole the user found in the last slice is now a test in the first.
-->

<svg class="dg" viewBox="0 0 860 360" style="margin-top:0.5rem">
  <defs>
    <marker id="arr-61" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arr-61r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#ff5a5f"/></marker>
  </defs>
  <g v-click>
    <text x="0" y="56" style="font-size:46px;font-weight:700;fill:var(--dm-purple)">1</text>
    <text x="0" y="108" style="font-size:17px;font-weight:700">Pick an unhappy answer</text>
    <path d="M0 122 H194" class="dg-line"/>
    <text x="0" y="156" style="font-size:17px"><tspan style="fill:var(--dm-coral);font-weight:700">✗</tspan> "Misses the 2023 paper"</text>
    <text x="0" y="196" style="font-size:16px;fill:var(--dm-purple)">A task with an answer key</text>
  </g>
  <g v-click>
    <path d="M192 44 H212" class="dg-line" marker-end="url(#arr-61)"/>
    <text x="222" y="56" style="font-size:46px;font-weight:700;fill:var(--dm-purple)">2</text>
    <text x="222" y="108" style="font-size:17px;font-weight:700">Find the reason</text>
    <path d="M222 122 H416" class="dg-line"/>
    <text x="222" y="156" style="font-size:17px;font-family:ui-monospace,Menlo,monospace">fetch_document</text>
    <text x="222" y="182" style="font-size:17px">never called</text>
    <text x="222" y="222" style="font-size:16px;fill:var(--dm-purple)">Read the trace,</text>
    <text x="222" y="244" style="font-size:16px;fill:var(--dm-purple)">name the mistake</text>
  </g>
  <g v-click>
    <path d="M414 44 H434" class="dg-line" marker-end="url(#arr-61)"/>
    <text x="444" y="56" style="font-size:46px;font-weight:700;fill:var(--dm-purple)">3</text>
    <text x="444" y="108" style="font-size:17px;font-weight:700">Build the fix</text>
    <path d="M444 122 H638" class="dg-line"/>
    <text x="444" y="156" style="font-size:17px">A "compare papers" skill:</text>
    <text x="444" y="182" style="font-size:17px">list every paper,</text>
    <text x="444" y="208" style="font-size:17px">fetch each whole paper</text>
    <text x="444" y="248" style="font-size:16px;fill:var(--dm-purple)">Change one thing</text>
  </g>
  <g v-click>
    <path d="M636 44 H656" class="dg-line" marker-end="url(#arr-61)"/>
    <text x="666" y="56" style="font-size:46px;font-weight:700;fill:var(--dm-purple)">4</text>
    <text x="666" y="108" style="font-size:17px;font-weight:700">Check for regressions</text>
    <path d="M666 122 H860" class="dg-line"/>
    <text x="666" y="156" style="font-size:17px">Same sources:</text>
    <text x="666" y="182" style="font-size:17px">old <tspan style="fill:var(--dm-coral);font-weight:700">✗</tspan>, new <tspan style="fill:var(--dm-green);font-weight:700">✓</tspan></text>
    <text x="666" y="208" style="font-size:20px;font-weight:700;fill:var(--dm-green)">41 / 41 still pass</text>
    <text x="666" y="248" style="font-size:16px;fill:var(--dm-purple)">Several runs, a judge</text>
  </g>
  <g v-click>
    <path d="M760 285 V322 H544 V298" style="stroke:var(--dm-coral);stroke-width:1.8;fill:none;stroke-dasharray:6 5" marker-end="url(#arr-61r)"/>
    <text x="652" y="346" text-anchor="middle" style="font-size:16px;fill:var(--dm-coral)">a regression? back to 3</text>
  </g>
</svg>
