---
layout: default
tag: 'Does it work? · the grader'
outline: 35
clicks: 5
---

# Remember: the grader

<!--
Remember the grader: grade what it left behind, with the cheapest grader that works, and test the judge too.

[click] The three stages are back, with where to look at the end of each. Now, who grades it.

[click] When it reads: code checks that the answer cites every paper in the answer key, and a model judge checks that it is grounded in them.

[click] When it acts: code reads the sharing list.

[click] When it runs code: run it, and compare its figures with a reference query.

[click] That closes the first question: it's broken, and not by bad luck. Next: why?
-->

<div v-if="$clicks < 5">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Grade what it left behind, cheapest grader first; test the judge.</p>
  <DmAgents :rows="3" class="mt-4" />
</div>
<EvalLoop v-else uid="32" compact next="why" style="width: 78%; margin: 1.5rem auto 0" />
