---
layout: default
outline: 11
tag: 'The test set'
clicks: 6
---

# Your users know tasks you don't

<!--
That's the sample you want. Here's the uncomfortable part: left to yourself, you don't draw it, because you don't know where your users are.

[click] The tests you write yourself land where it's easy: inputs you can imagine and references you already know. That's the poll that only asked your colleagues.

[click] Users ask what they need, and a lot of it sits where the reference is hard to write: tasks that combine many sources, and kinds of task you never thought of. What users want isn't written in any spec. You have to go and find it.

[click] Three places to look. The richest: beta tester sessions, the second slice of the cheese. They bring the inputs you'd never write.

[click] Then production transcripts: everything users already asked, whether or not they complained.

[click] And bug reports: someone was annoyed enough to write it down.

[click] And don't wait until you have two hundred. Start this week with twenty tasks from real failures, each with its reference; Anthropic calls 20 to 50 a great start. From then on, every change gets checked. You don't wait for a complete set of quality rules before the first not-null check goes in.
-->

<DmTaskMap :users="$clicks" class="mt-2" style="max-height: 24rem" />
