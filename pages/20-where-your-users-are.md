---
layout: default
outline: 20
tag: 'Does it work? · the test set'
clicks: 4
practice: true
---

# You are not your users

<!--
Here's the uncomfortable part: you pick the dots, but you don't know where your users are.

[click] The tests you write yourself land on the left: one lookup, a question you can imagine and an answer you already know. That's the poll that only asked your colleagues.

[click] Users ask what they need, and for the knowledge agent a lot of what matters sits on the right: compare across papers. Our employee's question, the 2023 paper, lives right here, far from any test we'd have written. What users want isn't written in any spec. You have to go and find it.

[click] The best place we found: the beta tester sessions, every two weeks and every time we connect a new source. Each session gave us two things: the tasks they actually wanted, and their verdict on every answer, from someone who knows what right is. We could never write that ourselves. Remember the cheese: these are beta tester sessions, the second slice, feeding the first.

[click] Three more places to look. Production transcripts: everything users already asked, whether or not they complained. Bug reports and the checks you already do by hand before a release: someone was annoyed enough to write those down. And when real questions come without answers, you generate them; more on that in a moment.
-->

<DmTaskMap :users="$clicks" class="mt-2" style="max-height: 26rem" />

