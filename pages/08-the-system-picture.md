---
layout: default
outline: 8
tag: 'Can we measure it?'
clicks: 5
---

# An agent is more than a model

<!--
Here it is, with her question as the example.

[click] Something comes in: here, her question.

[click] The agent: a model with instructions and tools, going round a loop. Think, call a tool, look at the result, think again. Anthropic's definition: an agent is a model that directs its own process and tool use, typically a model using tools based on feedback from its environment, in a loop. You took this loop apart in Foundations; now we put it back in its surroundings. For her question it went round a few times: search, query, answer.

[click] The tools reach into an environment: for the knowledge agent, the organisation's documents and data.

[click] And something comes out: the answer, plus whatever the tools changed in the world. For the knowledge agent today, only the answer.

[click] Every agent you'll build is this picture; only what's inside the boxes changes. And look at that loop: it goes round several times, each step building on the one before, so one early slip is carried to the end, and the wrong answer doesn't say which step it was. Anthropic's words: mistakes "propagate and compound". Like a pipeline where an early step silently drops rows: all you see is a wrong total. That's the third tag: many steps. We put numbers on it after the break.
-->

<DmSystem uid="08" :step="$clicks" :hi="$clicks >= 5 ? ['loop'] : []" style="max-height: 24rem">
  <!-- click 5: the third tag, on the loop; "same boxes, different contents" is spoken, not shown -->
  <g v-if="$clicks >= 5">
    <foreignObject x="290" y="-56" width="240" height="40"><div style="display:flex;justify-content:center;align-items:center;height:40px"><DmHard kind="steps" style="font-size:18px" /></div></foreignObject>
    <text x="492" y="8" style="font-size:17px;fill:var(--dm-muted)">One early slip</text>
    <text x="492" y="30" style="font-size:17px;fill:var(--dm-muted)">carries to the end</text>
  </g>
</DmSystem>

<style>
:deep(.dsy-take) { display: none; }
</style>
