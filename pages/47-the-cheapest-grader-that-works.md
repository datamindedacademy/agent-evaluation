---
layout: default
outline: 47
tag: 'Judging: code, LLM or human'
atlas: true
---

# Use the cheapest grader that <span class="dm-accent">works</span>

<!--
Think of marking exams. If the question is multiple choice, you use the answer sheet. If it is an essay, you need a teacher. Graders work the same way.

[click] First, code. A script checks the answer: an exact match, a database row, a tool call. It is fast, free, and gives the same verdict every time. You've seen one already: the Atlas retrieval benchmark knows which chunk each question came from, so the score is exact, 0.5 for the right chunk at rank 2.

[click] Second, an LLM, for what code can't judge: is the answer grounded, is the tone right. It is flexible, but it costs more, varies between runs, and has to be checked.

[click] Third, humans, who are slow and expensive, so we use them to validate the other two, and for the answers nobody else can judge. Climb the ladder only when the step below can't do it.
-->

<svg class="dg" viewBox="0 0 860 330">
  <g v-click="3">
    <g class="dg-node"><rect x="80" y="10" width="400" height="90" rx="3"/></g>
    <text x="96" y="34" class="dg-cap">HUMAN</text>
    <text x="96" y="66" style="font-size:17px;font-weight:700">Slow, expensive: validates the rest</text>
  </g>
  <g v-click="2">
    <g class="dg-node"><rect x="40" y="115" width="400" height="90" rx="3"/></g>
    <text x="56" y="139" class="dg-cap">LLM</text>
    <text x="56" y="171" style="font-size:17px;font-weight:700">Flexible, but varies and needs checking</text>
  </g>
  <g v-click="1">
    <g class="dg-node"><rect x="0" y="220" width="400" height="90" rx="3"/></g>
    <text x="16" y="244" class="dg-cap">CODE</text>
    <text x="16" y="276" style="font-size:17px;font-weight:700">Fast, cheap, same verdict every time</text>
    <g class="dg-dim">
      <g class="dg-node"><rect x="450" y="196" width="410" height="124" rx="3"/></g>
      <text x="464" y="216" class="dg-cap">TOP 5 CHUNKS FROM PUBLICATIONS</text>
      <rect x="464" y="241" width="230" height="18" fill="var(--dm-authentic)"/>
      <g style="font-size:12px">
        <text x="470" y="236">1</text><text x="500" y="236">#398</text>
        <text x="470" y="254">2</text><text x="500" y="254" style="font-weight:700">#412</text><text x="690" y="254" text-anchor="end" style="fill:var(--dm-purple);font-weight:700">expected</text>
        <text x="470" y="272">3</text><text x="500" y="272">#413</text>
        <text x="470" y="290">4</text><text x="500" y="290">#57</text>
        <text x="470" y="308">5</text><text x="500" y="308">#1203</text>
      </g>
      <text x="720" y="268" style="font-family:'El Messiri',serif;font-size:46px;font-weight:700;fill:var(--dm-purple)">0.5</text>
      <text x="720" y="288" class="dg-note">expected at rank 2</text>
    </g>
  </g>
</svg>
