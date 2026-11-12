---
layout: default
tag: 'Can we measure it?'
outline: 17
clicks: 4
---

# Remember: measuring

<!--
Remember measuring. One run is one sample: hold still what you can, repeat what you can't, record everything. And no single check is enough: one check is one slice.

[click] Automated tests, on every change.

[click] Beta testers, before a release.

[click] A/B testing, after launch.

[click] That's the ground under the loop. Now we can go round it, starting with the first question: does it really fail, or was she unlucky? And to answer that, we first need something to test it on.
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">One run is one sample;<br>one check is one slice.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Tests</div><div style="color: var(--dm-muted)">→ every change</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Beta testers</div><div style="color: var(--dm-muted)">→ before release</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">A/B</div><div style="color: var(--dm-muted)">→ after launch</div></div>
  </div>
</div>
<EvalLoop v-else uid="17" compact next="broken" style="width: 62%; margin: 1.5rem auto 0" />
