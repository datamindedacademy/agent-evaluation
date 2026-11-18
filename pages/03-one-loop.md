---
layout: default
tag: 'Intro'
outline: 3
clicks: 5
---

# Every change goes round one loop

<!--
Here is your agent, in production, with people relying on it.

[click] Changes come in through one door: an unhappy answer, or a new feature. A new model version comes in the same way, as a new feature.

[click] First question: does it work, as it is today? Does that answer really fail? For a new feature: what would doing the job look like?

[click] If it doesn't: why? Which step went wrong?

[click] Then you fix it, or build it. That's grey here: other modules.

[click] And then better or worse: the two questions from the start. Did it get better where I aimed, and does everything that worked still work? Both yes, you ship. That's the green CI from the start, for agents. This loop is the map for the morning: first we go round it station by station, for any agent; then one real team goes round it once. Every station needs a measurement, so first: what does it take to measure an agent at all?
-->

<EvalLoop uid="03" :step="$clicks" ramp-first style="width: 66%; margin: 2.6rem 2rem 0 auto">
  <template #ramp>
    <div class="evl3-pair">
      <div class="evl3-chip"><span class="i-ph-bug-bold" />Something is broken</div>
      <div class="evl3-chip"><span class="i-ph-plus-circle-bold" />We want more</div>
    </div>
  </template>
</EvalLoop>

<style>
.evl3-pair { display: flex; flex-direction: column; gap: 0.35rem; padding: 0.5rem 0.7rem; border: 1.5px solid var(--dm-lilac); border-radius: 8px; background: var(--dm-surface); }
.evl3-chip { display: flex; align-items: center; gap: 0.4rem; color: var(--dm-muted); font-size: 1.05rem; white-space: nowrap; }
</style>
