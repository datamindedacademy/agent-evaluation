---
layout: default
outline: 71
tag: 'Backup'
clicks: 4
---

# DeepEval: a red build, ready-made

<!--
The gate is a test suite, and you already know how to run those: pytest, in CI, and the build goes red when a test fails. DeepEval brings that to agents. It's an open-source Python library from Confident AI, under the Apache 2.0 licence, built to feel like pytest.

[click] First, the test case: the question the user sent, the answer your agent actually gave, and, if you have one, the answer you expected. One row of your gate.

[click] Then the metric: the grader. DeepEval has many ready-made ones, and you can write your own with plain-language criteria, here "is the answer correct?". Most are model judges, so they need the same test as any judge: against answers people already graded. Each metric gives a score from 0 to 1, and the threshold, the pass mark, turns it into pass or fail.

[click] Last, assert_test: if the score is under the pass mark, the test fails, exactly like a failing unit test. So it runs in CI on every change, and the build goes red when quality drops. For pass-hat-k, each question runs several times and every run must pass: [speaker: how the team repeats a case in CI]. The team already runs its retrieval benchmark on every change with DeepEval.

[click] So use DeepEval to gate changes: a new prompt, skill or model ships only if the gate stays green. It doesn't tell you why a test failed; that's the trace. As colleagues put it after building their own benchmark: if you can't run a benchmark unattended, you won't run it repeatedly.
-->

<div class="flex items-center gap-4 mt-2">
  <img src="/tools/deepeval.svg" alt="DeepEval" style="height: 2.4rem" />
  <div>
    <div class="text-lg">Unit tests for LLM apps: a test case, a metric, a pass mark.</div>
    <div class="text-sm" style="color: var(--dm-muted)">Confident AI · Apache 2.0 · open source, runs with pytest</div>
  </div>
</div>

<div class="mt-4 mb-1 font-bold text-sm" style="color: var(--dm-muted); letter-spacing: 0.08em">HOW IT WORKS</div>

<div :class="{ 'dg-dim': $clicks >= 4 }">
<svg class="dg" viewBox="0 0 870 232">
  <defs>
    <marker id="arr-53" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click="1">
    <g class="dg-node"><rect x="0" y="6" width="318" height="80" rx="3"/></g>
    <text x="14" y="28" class="dg-cap" style="font-size:12px">TEST CASE</text>
    <text x="14" y="54" style="font-size:16px;font-weight:700">Question + actual answer</text>
    <text x="14" y="74" style="font-size:13px;fill:var(--dm-muted)">and the expected answer</text>
    <g class="dg-ghost"><rect x="0" y="100" width="318" height="124" rx="3"/></g>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:12px">
      <text x="10" y="122" xml:space="preserve">test_case = LLMTestCase(</text>
      <text x="10" y="140" xml:space="preserve">&#160;&#160;&#160;&#160;input="Compare the methods in "</text>
      <text x="10" y="158" xml:space="preserve">&#160;&#160;&#160;&#160;&#160;&#160;"our papers from 2023 to 2025",</text>
      <text x="10" y="176" xml:space="preserve">&#160;&#160;&#160;&#160;actual_output="...",</text>
      <text x="10" y="194" xml:space="preserve">&#160;&#160;&#160;&#160;expected_output="...",</text>
      <text x="10" y="212" xml:space="preserve">)</text>
    </g>
    <text x="308" y="212" text-anchor="end" style="font-size:12px;fill:var(--dm-muted)">simplified from the README</text>
  </g>
  <g v-click="2">
    <path d="M318 46 H339" class="dg-line" marker-end="url(#arr-53)"/>
    <g class="dg-node"><rect x="343" y="6" width="262" height="80" rx="3"/></g>
    <text x="357" y="28" class="dg-cap" style="font-size:12px">METRIC</text>
    <text x="357" y="54" style="font-size:16px;font-weight:700">A grader with a pass mark</text>
    <text x="357" y="74" style="font-size:13px;fill:var(--dm-muted)">score 0 to 1, passes at the threshold</text>
    <g class="dg-ghost"><rect x="343" y="100" width="262" height="106" rx="3"/></g>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:12px">
      <text x="353" y="122" xml:space="preserve">metric = GEval(</text>
      <text x="353" y="140" xml:space="preserve">&#160;&#160;&#160;&#160;name="Correctness",</text>
      <text x="353" y="158" xml:space="preserve">&#160;&#160;&#160;&#160;criteria="Is it correct?",</text>
      <text x="353" y="176" xml:space="preserve">&#160;&#160;&#160;&#160;threshold=0.5,</text>
      <text x="353" y="194" xml:space="preserve">)</text>
    </g>
  </g>
  <g v-click="3">
    <path d="M605 46 H626" class="dg-line" marker-end="url(#arr-53)"/>
    <g class="dg-node"><rect x="630" y="6" width="240" height="80" rx="3"/></g>
    <text x="644" y="28" class="dg-cap" style="font-size:12px">ASSERT</text>
    <text x="644" y="54" style="font-size:16px;font-weight:700">Red or green, like pytest</text>
    <text x="644" y="74" style="font-size:13px;fill:var(--dm-muted)">runs in CI on every change</text>
    <g class="dg-ghost"><rect x="630" y="100" width="240" height="86" rx="3"/></g>
    <text x="640" y="122" style="font-family:ui-monospace,Menlo,monospace;font-size:12px">assert_test(</text>
    <text x="640" y="140" style="font-family:ui-monospace,Menlo,monospace;font-size:12px" xml:space="preserve">&#160;&#160;&#160;&#160;test_case, [metric])</text>
    <text x="640" y="172" style="font-size:13px;fill:var(--dm-muted)">score under 0.5: the test fails</text>
  </g>
</svg>
</div>

<div v-click="4" class="mt-1 text-center text-xl font-bold" style="color: var(--dm-purple)">Use it to: gate every change in CI</div>
