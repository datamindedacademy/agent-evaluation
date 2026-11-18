---
layout: default
outline: 36
tag: 'Wrap-up'
clicks: 5
---

# Fix it, or add a feature, with confidence

<!--
Back to the question we started with: how do you change an agent with confidence? Here is the loop again, with what the team did at each station.

[click] Does it work? Her complaint became a task with a reference, and a code check counted it over several runs: broken, not unlucky. [speaker: how many runs, how many missed]

[click] Why? The trace in Phoenix: five chunks from one 2024 paper, and the tool that fetches a whole document never called. Read the trace, name the mistake.

[click] Fix it, another module's job: a "compare papers" skill that lists every matching paper first, then fetches each one. [speaker: confirm the "compare papers" skill is what shipped as the fix]

[click] Better or worse? Old and new on the same snapshot, several runs each: the old misses the 2023 paper, the new one finds it. And the 41 questions users were happy with still pass, 41 out of 41, and her question joins them in the gate. The hole a user found in the second slice is now a test in the first.

[click] And when we want more, a new feature, it's the same loop. The day the agent learns to share documents or run code, its tasks go on the hill first, starting at zero, with references and graders like the acting and code slides, and the 41 stay as the gate. That's how you add a feature with confidence, not just a demo that worked once. So that's the answer: measure first, find the step, fix it, then check better where you aimed and nothing else broke. Now it's your turn to go round it.
-->

<EvalLoop uid="35" team grey :filled="Math.min($clicks, 4)" :again="$clicks >= 5" style="width: 100%; margin: 0.5rem auto 0" />
