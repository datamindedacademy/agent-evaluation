---
layout: default
outline: 19
tag: 'Does it work? · the test set'
clicks: 4
---

# A test set is a poll

<!--
A test set is a poll of your users' questions, and polls can go badly wrong. First, what are we polling? Let's draw every question employees could ask the knowledge agent on one map. Left to right: how much the answer needs, one lookup or many sources combined. Top to bottom: what it's about, papers, slide decks or people. For your own agent, pick the two things that best tell its questions apart.

[click] Each dot is one question. They aren't spread evenly: there are crowded places, questions people ask all day, like "find a paper", and empty stretches in between. Remember from the first part that the questions move too: nobody hands you this map, you draw it from what users actually ask.

[click] You can't test every dot. A test set is a handful of dots you pick, and each dot is a task: a question plus what counts as right.

[click] Your score only tells you about the patches your dots cover. It's an election poll: a thousand people tell you about a whole country, if you asked the right thousand. Ask only your colleagues and you learn about your colleagues. The famous failure: in 1936 a magazine poll mailed ten million ballots and still predicted the wrong winner; its lists came largely from telephone and car owners. Size didn't save it: who was asked, and who answered, decided it.

[click] So the question for this part is: which dots?
-->

<DmTaskMap :step="$clicks" class="mt-2" style="max-height: 26rem" />
