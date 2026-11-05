---
layout: default
outline: 31
tag: Designing the test set
agent: coding
---

# Twenty-five tasks, <span class="dm-accent">two days, no babysitting</span>

<!--
Now our own benchmark, built from the pieces of this section.

[click] We wrote 25 tasks, in four clusters of real work, all taken from the last few weeks: new Terraform on an existing codebase, troubleshooting, messy data in Python, and making Terraform production-ready. Every task was something one of us had already done, so the right answer already existed.

[click] Each task is a folder. The instruction the agent sees. A workspace with the existing code or data. Hidden tests the agent never sees: that's the grader. And the reference solution from earlier, which passes them. Folders like this are what Harbor runs, the tool from the last slide: a fresh container per task, then the hidden tests.

[click] One rule: every grade is automatic. The Terraform tests parse the code and run terraform validate, offline, with nobody watching. That doesn't prove the code would apply on a real cloud account. Checking that was too hard for now, so it's a trade-off we chose.

[click] Why so strict? If you can't run a benchmark unattended, you won't run it repeatedly, and a benchmark you don't re-run is a one-time test. All of this took about two days, if you're disciplined about it. Niels's folder keeps the starter files in workspace/, where Harbor's own template calls it environment/. And because it runs by itself, we could run it on every model. Here is what it said.
-->

<div class="grid grid-cols-2 gap-8 mt-0 items-start">
  <div v-click="1" :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <Stat value="25" label="From the last weeks' real work" />
    <div class="mt-3 flex flex-wrap gap-2 text-sm">
      <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">New Terraform on existing code <b>6</b></span>
      <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">Troubleshooting <b>5</b></span>
      <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">Messy data in Python <b>10</b></span>
      <span class="px-3 py-1 rounded-lg" style="background: var(--dm-surface)">Production-ready Terraform <b>4</b></span>
    </div>
  </div>
  <div v-click="2" :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <div class="flex items-center gap-2 mb-2 text-sm" style="color: var(--dm-muted)"><img src="/tools/harbor-logo.png" alt="Harbor" style="height: 1.4rem" /> <span>runs on <b style="color: var(--dm-navy)">Harbor</b>: one container per task</span></div>
    <div class="p-4 rounded-xl text-sm leading-7" style="background: var(--dm-surface); font-family: ui-monospace, Menlo, monospace">
      <div class="font-bold">exercise-XX/</div>
      <div class="pl-4 flex justify-between"><span>instruction.md</span><span style="color: var(--dm-muted); font-family: 'DM Sans', sans-serif">what the agent sees</span></div>
      <div class="pl-4 flex justify-between"><span>workspace/</span><span style="color: var(--dm-muted); font-family: 'DM Sans', sans-serif">existing code or data</span></div>
      <div class="pl-4 flex justify-between"><span>tests/</span><span style="color: var(--dm-purple); font-family: 'DM Sans', sans-serif">hidden: the grader</span></div>
      <div class="pl-4 flex justify-between"><span>solution/</span><span style="color: var(--dm-muted); font-family: 'DM Sans', sans-serif">reference solution</span></div>
    </div>
  </div>
</div>

<div v-click="3" :class="$clicks > 3 ? 'dg-dim' : ''" class="mt-5" style="transition: opacity 0.3s">
  <DmBanner tone="authentic"><span class="font-bold">Every grade automatic:</span> HCL parser + <span style="font-family: ui-monospace, Menlo, monospace">terraform validate</span>, offline</DmBanner>
</div>

<div v-click="4" class="mt-5 flex items-center gap-4">
  <div class="text-xl font-bold flex-1">“If you can't run a benchmark unattended, you won't run it repeatedly.”</div>
  <span class="px-3 py-1 rounded-lg text-sm whitespace-nowrap" style="background: var(--dm-lilac); color: var(--dm-navy)">≈ 2 days, if disciplined</span>
</div>
