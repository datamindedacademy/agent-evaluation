---
layout: default
outline: 19
tag: Designing the test set
atlas: true
---

# Real users write <span class="dm-accent">better tests than you do</span>

<!--
Where do the tasks come from? Four places, and each is a way to find where your users are on the map.

[click] First, user sessions. When Atlas went to researchers, each session gave us two things: the tasks they actually wanted, and their verdict on every answer. That verdict is the right answer, from someone who knows it, and we could never write it ourselves. That's the third slice of the cheese, real use, feeding the first.

[click] Second, production transcripts: everything real users already asked, whether or not they complained.

[click] Third, what you already check by hand before a release, plus bug reports and support failures. Someone was annoyed enough to write those down, so they're tasks waiting to happen.

[click] Fourth, when real questions come without answers, we generate them. Three slides from now.
-->

<div class="mt-6 flex flex-col gap-8">
  <div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''" class="flex items-center gap-5" style="transition: opacity 0.3s">
    <div class="i-ph-user-bold text-6xl" style="color: var(--dm-purple)" />
    <div class="w-96"><div class="text-3xl font-bold">User sessions</div><div class="text-lg" style="color: var(--dm-muted)">comes with a verdict</div></div>
    <div class="px-5 py-3 rounded-lg text-lg" style="background: var(--dm-surface)"><span class="font-bold" style="color: var(--dm-coral)">✗ Not happy</span> “Misses the 2023 paper.”</div>
  </div></div>
  <div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''" class="flex items-center gap-5" style="transition: opacity 0.3s">
    <div class="i-ph-file-text-bold text-6xl" style="color: var(--dm-purple)" />
    <div class="text-3xl font-bold">Production transcripts</div>
  </div></div>
  <div v-click><div :class="$clicks > 3 ? 'dg-dim' : ''" class="flex items-center gap-5" style="transition: opacity 0.3s">
    <div class="i-ph-bug-bold text-6xl" style="color: var(--dm-purple)" />
    <div class="text-3xl font-bold">What you check by hand, bug reports, support failures</div>
  </div></div>
  <div v-click><div class="flex items-center gap-5">
    <div class="i-ph-sparkle-bold text-6xl" style="color: var(--dm-purple)" />
    <div class="text-3xl font-bold">Synthetic generation</div>
  </div></div>
</div>
