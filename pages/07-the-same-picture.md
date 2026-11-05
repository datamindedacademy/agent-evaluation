---
layout: default
outline: 7
tag: Why agents are hard to evaluate
clicks: 5
---

# Every agent is the same picture

<!--
Let's draw one, with the researcher's question as the example.

[click] Something comes in. Here, her question. For other agents it's a customer's message, or a whole conversation.

[click] The agent: a model with instructions and tools, going round a loop. Think, call a tool, look at the result, think again. For her question, Atlas went round it a few times: search, query, answer.

[click] The tools reach into an environment. For Atlas, the lab's documents and some data. For other agents, a database, an API, a folder of files.

[click] And something comes out: an answer, plus whatever the tools changed in the world. For Atlas, only the answer.

[click] Every agent you'll build is this picture; only what's inside the boxes changes. And look at what it is: not a function, but a system that keeps moving. In some boxes you hold the controls, in others you don't, and which is which depends on your use case. To say anything true about it, you have to measure it, and make that measurement repeatable. The problems that make this hard live in the boxes, not in the kind of agent.
-->

<svg class="dg mt-6" viewBox="0 0 860 380" style="max-height: 25rem">
  <g transform="translate(45 10)">
    <SystemPicture :show="Math.min($clicks, 4)" />
    <g :class="$clicks > 4 ? 'dg-dim' : ''" style="font-size:13px">
      <text v-if="$clicks >= 1" x="0" y="132" class="dg-note" style="font-size:13px">Compare the HfO₂ recipes, 2023–2025</text>
      <text v-if="$clicks >= 2" x="260" y="132" class="dg-note" style="font-size:13px">search · query · answer</text>
      <text v-if="$clicks >= 3" x="260" y="277" class="dg-note" style="font-size:13px">the lab's documents, data</text>
      <text v-if="$clicks >= 4" x="560" y="132" class="dg-note" style="font-size:13px">an answer</text>
    </g>
    <g v-if="$clicks >= 5">
      <text x="0" y="326" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">Any agent: same boxes, different contents</text>
      <text x="0" y="358" style="font-size:20px;font-weight:700;fill:var(--dm-purple)">A moving system: measure it, make it repeatable</text>
    </g>
  </g>
</svg>
