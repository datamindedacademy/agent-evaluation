---
layout: default
outline: 41
tag: 'Zoom-out'
clicks: 3
---

# The test set grows with your users

<!--
And it's never finished.

[click] You start with ten past incidents.

[click] Beta testers show you a cluster of tasks you never thought of.

[click] Production fills in the rest, and keeps moving. Each failure becomes a task. Anthropic calls 20 to 50 tasks from real failures a great start; others start with five. Ten tests today beat a perfect benchmark that never ships: evals get harder to build the longer you wait.
-->

<DmTaskMap :grow="$clicks" class="mt-4" style="max-height: 24rem" />
