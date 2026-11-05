---
layout: default
outline: 4
tag: Intro
---

# The questions for today

<!--
To answer those three questions we need five things, and they are the five sections of today. First: why is this so hard?

[click] Then: what do we test it on?

[click] After the break: how does it fail, and where do we see it?

[click] Then: who decides an answer is right, and is the new version really better?

[click] And last: what keeps the world still, so the result is repeatable, and which tools do the work for you? Let's start with the first: why is this so hard?
-->

<div class="qt mt-4">
  <div class="qrow qhead"><span /><span>QUESTION</span><span>WHERE</span></div>
  <div class="qrow hot"><span class="n">1</span><span>Why is this so hard?</span><span class="w">Why agents are hard to evaluate</span></div>
  <div v-click class="qrow"><span class="n">2</span><span>What do we test it on?</span><span class="w">Designing the test set</span></div>
  <div v-click class="qrow"><span class="n">3</span><span>How does it fail, and where do we see it?</span><span class="w">The typical mistakes, in traces</span></div>
  <div v-click class="qrow"><span class="n">4</span><span>Who decides it's right? Is the new version better?</span><span class="w">Judging: code, LLM or human</span></div>
  <div v-click class="qrow"><span class="n">5</span><span>What keeps it repeatable, and what tools help?</span><span class="w">What's underneath, and the tools</span></div>
</div>

<style>
.qrow { display:grid; grid-template-columns: 2.2rem 1fr 18rem; gap:0.8rem; align-items:center; padding:0.55rem 0.8rem; border-bottom:1px solid var(--dm-card-border); font-size:0.95rem }
.qrow .n { color:var(--dm-purple); font-family: ui-monospace, Menlo, monospace; font-weight:700 }
.qrow .w { color:var(--dm-muted) }
.qhead { font-family: ui-monospace, Menlo, monospace; font-size:0.6rem; letter-spacing:0.14em; color:var(--dm-purple) }
.hot, .hot .w { color:var(--dm-purple); font-weight:700 }
</style>
