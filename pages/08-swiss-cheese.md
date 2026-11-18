---
layout: default
outline: 8
tag: 'Measuring'
clicks: 5
---

# You can't be perfect, but you can have Swiss cheese

<!--
Five reasons, and no single check handles all five. So we do what safety engineers do: Swiss cheese. Each check is a slice, and every slice has holes. You already do this with data: dbt tests in CI, the finance team checking a new dashboard before go-live, and the finance user who emails that a number looks off.

[click] The first slice: automated tests, a program that checks every task on every change. Fast and repeatable, and it covers the three reasons under it, but it only checks what someone thought to ask.

[click] The second: beta tester sessions, where a few people who know the field use the new version on their own questions and judge every answer. They bring the real tasks and the expert eye, but they're few, slow, and don't always agree.

[click] The third: production: monitoring, feedback buttons, A/B tests on real users. It sees real use at real scale, but it's late: when it fires, someone already got a wrong answer, as when a support bot invented a login policy and users found it on Reddit before the company did.

[click] Stack them, and a problem only reaches a user if it slips through a hole in every slice at once. Here it slipped past the tests and the beta testers, and production caught it.

[click] Between them, every one of the five reasons is covered by at least one slice, and none by all three. That's the trade-off from the start of this part: the cheap slice sees only what you asked, the expert slice costs time, and the free slice is late. So you keep all three. And when one of them finds a hole, what do you do with it?

VERIFY: the support-bot incident facts (Fortune, 19 Apr 2025; AI Incident Database 1039).
-->

<!-- the slices come in one per click, spread on the diagonal (violet while spoken about, navy after), and slide together on click 4; the labels stay in their columns, in the stack's order -->
<DmCheese uid="08" :show="Math.min($clicks, 3)" :merged="$clicks >= 4" :tones="[1, 2, 3].map(i => $clicks === i ? 'violet' : 'navy')" :arrow="$clicks >= 4" :ring="$clicks >= 4 ? [1, 2] : []" style="max-height: 25rem; margin-top: -0.4rem">
  <g v-for="(s, i) in [
      { x: 145, name: 'AUTOMATED TESTS', line: 'fast · only what you asked', tags: ['answers', 'moves', 'steps'] },
      { x: 430, name: 'BETA TESTER SESSIONS', line: 'real tasks · few, slow', tags: ['expert', 'tasks'] },
      { x: 715, name: 'PRODUCTION', line: 'real use · late', tags: ['tasks', 'moves'] },
    ]" :key="s.name" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.4s' }">
    <text :x="s.x" y="240" text-anchor="middle" class="dg-cap" :style="$clicks === i + 1 ? 'font-size:16px;font-weight:700' : 'font-size:16px;fill:var(--dm-muted)'">{{ s.name }}</text>
    <text :x="s.x" y="263" text-anchor="middle" style="font-size:16px;fill:var(--dm-muted)">{{ s.line }}</text>
    <foreignObject :x="s.x - 130" y="273" width="260" height="90"><div :class="{ 'dg-dim': $clicks >= 4 }" style="display:flex;flex-direction:column;align-items:center;gap:4px"><DmHard v-for="t in s.tags" :key="t" :kind="t" grey style="font-size:13px" /></div></foreignObject>
  </g>
  <text v-click="5" x="430" y="392" text-anchor="middle" style="font-size:24px;font-weight:700;fill:var(--dm-purple)">Every reason, at least one slice</text>
</DmCheese>
