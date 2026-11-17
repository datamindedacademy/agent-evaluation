---
layout: default
outline: 13
tag: 'The test set'
clicks: 3
---

# Your users know tasks you don't

<!--
That's the sample you want. Here's the uncomfortable part: left to yourself, you don't draw it, because you don't know where your users are.

[click] The tests you write yourself land on the left: one lookup, a question you can imagine and an answer you already know. That's the poll that only asked your colleagues.

[click] Users ask what they need, and a lot of it sits where the answer is hard: questions that combine many sources, where you couldn't write the answer yourself, and kinds of question you never thought of. What users want isn't written in any spec. You have to go and find it.

[click] Three places to look. The richest: beta tester sessions, the second slice of the cheese. They bring the questions you'd never write. Then production transcripts: everything users already asked, whether or not they complained. And bug reports: someone was annoyed enough to write it down. Together they give you real failures to read.
-->

<DmTaskMap :users="$clicks" class="mt-2" style="max-height: 24rem" />
