---
layout: default
outline: 11
tag: 'One run'
loop: broken
clicks: 1
---

# Is this answer right?

<!--
Now a run that looks good. The agent answers: "The load failed at 02:10, I reran it, data is back." Is that right? Honestly, you can't tell. Was it the load, or did the upstream source send nothing? Should it rerun, or wait for the source?

[click] The data owner of the sales mart can tell you in a second. Only an expert can tell. And you can't put the data owner next to every run.
-->

<div class="flex items-center gap-10 mt-14 ml-4">
  <div class="px-7 py-5 rounded-2xl" style="width: 30rem; flex: none; background: var(--dm-surface)">
    <div class="cap11">ANSWER</div>
    <div class="font-bold mt-2" style="font-size: 1.7rem; line-height: 1.3; color: var(--dm-navy)">The load failed at 02:10, I reran it, data is back.</div>
  </div>
  <div class="font-bold" :class="{ 'dg-dim': $clicks >= 1 }" style="font-size: 7rem; line-height: 1; color: #9b9ab0; transition: opacity 0.3s">?</div>
  <div v-click="1" class="flex flex-col items-center">
    <div class="relative">
      <svg viewBox="-14 -18 28 34" style="width: 4.6rem"><g fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
      <div class="absolute flex items-center justify-center rounded-full text-white font-bold" style="right: -0.9rem; top: -0.4rem; width: 2.2rem; height: 2.2rem; background: var(--dm-purple); font-size: 1.3rem"><div class="i-ph-check-bold" /></div>
    </div>
    <div class="mt-2" style="color: var(--dm-muted)">data owner</div>
  </div>
</div>

<div v-click="1" class="mt-12 ml-4 font-bold" style="font-size: 2rem; color: var(--dm-purple)">Only an expert can tell</div>

<style>
.cap11 { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 0.75rem; letter-spacing: 0.08em; color: var(--dm-muted); }
</style>
