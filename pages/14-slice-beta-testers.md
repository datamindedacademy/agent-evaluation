---
layout: default
outline: 14
tag: 'Can we measure it?'
practice: true
clicks: 3
---

# Beta tester sessions: experts, but few

<!--
The second slice, beta tester sessions. The idea: before each new version reaches everyone, people who know the field use it on their own questions and judge every answer. For us, that's sessions with employees. We run one every two weeks, and one every time we connect a new source, and every session brings different uses. Each session gave us two things: the tasks they want the agent to do, and a verdict on every answer. It's user acceptance testing: the finance team checking a new dashboard before it goes live.

[click] What it gives you: real tasks, an expert verdict, and what right looks like. Of the four tags, it handles many right answers: a person recognises a good answer nobody listed. And only an expert can tell: an expert knows the 2023 paper exists. Her verdict came from one of these sessions. And it gives you exactly what you need to write tests, and later today to check a model that grades answers.

[click] What it misses: it's a few people, slow and expensive, so you run it rarely. It sees one version, once, not everything that moves afterwards. It gives a handful of verdicts, not a count over every run, and it doesn't say which step went wrong. And people don't always agree: two employees with different jobs judged the same answer differently.

[click] When to use it: before a release or a new stage, to set what right is and to check your graders. Before you plan them, ask yourself: who are the users, what do they want, what do they need, and how often do they use it? But sessions end. What about the 6,000 people using it every day?
-->

<div class="sl-idea">Before release, experts use the new version and judge every answer</div>

<svg class="dg sl-when" viewBox="0 0 880 58">
  <rect x="0" y="6" width="280" height="32" rx="16" style="fill:var(--dm-surface)"/>
  <text x="140" y="27" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">on every change</text>
  <rect x="290" y="6" width="280" height="32" rx="16" :style="$clicks >= 3 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-surface)'" style="transition: fill 0.4s"/>
  <text x="430" y="27" text-anchor="middle" :style="$clicks >= 3 ? 'fill:#fff;font-weight:700' : 'fill:var(--dm-muted)'" style="font-size:15px">{{ $clicks >= 3 ? 'USE IT · before a release: set the bar' : 'before a release' }}</text>
  <rect x="610" y="6" width="270" height="32" rx="16" style="fill:var(--dm-surface)"/>
  <text x="745" y="27" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">after launch</text>
  <path d="M590 2 V42" style="stroke:var(--dm-navy);stroke-width:2;stroke-dasharray:3 3"/>
  <text x="590" y="56" text-anchor="middle" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">RELEASE</text>
</svg>

<div class="sl-main">
<svg class="dg" viewBox="0 0 600 270">
  <text x="20" y="22" class="dg-cap" style="font-size:12px">A SESSION: PEOPLE WHO KNOW THE FIELD</text>
  <circle cx="50" cy="58" r="15" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
  <path d="M25 110 a25 25 0 0 1 50 0 z" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
  <circle cx="130" cy="58" r="15" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
  <path d="M105 110 a25 25 0 0 1 50 0 z" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
  <circle cx="210" cy="58" r="15" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
  <path d="M185 110 a25 25 0 0 1 50 0 z" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
  <circle cx="290" cy="58" r="15" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
  <path d="M265 110 a25 25 0 0 1 50 0 z" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2"/>
  <g v-click="1">
    <circle cx="50" cy="132" r="13" style="fill:var(--dm-navy)"/><text x="50" y="138" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">✓</text>
    <circle cx="130" cy="132" r="13" style="fill:var(--dm-navy)"/><text x="130" y="138" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">✓</text>
    <circle cx="210" cy="132" r="13" style="fill:var(--dm-coral)"/><text x="210" y="138" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">✗</text>
    <circle cx="290" cy="132" r="13" style="fill:var(--dm-navy)"/><text x="290" y="138" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">✓</text>
    <path d="M300 46 L372 40" style="stroke:var(--dm-purple);stroke-width:1.5"/>
    <rect x="372" y="22" width="214" height="34" rx="8" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.5"/>
    <text x="479" y="45" text-anchor="middle" style="font-size:15px;fill:var(--dm-purple)">“Misses the 2023 paper”</text>
  </g>
  <g v-click="2">
    <g style="fill:#c4c3d0"><circle cx="392" cy="96" r="2.2"/><circle cx="399" cy="96" r="2.2"/><circle cx="406" cy="96" r="2.2"/><circle cx="413" cy="96" r="2.2"/><circle cx="420" cy="96" r="2.2"/><circle cx="427" cy="96" r="2.2"/><circle cx="434" cy="96" r="2.2"/><circle cx="441" cy="96" r="2.2"/><circle cx="448" cy="96" r="2.2"/><circle cx="455" cy="96" r="2.2"/><circle cx="462" cy="96" r="2.2"/><circle cx="469" cy="96" r="2.2"/><circle cx="476" cy="96" r="2.2"/><circle cx="483" cy="96" r="2.2"/><circle cx="490" cy="96" r="2.2"/><circle cx="497" cy="96" r="2.2"/><circle cx="504" cy="96" r="2.2"/><circle cx="511" cy="96" r="2.2"/><circle cx="518" cy="96" r="2.2"/><circle cx="525" cy="96" r="2.2"/><circle cx="532" cy="96" r="2.2"/><circle cx="539" cy="96" r="2.2"/><circle cx="546" cy="96" r="2.2"/><circle cx="553" cy="96" r="2.2"/><circle cx="560" cy="96" r="2.2"/><circle cx="567" cy="96" r="2.2"/><circle cx="574" cy="96" r="2.2"/><circle cx="581" cy="96" r="2.2"/><circle cx="392" cy="103" r="2.2"/><circle cx="399" cy="103" r="2.2"/><circle cx="406" cy="103" r="2.2"/><circle cx="413" cy="103" r="2.2"/><circle cx="420" cy="103" r="2.2"/><circle cx="427" cy="103" r="2.2"/><circle cx="434" cy="103" r="2.2"/><circle cx="441" cy="103" r="2.2"/><circle cx="448" cy="103" r="2.2"/><circle cx="455" cy="103" r="2.2"/><circle cx="462" cy="103" r="2.2"/><circle cx="469" cy="103" r="2.2"/><circle cx="476" cy="103" r="2.2"/><circle cx="483" cy="103" r="2.2"/><circle cx="490" cy="103" r="2.2"/><circle cx="497" cy="103" r="2.2"/><circle cx="504" cy="103" r="2.2"/><circle cx="511" cy="103" r="2.2"/><circle cx="518" cy="103" r="2.2"/><circle cx="525" cy="103" r="2.2"/><circle cx="532" cy="103" r="2.2"/><circle cx="539" cy="103" r="2.2"/><circle cx="546" cy="103" r="2.2"/><circle cx="553" cy="103" r="2.2"/><circle cx="560" cy="103" r="2.2"/><circle cx="567" cy="103" r="2.2"/><circle cx="574" cy="103" r="2.2"/><circle cx="581" cy="103" r="2.2"/><circle cx="392" cy="110" r="2.2"/><circle cx="399" cy="110" r="2.2"/><circle cx="406" cy="110" r="2.2"/><circle cx="413" cy="110" r="2.2"/><circle cx="420" cy="110" r="2.2"/><circle cx="427" cy="110" r="2.2"/><circle cx="434" cy="110" r="2.2"/><circle cx="441" cy="110" r="2.2"/><circle cx="448" cy="110" r="2.2"/><circle cx="455" cy="110" r="2.2"/><circle cx="462" cy="110" r="2.2"/><circle cx="469" cy="110" r="2.2"/><circle cx="476" cy="110" r="2.2"/><circle cx="483" cy="110" r="2.2"/><circle cx="490" cy="110" r="2.2"/><circle cx="497" cy="110" r="2.2"/><circle cx="504" cy="110" r="2.2"/><circle cx="511" cy="110" r="2.2"/><circle cx="518" cy="110" r="2.2"/><circle cx="525" cy="110" r="2.2"/><circle cx="532" cy="110" r="2.2"/><circle cx="539" cy="110" r="2.2"/><circle cx="546" cy="110" r="2.2"/><circle cx="553" cy="110" r="2.2"/><circle cx="560" cy="110" r="2.2"/><circle cx="567" cy="110" r="2.2"/><circle cx="574" cy="110" r="2.2"/><circle cx="581" cy="110" r="2.2"/><circle cx="392" cy="117" r="2.2"/><circle cx="399" cy="117" r="2.2"/><circle cx="406" cy="117" r="2.2"/><circle cx="413" cy="117" r="2.2"/><circle cx="420" cy="117" r="2.2"/><circle cx="427" cy="117" r="2.2"/><circle cx="434" cy="117" r="2.2"/><circle cx="441" cy="117" r="2.2"/><circle cx="448" cy="117" r="2.2"/><circle cx="455" cy="117" r="2.2"/><circle cx="462" cy="117" r="2.2"/><circle cx="469" cy="117" r="2.2"/><circle cx="476" cy="117" r="2.2"/><circle cx="483" cy="117" r="2.2"/><circle cx="490" cy="117" r="2.2"/><circle cx="497" cy="117" r="2.2"/><circle cx="504" cy="117" r="2.2"/><circle cx="511" cy="117" r="2.2"/><circle cx="518" cy="117" r="2.2"/><circle cx="525" cy="117" r="2.2"/><circle cx="532" cy="117" r="2.2"/><circle cx="539" cy="117" r="2.2"/><circle cx="546" cy="117" r="2.2"/><circle cx="553" cy="117" r="2.2"/><circle cx="560" cy="117" r="2.2"/><circle cx="567" cy="117" r="2.2"/><circle cx="574" cy="117" r="2.2"/><circle cx="581" cy="117" r="2.2"/><circle cx="392" cy="124" r="2.2"/><circle cx="399" cy="124" r="2.2"/><circle cx="406" cy="124" r="2.2"/><circle cx="413" cy="124" r="2.2"/><circle cx="420" cy="124" r="2.2"/><circle cx="427" cy="124" r="2.2"/><circle cx="434" cy="124" r="2.2"/><circle cx="441" cy="124" r="2.2"/><circle cx="448" cy="124" r="2.2"/><circle cx="455" cy="124" r="2.2"/><circle cx="462" cy="124" r="2.2"/><circle cx="469" cy="124" r="2.2"/><circle cx="476" cy="124" r="2.2"/><circle cx="483" cy="124" r="2.2"/><circle cx="490" cy="124" r="2.2"/><circle cx="497" cy="124" r="2.2"/><circle cx="504" cy="124" r="2.2"/><circle cx="511" cy="124" r="2.2"/><circle cx="518" cy="124" r="2.2"/><circle cx="525" cy="124" r="2.2"/><circle cx="532" cy="124" r="2.2"/><circle cx="539" cy="124" r="2.2"/><circle cx="546" cy="124" r="2.2"/><circle cx="553" cy="124" r="2.2"/><circle cx="560" cy="124" r="2.2"/><circle cx="567" cy="124" r="2.2"/><circle cx="574" cy="124" r="2.2"/><circle cx="581" cy="124" r="2.2"/><circle cx="392" cy="131" r="2.2"/><circle cx="399" cy="131" r="2.2"/><circle cx="406" cy="131" r="2.2"/><circle cx="413" cy="131" r="2.2"/><circle cx="420" cy="131" r="2.2"/><circle cx="427" cy="131" r="2.2"/><circle cx="434" cy="131" r="2.2"/><circle cx="441" cy="131" r="2.2"/><circle cx="448" cy="131" r="2.2"/><circle cx="455" cy="131" r="2.2"/><circle cx="462" cy="131" r="2.2"/><circle cx="469" cy="131" r="2.2"/><circle cx="476" cy="131" r="2.2"/><circle cx="483" cy="131" r="2.2"/><circle cx="490" cy="131" r="2.2"/><circle cx="497" cy="131" r="2.2"/><circle cx="504" cy="131" r="2.2"/><circle cx="511" cy="131" r="2.2"/><circle cx="518" cy="131" r="2.2"/><circle cx="525" cy="131" r="2.2"/><circle cx="532" cy="131" r="2.2"/><circle cx="539" cy="131" r="2.2"/><circle cx="546" cy="131" r="2.2"/><circle cx="553" cy="131" r="2.2"/><circle cx="560" cy="131" r="2.2"/><circle cx="567" cy="131" r="2.2"/><circle cx="574" cy="131" r="2.2"/><circle cx="581" cy="131" r="2.2"/></g>
    <text x="490" y="152" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">4 people · 6,000 users</text>
  </g>
  <text x="20" y="168" class="dg-cap" style="font-size:11px">EVERY TWO WEEKS, AND ONE PER NEW SOURCE</text>
  <rect x="20" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="41" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="62" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="83" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="104" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="125" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="146" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="167" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="188" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="209" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="230" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="251" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="272" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="293" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="314" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="335" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="356" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="377" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="398" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="419" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="440" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="461" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="482" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="503" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="524" y="176" width="17" height="17" rx="3" style="fill:var(--dm-purple)"/>
  <rect x="545" y="176" width="17" height="17" rx="3" style="fill:var(--dm-surface)"/>
  <rect x="167" y="176" width="17" height="17" rx="3" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.5"/>
  <rect x="419" y="176" width="17" height="17" rx="3" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.5"/>
  <g v-click="1"><text x="20" y="226" style="font-size:18px;fill:var(--dm-navy)"><tspan style="font-weight:700;fill:var(--dm-purple)">CATCHES </tspan> real tasks · an expert verdict</text></g>
  <g v-click="2"><text x="20" y="258" style="font-size:18px;fill:var(--dm-coral)"><tspan style="font-weight:700">MISSES </tspan> few people · slow, expensive · testers disagree</text></g>
</svg>
<div class="sl-card">
  <svg class="dg" viewBox="62 24 308 268" style="width: 5.5rem">
    <path d="M182 168 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M252 242 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:3"/>
    <circle cx="336" cy="196" r="11" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:3"/>
    <path d="M128 98 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M262 140 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:4"/>
    <circle cx="150" cy="190" r="10" style="fill:#fff;stroke:var(--dm-purple);stroke-width:3"/>
    <path d="M74 28 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M112 72 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:3"/>
    <circle cx="220" cy="56" r="9" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:3"/>
    <circle cx="200" cy="118" r="13" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:3"/>
    <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
      <circle cx="275" cy="140" r="13" style="fill:none;stroke:var(--dm-coral);stroke-width:4"/>
      <circle cx="150" cy="190" r="10" style="fill:none;stroke:var(--dm-coral);stroke-width:4"/>
    </g>
  </svg>
  <div class="sl-of">SLICE 2 OF 3</div>
  <div v-click="1" class="sl-tags">
    <DmHard kind="expert" /><DmHard kind="answers" /><DmHard kind="steps" grey :coral="$clicks >= 2" /><DmHard kind="moves" grey :coral="$clicks >= 2" />
  </div>
</div>
</div>

<style>
.sl-idea { font-size: 1.3rem; color: var(--dm-navy); margin-top: 0.4rem; }
.sl-when { margin-top: 0.9rem; }
.sl-main { display: grid; grid-template-columns: 1fr 13.5rem; gap: 1.5rem; margin-top: 1rem; align-items: start; }
.sl-card { padding: 0.8rem 1rem; border-radius: 0.75rem; background: var(--dm-card); display: flex; flex-direction: column; align-items: center; }
.sl-of { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); font-weight: 700; margin-top: 0.4rem; }
.sl-tags { display: flex; flex-direction: column; gap: 0.4rem; margin-top: 0.8rem; width: 100%; }
.sl-tags .dm-hard { font-size: 0.85rem; justify-content: flex-start; }
</style>
