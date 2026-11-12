---
layout: default
outline: 55
tag: 'Wrap-up'
practice: true
clicks: 5
---

# Back to the 2023 paper

<!--
We started with one missing paper and a next stage on the way, and one loop for both. Here is the loop again, with what the team actually did at each station.

[click] Does it work? We turned her complaint into a task: compare the methods in our papers from 2023 to 2025, with an answer key that lists the papers a right answer must cite. A code check grades it, and over several runs the old version missed the 2023 paper [speaker: how many runs, how many missed]. Broken, not unlucky: a task with an answer key turned a complaint into a count.

[click] Why? We opened the trace in Phoenix: five chunks, all from one 2024 paper, and the tool that fetches a whole document never called. Poor context, and a step the task needed was skipped. Read the trace, name the mistake.

[click] Fix it, which is another module's job: a "compare papers" skill that lists every matching paper first, then fetches each one [speaker: confirm the "compare papers" skill is what shipped as the fix].

[click] Better or worse? Same snapshot of the sources, so only the agent changed: the old version misses the 2023 paper, the new one cites the 2023 paper too. Then every question users were happy with, run a few times each: 41 out of 41 still pass. Same snapshot, several runs, a label on each. Better, and nothing broke. That's the Swiss cheese at work: the hole a beta tester found in the second slice is now a test in the first.

[click] And it doesn't stop there. The day the knowledge agent learns to share documents or run code, that's a new feature, and you go round again. New tasks go on the hill, because the old ones only ever asked it to read. The 41 stay as the gate. So you ship the new feature knowing it's better where you aimed, and that reading still works. Now it's your turn to go round it.
-->

<EvalLoop uid="55" grey :filled="Math.min($clicks, 4)" :again="$clicks >= 5" style="width: 100%; margin: 0.5rem auto 0" />
