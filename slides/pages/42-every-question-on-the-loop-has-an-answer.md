---
layout: default
outline: 42
tag: 'Zoom-out'
clicks: 5
---

# Every question on the loop has an answer

<!--
Put together, that's the loop from the start, and now every question has a measurement behind it.

[click] Does it work? Trials, references, graders, a benchmark.

[click] Why? Traces, and error analysis.

[click] Fix it: the trace points to the kind of fix.

[click] Better or worse? Freeze what moves, then the hill and the gate.

[click] And when the next bug report or the next feature request comes in, you go round again.
-->

<EvalLoop uid="42" grey :filled="Math.min($clicks, 4)" :again="$clicks >= 5" style="width: 100%; margin: 0.4rem auto 0" />
