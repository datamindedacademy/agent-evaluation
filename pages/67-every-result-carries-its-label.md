---
layout: default
outline: 67
tag: 'Backup'
practice: true
clicks: 5
---

# No label, no result

<!--
Holding still only helps if you write down what you held still. So every result carries a label.

[click] The team records five things with every answer: the question, the agent commit, the sources snapshot, the trace, and the user's verdict. The first three let you reproduce it, the trace explains it, the user judges it. This one is the complaint's run, on the August snapshot. You keep the same for every pipeline run: the code version, the input partition, the config.

[click] But "agent" hides a lot. A full label also records the full model id, the parameters, and the versions of the prompt, the tools and the skills. Pin the full model id, not an alias: the same name can mean a different model a few months later.

[click] It also records the harness, the code around the model from Foundations, and the limits of the room it ran in, its CPU and memory. Colleagues who benchmarked coding models, the kind that would write those report scripts, saw the same model score about 9% higher once a broken tool-call parser on their server was fixed. The model never changed.

[click] And what the run cost: turns, tokens, money and time. Two versions with the same score can have very different bills, and you only see it if you wrote it down. Our trace viewer already shows it for every run: [speaker: one run, nine cents and one minute ten].

[click] Now put two labels side by side. The fixed-or-not story had two suspects, the agent and the sources. With full labels, a diff of the two points at what changed. A label tells you what changed. It doesn't tell you yet whether the difference is real.
-->

<div v-if="$clicks < 5">
<div v-click="1" class="grid grid-cols-5 gap-3 mt-2 items-stretch">
  <div class="p-3 rounded-lg" :class="{ 'dg-dim': $clicks >= 2 }" style="border: 1.2px solid var(--dm-purple)">
    <div class="lbl-cap">QUESTION</div>
    <div class="mt-2">“Compare the methods…”</div>
  </div>
  <div class="p-3 rounded-lg" style="border: 1.2px solid var(--dm-purple)">
    <div class="lbl-cap">AGENT</div>
    <div class="mt-2 font-mono">a3f9c21</div>
  </div>
  <div class="p-3 rounded-lg" :class="{ 'dg-dim': $clicks >= 2 }" style="border: 1.2px solid var(--dm-purple)">
    <div class="lbl-cap">SOURCES</div>
    <div class="mt-2 font-mono text-sm">snapshot-20260810</div>
  </div>
  <div class="p-3 rounded-lg" :class="{ 'dg-dim': $clicks >= 2 }" style="border: 1.2px solid var(--dm-purple)">
    <div class="lbl-cap">TRACE</div>
    <div class="mt-2 font-mono">7f3a…c2</div>
  </div>
  <div class="p-3 rounded-lg" :class="{ 'dg-dim': $clicks >= 2 }" style="border: 1.2px solid var(--dm-purple)">
    <div class="lbl-cap">USER VERDICT</div>
    <div class="mt-2"><span style="color: var(--dm-coral)">✗</span> Misses the 2023 paper</div>
  </div>
</div>

<div class="grid grid-cols-5 gap-3 mt-3 items-start">
  <div />
  <div v-click="2" class="flex flex-col gap-1 text-sm">
    <div class="lbl-field">Full model id</div>
    <div class="lbl-field">Parameters</div>
    <div class="lbl-field">Prompt version</div>
    <div class="lbl-field">Tool version</div>
    <div class="lbl-field">Skill version</div>
    <div v-click="3" class="flex flex-col gap-1">
      <div class="relative">
        <div class="lbl-field" style="background: var(--dm-purple); color: #fff">Harness</div>
        <div class="absolute whitespace-nowrap text-base" style="left: calc(100% + 0.8rem); top: 0.1rem; color: var(--dm-purple)"><span class="text-lg">←</span> same model, parser fixed: about 9% higher</div>
      </div>
      <div class="lbl-field" style="background: var(--dm-surface); color: var(--dm-muted)">Room limits</div>
    </div>
  </div>
  <div class="col-span-3 relative" style="min-height: 15rem">
    <div v-click="4" class="absolute p-2 rounded-lg text-center text-lg font-bold" style="left: 0; right: 0; top: 1rem; border: 1.2px solid var(--dm-purple); color: var(--dm-navy)">Turns · Tokens · Cost · Time</div>
  </div>
</div>

</div>

<div v-else class="mt-4">
  <div class="grid items-start px-24" style="grid-template-columns: 1fr 3rem 1fr; row-gap: 0.35rem">
    <div class="lbl-cap text-center">LABEL · 18 AUG</div><div /><div class="lbl-cap text-center">LABEL · 12 SEP</div>
    <template v-for="f in [['Question', '', ''], ['Agent', 'a3f9c21', '+ ‘compare papers’ skill'], ['Sources', 'snapshot-20260810', 'snapshot-20260910'], ['Model id', '', ''], ['Parameters', '', ''], ['Harness', '', ''], ['Room limits', '', '']]" :key="f[0]">
      <div class="lbl-row" :class="{ 'lbl-diff': f[2] }">{{ f[0] }} <span v-if="f[2]" class="font-mono font-normal">{{ f[1] }}</span></div>
      <div class="text-center text-xl font-bold" :style="{ color: f[2] ? 'var(--dm-purple)' : 'var(--dm-muted)' }">{{ f[2] ? '≠' : '=' }}</div>
      <div class="lbl-row" :class="{ 'lbl-diff': f[2] }">{{ f[0] }} <span v-if="f[2]" class="font-normal" :class="{ 'font-mono': !f[2].startsWith('+') }">{{ f[2] }}</span></div>
    </template>
  </div>
  <div class="mt-5 text-center text-xl font-bold" style="color: var(--dm-purple)">A diff points at what changed</div>
</div>

<style>
.lbl-cap { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.lbl-field { padding: 0.15rem 0.6rem; border-radius: 6px; background: var(--dm-navy); color: #fff; }
.lbl-row { padding: 0.2rem 0.8rem; border-radius: 6px; background: var(--dm-surface); color: var(--dm-muted); text-align: center; }
.lbl-diff { background: var(--dm-authentic); color: var(--dm-purple); font-weight: 700; border: 1.2px solid var(--dm-purple); }
</style>
