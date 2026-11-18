---
layout: default
outline: 10
tag: 'The test set'
clicks: 5
---

# A test set is a sample

<!--
A test set is a sample of the inputs your users really send, and samples can go badly wrong. Picture every input users could send your agent as a dot. Similar inputs sit close together; the position means nothing else.

[click] They aren't spread evenly: they crowd into clusters, kinds of task people do all day. Look one thing up, summarise, compare several things, change something. Where the dots sit is made up, to show the shape.

[click] And some clusters you can't see: the inputs nobody has written down yet. That's the second reason, you don't know the tasks.

[click] You can't test every dot. The sample you want is a few dots from each cluster, not fifty of the same kind. Each dot becomes a task: an input plus its reference.

[click] Your score only tells you about the patches your dots cover, and nothing about the cluster you can't see.

[click] It's an election poll: a thousand people tell you about a whole country, if you asked the right thousand. Ask only your colleagues and you learn about your colleagues. The famous failure: in 1936 a magazine poll mailed ten million ballots and still predicted the wrong winner; its lists came largely from telephone and car owners. Size didn't save it: who was asked, and who answered, decided it. So which dots do you pick?
-->

<DmTaskMap :step="$clicks" class="mt-2" style="max-height: 24rem" />
