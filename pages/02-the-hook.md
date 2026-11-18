---
layout: default
outline: 2
tag: 'Intro'
clicks: 4
---

# Fix it, or add a feature, with confidence

<!--
Two situations you all know.

[click] Something is broken: a user tells you an answer is wrong, and you need to fix it.

[click] Or you want more: a new feature, a new tool, a newer model. Either way you change a system people rely on.

[click] So the question for this morning: how do you make that change with confidence? Three things you want to know. Did the fix work, or the feature? Did anything else break? And will you find out before your users do?

[click] For a data pipeline you already have an answer: you don't merge a change until the tests in CI are green. For an agent, that turns out to be much harder, and this module is about why, and what to do instead. First, the shape every one of those changes goes through.
-->

<div class="hk-row">
  <div v-click="1" class="hk-card hk-bug">
    <div class="i-ph-bug-bold hk-icon" />
    <div class="hk-name">Something is broken</div>
  </div>
  <div v-click="3" class="hk-mid">
    <div class="hk-flow">
      <div class="hk-arrow" />
      <div class="hk-change">A change</div>
      <div class="hk-arrow hk-arrow-in" />
    </div>
    <div class="hk-checks">
      <div><span class="i-ph-square-bold" />Did it work?</div>
      <div><span class="i-ph-square-bold" />Did anything break?</div>
      <div><span class="i-ph-square-bold" />Before users notice?</div>
    </div>
  </div>
  <div v-click="2" class="hk-card hk-feat">
    <div class="i-ph-plus-circle-bold hk-icon" />
    <div class="hk-name">We want more</div>
  </div>
</div>

<div v-click="4" class="hk-strip">
  <span class="i-ph-flow-arrow-bold hk-pipe" />
  <span>Pipelines: green CI, then merge</span>
  <span class="hk-agents">Agents: ?</span>
</div>

<style>
.hk-row { display: grid; grid-template-columns: 1fr 1.25fr 1fr; align-items: start; gap: 0; margin-top: 2.6rem; }
.hk-card { border-radius: 10px; padding: 1.1rem 1.2rem; background: #fff; text-align: center; margin-top: 0.4rem; min-height: 9.2rem; display: flex; flex-direction: column; justify-content: center; }
.hk-bug { border: 2.5px solid var(--dm-coral); }
.hk-feat { border: 2.5px solid var(--dm-purple); }
.hk-icon { font-size: 2.6rem; margin: 0 auto; }
.hk-bug .hk-icon { color: var(--dm-coral); }
.hk-feat .hk-icon { color: var(--dm-purple); }
.hk-name { font-size: 1.35rem; font-weight: 700; color: var(--dm-navy); margin-top: 0.4rem; line-height: 1.2; }
.hk-flow { display: flex; align-items: center; margin-top: 2.2rem; }
.hk-change { flex: none; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 1.4rem; border-radius: 8px; padding: 0.7rem 1.4rem; }
.hk-arrow { flex: 1; height: 3px; background: var(--dm-navy); position: relative; margin: 0 0.5rem; }
.hk-arrow::after { content: ''; position: absolute; right: -2px; top: -6px; border-left: 12px solid var(--dm-navy); border-top: 7.5px solid transparent; border-bottom: 7.5px solid transparent; }
.hk-arrow-in::after { right: auto; left: -2px; border-left: none; border-right: 12px solid var(--dm-navy); }
.hk-checks { display: flex; flex-direction: column; align-items: flex-start; width: fit-content; gap: 0.35rem; margin: 1.2rem auto 0; font-size: 1.1rem; color: var(--dm-navy); }
.hk-checks div { display: flex; align-items: center; gap: 0.45rem; }
.hk-checks span { color: var(--dm-purple); font-size: 1.25rem; }
.hk-strip { display: flex; align-items: center; justify-content: center; gap: 0.8rem; margin-top: 2.2rem; padding: 0.7rem 1rem; border-radius: 8px; background: var(--dm-surface); color: var(--dm-muted); font-size: 1.15rem; }
.hk-pipe { font-size: 1.5rem; }
.hk-agents { margin-left: 1.6rem; color: var(--dm-purple); font-weight: 700; font-size: 1.3rem; }
</style>
