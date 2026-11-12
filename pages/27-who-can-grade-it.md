---
layout: default
tag: 'Does it work? · the grader'
outline: 27
practice: true
---

# Who decides it's right?

<!--
Back to the complaint. Asked to compare the methods in our papers from 2023 to 2025, the agent answered with one method, from a 2024 paper, and said no others exist. Is this answer right? Who could tell us?

[click] Not us, the engineers. We don't know what's in every paper.

[click] Not another model asked to grade it. It sees the answer and the sources the agent found, and it can't see a paper the agent never found. People call that a model judge; it comes back later in this part.

[click] Not the retrieval benchmark, the pub-quiz questions we wrote from chunks. It never had this question.

[click] The employee who asked can, because she co-wrote the 2023 paper. So her verdict, "misses the 2023 paper", is the real answer: worth more than anything we could write ourselves. We already wrote it down as her answer key. But she can't grade every answer after every change, so we need graders that check against that key for her, and that agree with her.
-->

<div class="grid gap-12 mt-6" style="grid-template-columns: 1fr 1.1fr">
  <div>
    <div class="cap24">IS THIS ANSWER RIGHT?</div>
    <div class="mt-3 px-5 py-4" style="background: var(--dm-gray); border-radius: 16px; font-size: 1.25rem; line-height: 1.45; color: var(--dm-muted)">
      <div class="cap24" style="color: var(--dm-muted); margin-bottom: 0.4rem">AGENT</div>
      One method, from a 2024 paper. No others exist.
    </div>
  </div>
  <div class="pt-7" style="font-size: 1.2rem">
    <div v-click class="row24"><span class="mark24" style="color: var(--dm-muted)">✗</span><span style="color: var(--dm-muted)">The engineers</span></div>
    <div v-click class="row24"><span class="mark24" style="color: var(--dm-muted)">✗</span><span style="color: var(--dm-muted)">A model judge</span></div>
    <div v-click class="row24"><span class="mark24" style="color: var(--dm-muted)">✗</span><span style="color: var(--dm-muted)">The retrieval benchmark</span></div>
    <div v-click class="row24" style="border-bottom: 1px solid var(--dm-lavender)">
      <span class="mark24" style="color: var(--dm-purple)">✓</span>
      <svg viewBox="-13 -16 26 28" style="width: 1.6rem; height: 1.7rem; flex: none"><g fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></svg>
      <span class="font-bold" style="color: var(--dm-navy)">The employee who asked</span>
    </div>
  </div>
</div>

<style>
.cap24 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.row24 { display: flex; align-items: center; gap: 0.9rem; padding: 0.75rem 0; border-top: 1px solid var(--dm-lavender); }
.mark24 { font-weight: 700; font-size: 1.4rem; width: 1.4rem; text-align: center; }
</style>
