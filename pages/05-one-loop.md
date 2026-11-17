---
layout: default
tag: 'Intro'
outline: 5
clicks: 5
---

# Every change goes round one loop

<!--
Here is the knowledge agent again, in production, with about 6,000 users.

[click] They come in through the same door: an unhappy answer, or a new feature. A new model version comes in the same way, as a new feature.

[click] First question: does it work, as it is today? Does that answer really fail? For a new feature: what would doing the job look like?

[click] If it doesn't: why? Which step went wrong?

[click] Then you fix it, or build it: better context, better tools, a new skill, the new stage itself. That's grey here: those are other modules.

[click] And then better or worse: the two questions from the start. Did it get better where I aimed, and does everything that worked still work? Both yes, you ship. That's the green CI from the start, for agents. Every station needs a measurement. So first: what does it take to measure an agent at all? That's the first part, and it holds for any agent. After that, one real team goes once round this loop.
-->

<EvalLoop uid="05" :step="$clicks" ramp-first style="width: 66%; margin: 2.6rem 2rem 0 auto">
  <template #ramp>
    <div class="evl5-pair">
      <div class="evl5-chip"><span class="i-ph-bug-bold" />Something is broken</div>
      <div class="evl5-chip"><span class="i-ph-plus-circle-bold" />We want more</div>
    </div>
  </template>
</EvalLoop>

<style>
.evl5-pair { display: flex; flex-direction: column; gap: 0.35rem; padding: 0.5rem 0.7rem; border: 1.5px solid var(--dm-lilac); border-radius: 8px; background: var(--dm-surface); }
.evl5-chip { display: flex; align-items: center; gap: 0.4rem; color: var(--dm-muted); font-size: 1.05rem; white-space: nowrap; }
</style>
