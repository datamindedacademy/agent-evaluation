---
layout: default
outline: 12
tag: 'The test set'
clicks: 5
---

# A test set is a sample

<!--
A test set is a sample of your users' questions, and samples can go badly wrong. First, what are we sampling? Picture every question users could ask your agent as a dot on one map. Left to right is how much the answer needs: one lookup, or many sources combined. Up and down means nothing: similar questions just sit close together.

[click] Each dot is one question. They aren't spread evenly: they crowd into clusters, kinds of question people ask all day. For the knowledge agent: find a paper, who works on a topic, summarise a project, compare across papers. Where the dots sit is made up, to show the shape.

[click] And some clusters you can't see: the questions nobody has written down yet. That's the second reason, you don't know the tasks.

[click] You can't test every dot. The sample you want is a few dots from each cluster, not fifty of the same kind. Each dot becomes a task: a question plus what counts as right.

[click] Your score only tells you about the patches your dots cover, and nothing about the cluster you can't see.

[click] It's an election poll: a thousand people tell you about a whole country, if you asked the right thousand. Ask only your colleagues and you learn about your colleagues. The famous failure: in 1936 a magazine poll mailed ten million ballots and still predicted the wrong winner; its lists came largely from telephone and car owners. Size didn't save it: who was asked, and who answered, decided it. So which dots do you pick?
-->

<DmTaskMap :step="$clicks" class="mt-2" style="max-height: 24rem" />
