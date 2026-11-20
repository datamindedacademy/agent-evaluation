---
layout: default
outline: 27b
tag: 'Many tasks'
loop: broken
clicks: 3
---

# Decide what you vary and what you hold still

<!--
So decide what you vary and what you hold still.

[click] You vary what you're testing: the instructions, the tools, the model.

[click] You hold everything else still: **pin** the model version and the API version, **snapshot** the data, keep the test set fixed.

[click] What you can't freeze, you repeat; and you record everything, so later you can tell which was which.
-->

<div class="grid gap-10 mt-6" style="grid-template-columns: 1fr 1.4fr">
  <div v-click="1">
    <div class="cap27b" style="color: var(--dm-purple)">VARY</div>
    <div v-for="v in ['Instructions', 'Tools', 'Model']" :key="v" class="row27b">{{ v }}</div>
  </div>
  <div v-click="2">
    <div class="cap27b" style="color: var(--dm-navy)">HOLD STILL</div>
    <div class="grid grid-cols-2 gap-x-4">
      <div v-for="h in [['Model version', 'pin'], ['API version', 'pin'], ['Data', 'snapshot'], ['Test set', '']]" :key="h[0]" class="row27b">{{ h[0] }}<span v-if="h[1]" class="tag27b">{{ h[1] }}</span></div>
    </div>
  </div>
</div>

<div v-click="3" class="mt-8 px-6 py-4 rounded-xl text-white font-bold text-2xl text-center" style="background: var(--dm-navy)">Can't freeze it? Repeat it. Record everything.</div>

<style>
.cap27b { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 1.4rem; letter-spacing: 0.08em; margin-bottom: 0.6rem; }
.row27b { display: flex; align-items: center; justify-content: space-between; margin-top: 0.6rem; padding: 0.9rem 1rem; gap: 0.6rem; border-radius: 8px; background: var(--dm-surface); font-size: 1.3rem; white-space: nowrap; font-weight: 700; color: var(--dm-navy); }
.tag27b { font-family: 'DM Sans', Arial, sans-serif; font-size: 1rem; letter-spacing: 0.08em; font-weight: 700; color: var(--dm-navy); border: 1px solid var(--dm-navy); border-radius: 999px; padding: 0.1rem 0.7rem; }
</style>
