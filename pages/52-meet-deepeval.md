---
layout: default
outline: 52
tag: 'Judging: code, LLM or human'
clicks: 4
---

# Meet <span class="dm-accent">DeepEval</span>: how good was the output?

<!--
The judges you just saw are easy to describe and tedious to build. DeepEval ships them ready-made. It's an open-source Python library from Confident AI, under the Apache 2.0 licence, and it's built to feel like pytest, the standard tool for unit tests. Think of a spell-checker with a pass mark: it scores a text, and below the mark the document is blocked.

[click] First, the test case: the input the user sent, the answer your app actually gave, and, if you have one, the answer you expected. That's one row of your test set.

[click] Then the metric: this is the judge. DeepEval has many ready-made ones, for example answer relevancy or hallucination, and you can write your own with plain-language criteria, here "is the answer correct?". Each metric gives the output a score between 0 and 1, and the threshold, the pass mark, turns that score into pass or fail. So you still end up with pass or fail, as on the last slide, with the score behind it. Most metrics are LLM judges, so they need checking against humans, which we get to in two slides.

[click] Last, assert_test: if the score is under the threshold, the test fails, exactly like a failing unit test. So it runs in CI, on every change, and the build goes red when quality drops.

[click] So use DeepEval to gate changes: a new prompt or model only ships if the tests stay green. It doesn't show you why something failed; that's what traces are for.
-->

<div class="flex items-center gap-4 mt-2">
  <img src="/tools/deepeval.svg" alt="DeepEval" style="height: 2.4rem" />
  <div>
    <div class="text-lg">Unit tests for LLM apps: a test case, a metric, a pass mark.</div>
    <div class="text-sm" style="color: var(--dm-muted)">Confident AI · Apache 2.0 · open source, runs with pytest</div>
  </div>
</div>

<div class="mt-5 mb-1 font-bold text-sm" style="color: var(--dm-muted); letter-spacing: 0.08em">HOW IT WORKS</div>

<svg class="dg" viewBox="0 0 860 270">
  <defs>
    <marker id="arr-n5d" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-node"><rect x="0" y="10" width="270" height="76" rx="3"/></g>
    <text x="14" y="34" class="dg-cap">TEST CASE</text>
    <text x="14" y="60" style="font-size:16px;font-weight:700">Input + actual output</text>
    <text x="14" y="77" class="dg-note">and the expected output</text>
    <g class="dg-ghost"><rect x="0" y="108" width="270" height="116" rx="3"/></g>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:11px">
      <text x="10" y="128">test_case = LLMTestCase(</text>
      <text x="26" y="146">input="Do they fit?",</text>
      <text x="26" y="164">actual_output="...",</text>
      <text x="26" y="182">expected_output="...",</text>
      <text x="10" y="200">)</text>
    </g>
    <text x="0" y="244" class="dg-note">simplified from the README</text>
  </g>
  <g v-click>
    <path d="M270 48 H291" class="dg-line" marker-end="url(#arr-n5d)"/>
    <g class="dg-node"><rect x="295" y="10" width="270" height="76" rx="3"/></g>
    <text x="309" y="34" class="dg-cap">METRIC</text>
    <text x="309" y="60" style="font-size:16px;font-weight:700">A judge with a pass mark</text>
    <text x="309" y="77" class="dg-note">score 0 to 1, passes at the threshold</text>
    <g class="dg-ghost"><rect x="295" y="108" width="270" height="116" rx="3"/></g>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:11px">
      <text x="305" y="128">metric = GEval(</text>
      <text x="321" y="146">name="Correctness",</text>
      <text x="321" y="164">criteria="Is it correct?",</text>
      <text x="321" y="182">threshold=0.5,</text>
      <text x="305" y="200">)</text>
    </g>
  </g>
  <g v-click>
    <path d="M565 48 H586" class="dg-line" marker-end="url(#arr-n5d)"/>
    <g class="dg-node"><rect x="590" y="10" width="270" height="76" rx="3"/></g>
    <text x="604" y="34" class="dg-cap">ASSERT</text>
    <text x="604" y="60" style="font-size:16px;font-weight:700">Red or green, like pytest</text>
    <text x="604" y="77" class="dg-note">runs in CI on every change</text>
    <g class="dg-ghost"><rect x="590" y="108" width="270" height="116" rx="3"/></g>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:11px">
      <text x="600" y="128">assert_test(test_case, [metric])</text>
    </g>
    <text x="600" y="156" class="dg-note">score under 0.5: the test fails</text>
  </g>
</svg>

<div v-click class="mt-3 text-center text-xl font-bold" style="color: var(--dm-purple)">Use it to: gate changes in CI</div>
