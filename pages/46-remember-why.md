---
layout: default
outline: 46
tag: 'Why?'
clicks: 4
---

# Remember: why

<!--
Remember why. The score says it failed; the trace says why. Read first, then automate what you found.

[click] Poor context: count the sources.

[click] Lost in a long task: count the repeated calls.

[click] Wrong call: check the arguments, and the calls that must happen.

[click] Back to the loop. Does it work? Yes. Why? Thin evidence, and a paper never read. Fixing it is other modules' job; ours was a "compare papers" skill that lists every matching paper first, then fetches each one. Next: is the new version really better, and did nothing else break?
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">The trace says why: read, then automate.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Poor context</div><div style="color: var(--dm-muted)">→ count sources</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Long task</div><div style="color: var(--dm-muted)">→ count repeats</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Wrong call</div><div style="color: var(--dm-muted)">→ arguments, required calls</div></div>
  </div>
</div>
<EvalLoop v-else uid="43" compact next="better" fix style="width: 72%; margin: 1.5rem auto 0" />
