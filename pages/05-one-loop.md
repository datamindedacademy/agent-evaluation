---
layout: default
tag: 'Intro'
outline: 5
clicks: 5
---

# A complaint or a feature: one loop

<!--
Both reasons lead to the same place: a change to an agent in production, with about 6,000 users.

[click] They come in through the same door: an unhappy answer, or a new feature.

[click] First question: does it work? For her complaint: does it really fail, or was she unlucky? One bad answer could be a fluke. For sharing: does it work, or did it work once?

[click] If it doesn't: why? Which step went wrong?

[click] Then you fix it, or build it: better context, better tools, a new skill, the new stage itself. That's grey here: those are other modules.

[click] And then better or worse, two questions every time. Better where I aimed? And does everything that worked still work? Both yes, you ship. Either no, you find out before the users do. Skip it, and a fix quietly breaks something else, and one day users say "it got worse" and nobody can check, because nobody measured what better was. You already work this way: nobody merges a pipeline change without the tests running. This module is one trip round this loop. But every station asks for a measurement. So before we go round, one uncomfortable question: can we even measure an agent?
-->

<EvalLoop uid="05" :step="$clicks" ramp-first style="width: 62%; margin: 2rem 3rem 0 auto">
  <template #ramp>
    <div class="evl5-chip">Misses the 2023 paper</div>
    <div class="evl5-chip"><span class="i-ph-share-network-bold" />Acts · what if</div>
  </template>
</EvalLoop>

<style>
.evl5-chip { display: flex; align-items: center; gap: 0.4rem; padding: 0.35rem 0.8rem; border-radius: 8px; background: var(--dm-surface); border: 1.5px solid var(--dm-lilac); color: var(--dm-muted); font-size: 0.95rem; white-space: nowrap; }
</style>
