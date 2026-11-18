---
layout: default
outline: 17
tag: 'Does it work?'
clicks: 4
---

# When it answers, check what it must say

<!--
The second kind: the agent answers in words. A summary, an explanation, a comparison.

[click] A full reference answer rarely works here: two good answers never match word for word. So the reference is a short list: the facts a right answer must contain, written by an expert. For "who has worked on topic X?", the people it has to name.

[click] Then two graders. Code for what you can match: does it name all three? This one names two: it fails. And a model judge for what you can't match: does every claim come from the sources it cites?

[click] When there's no reference, in production for instance, you can still grade against a rule: every claim backed by a source it found. A judge can check that without knowing the right answer, but it can't tell you who is missing.

[click] And an answer changes from run to run, so run each task several times and take the average.
-->

<div class="tk-body">
<div class="tk-chip"><span class="i-ph-chat-text-bold tk-icon" />Answers<span class="tk-n">TASK 2 OF 4</span></div>

<div class="flex items-center gap-8 mt-5" :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
  <div class="px-4 py-3 rounded-xl" style="width: 21rem; background: #fff; border: 1.5px solid var(--dm-card-border)">
    <div class="tk-cap" style="color: var(--dm-muted)">INPUT</div>
    <div class="font-bold mt-1 text-xl">Who has worked on topic X?</div>
  </div>
  <div v-click="1">
    <div class="tk-cap">REFERENCE</div>
    <div class="flex gap-2 mt-2">
      <span v-for="p in ['person A', 'person B', 'person C']" :key="p" class="px-2 py-1 rounded font-bold whitespace-nowrap" style="background: var(--dm-lilac)">{{ p }}</span>
    </div>
  </div>
</div>

<div v-click="2" class="flex items-start gap-5 mt-5" :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
  <div class="px-4 py-3 rounded-xl" style="width: 11rem; background: #fff; border: 1.5px solid var(--dm-card-border)">
    <div class="tk-cap" style="color: var(--dm-muted)">ONE ANSWER</div>
    <div class="font-bold mt-1">Names A and B</div>
  </div>
  <div class="text-2xl" style="color: var(--dm-muted); margin-top: 1.1rem">→</div>
  <div style="margin-top: 0.6rem">
    <div class="tk-grader">names all 3? <span style="color: #ff9e8a">✗ 2 of 3</span></div>
    <div class="tk-under">code</div>
  </div>
  <div style="margin-top: 0.6rem">
    <div class="tk-grader">every claim from its sources? ✓</div>
    <div class="tk-under">model judge</div>
  </div>
</div>

<div v-click="3" class="flex items-start gap-5 mt-5" :class="{ 'dg-dim': $clicks >= 4 }" style="transition: opacity 0.3s">
  <div class="px-4 py-3 rounded-xl" style="width: 11rem; border: 1.5px dashed var(--dm-muted)">
    <div class="tk-cap" style="color: var(--dm-muted)">NO REFERENCE</div>
    <div class="mt-1" style="color: var(--dm-muted)">in production</div>
  </div>
  <div class="text-2xl" style="color: var(--dm-muted); margin-top: 1.1rem">→</div>
  <div style="margin-top: 0.6rem">
    <div class="tk-grader">every claim backed?</div>
    <div class="tk-under">model judge</div>
  </div>
  <div class="text-lg" style="color: var(--dm-muted); margin-top: 1.1rem">can't see who is missing</div>
</div>

<div v-click="4" class="tk-take">An answer varies: run it several times, take the average</div>
</div>

<style>
.tk-body { display: flex; flex-direction: column; height: 22.6rem; }
.tk-chip { display: inline-flex; align-self: flex-start; align-items: center; gap: 0.55rem; padding: 0.35rem 0.9rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.05rem; color: var(--dm-navy); white-space: nowrap; }
.tk-icon { font-size: 1.4rem; color: var(--dm-purple); }
.tk-n { margin-left: 0.4rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; font-weight: 400; letter-spacing: 0.14em; color: var(--dm-muted); }
.tk-cap { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.tk-grader { padding: 0.5rem 1rem; border-radius: 6px; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 1.05rem; white-space: nowrap; }
.tk-under { margin-top: 0.25rem; font-size: 0.85rem; color: var(--dm-muted); }
.tk-take { margin-top: auto; font-weight: 700; font-size: 1.3rem; color: var(--dm-purple); }
</style>
