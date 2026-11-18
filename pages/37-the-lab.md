---
layout: default
outline: 37
tag: 'Wrap-up'
clicks: 5
---

# Your turn

<!--
Most of this you already do for pipelines: a test case, a pinned version, a run log, a red build. What's new is that the thing under test takes a different route every time, so you count instead of comparing once. In the lab you go round the loop yourself, on a deliberately bare agent: a short Python loop with one or two tools and a prompt read from a markdown file, a small model through an API, and an internal Python library we invented, so the model has never seen it. Every run leaves a trace in Phoenix. [speaker: confirm the setup against the lab owner's draft]

[click] First, ask it a few questions by hand and judge the answers yourself. You'll feel quickly why nobody does that for long.

[click] Then run the twenty tasks we give you, each graded by unit tests, a few times over, and average. Now you have a count, not an impression.

[click] Open the failing runs in Phoenix and find the step that broke. Not just that it fails, but why.

[click] Fix the prompt or the tools, run the same tasks again, and compare old with new.

[click] Time left? The extension: think of a kind of question your set doesn't cover yet. You are not your users. Which tasks would you add? That's also your Monday: take twenty unhappy answers, write the reference for each, what a right answer must contain, check it with code, and run each a few times. Questions before the lab?
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><EvalLoop uid="57" compact :current="$clicks === 3 ? 'why' : $clicks === 4 ? 'better' : 'broken'" /></div>

<div class="lab57">
  <div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''" class="lab57-step">
    <div class="lab57-n">1</div><div class="lab57-t">Judge it by hand</div><div class="lab57-chip">You grade</div>
  </div></div>
  <div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''" class="lab57-step">
    <div class="lab57-n">2</div><div class="lab57-t">Run 20 tasks, a few times</div><div class="lab57-chip">Unit tests</div>
  </div></div>
  <div v-click><div :class="$clicks > 3 ? 'dg-dim' : ''" class="lab57-step">
    <div class="lab57-n">3</div><div class="lab57-t">Read the failing traces</div><div class="lab57-chip">Phoenix</div>
  </div></div>
  <div v-click><div :class="$clicks > 4 ? 'dg-dim' : ''" class="lab57-step">
    <div class="lab57-n">4</div><div class="lab57-t">Fix, re-run, compare</div><div class="lab57-chip">Prompt or tools</div>
  </div></div>
</div>

<div v-click class="mt-12 text-center text-xl font-bold" style="color: var(--dm-purple)">Extension: a question your set misses. Which tasks would you add?</div>

<style>
.lab57 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.5rem; margin-top: 9.5rem; }
.lab57-step { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 0.7rem; transition: opacity 0.3s; }
.lab57-n { width: 56px; height: 56px; border-radius: 9999px; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 22px; display: flex; align-items: center; justify-content: center; }
.lab57-t { font-size: 1.1rem; white-space: nowrap; font-weight: 700; color: var(--dm-navy); }
.lab57-chip { padding: 0.15rem 0.9rem; border-radius: 9999px; background: var(--dm-surface); border: 1px solid var(--dm-lilac); font-size: 0.95rem; font-weight: 700; color: var(--dm-navy); }
</style>
