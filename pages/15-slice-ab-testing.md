---
layout: default
outline: 15
tag: 'Can we measure it?'
clicks: 3
---

# Production A/B testing: the truth, too late

<!--
The third slice, production A/B testing. The idea: give the new version to some of your users, keep the old one for the rest, and compare what happens. Around it, monitoring, meaning logs, traces and signals like a thumbs down or a question asked twice, and whatever users tell you. It's the finance user who emails that the dashboard number looks off: always right about real use, and always after the meeting.

[click] What it gives you: real outcomes, real questions, real scale, including the ones nobody imagined. An A/B test measures what users actually do. Of the four tags, it handles everything moves: drift and new questions show up here first. And only an expert can tell: your users are your experts.

[click] What it misses: it's late. When it fires, someone already got the wrong answer. This one isn't an A/B test; it's what happens when real use is your only check. We're not the only ones who learned it this way. In April 2025 a code-editor company's AI support bot told a user that being logged out when switching devices was "expected behavior" under a new login policy. There was no such policy. Users found it first, on Hacker News and Reddit, and the cofounder then apologised for the "incorrect response from a front-line AI support bot". An A/B test also takes days or weeks, needs enough traffic, and only tests changes you deploy. Feedback is rare, it comes mostly when something is badly wrong, and users rarely say why: "Misses the 2023 paper" tells us what went wrong, not which step.

[click] When to use it: after launch, always on, to catch drift and the unexpected; an A/B test for big changes once you have the traffic. The day sharing ships, give it to some teams first and compare. We don't run A/B tests yet: for us, this slice is the next one to build. So three slices: are they three separate jobs?
-->

<div class="sl-idea">Give the new version to some users, compare what they do</div>

<svg class="dg sl-when" viewBox="0 0 880 58">
  <rect x="0" y="6" width="280" height="32" rx="16" style="fill:var(--dm-surface)"/>
  <text x="140" y="27" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">on every change</text>
  <rect x="290" y="6" width="280" height="32" rx="16" style="fill:var(--dm-surface)"/>
  <text x="430" y="27" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">before a release</text>
  <rect x="610" y="6" width="270" height="32" rx="16" :style="$clicks >= 3 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-surface)'" style="transition: fill 0.4s"/>
  <text x="745" y="27" text-anchor="middle" :style="$clicks >= 3 ? 'fill:#fff;font-weight:700' : 'fill:var(--dm-muted)'" style="font-size:15px">{{ $clicks >= 3 ? 'USE IT · after launch, always on' : 'after launch' }}</text>
  <path d="M590 2 V42" style="stroke:var(--dm-navy);stroke-width:2;stroke-dasharray:3 3"/>
  <text x="590" y="56" text-anchor="middle" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">RELEASE</text>
</svg>

<div class="sl-main">
<svg class="dg" viewBox="0 0 600 270">
  <text x="20" y="22" class="dg-cap" style="font-size:12px">YOUR USERS, SPLIT IN TWO</text>
  <circle cx="28" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="42" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="56" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="70" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="84" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="98" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="112" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="126" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="140" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="154" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="168" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="182" cy="48" r="5" style="fill:var(--dm-lilac)"/><circle cx="204" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="218" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="232" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="246" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="260" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="274" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="288" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="302" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="316" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="330" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="344" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="358" cy="48" r="5" style="fill:var(--dm-purple)"/><circle cx="28" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="42" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="56" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="70" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="84" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="98" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="112" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="126" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="140" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="154" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="168" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="182" cy="62" r="5" style="fill:var(--dm-lilac)"/><circle cx="204" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="218" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="232" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="246" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="260" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="274" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="288" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="302" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="316" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="330" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="344" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="358" cy="62" r="5" style="fill:var(--dm-purple)"/><circle cx="28" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="42" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="56" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="70" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="84" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="98" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="112" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="126" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="140" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="154" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="168" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="182" cy="76" r="5" style="fill:var(--dm-lilac)"/><circle cx="204" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="218" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="232" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="246" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="260" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="274" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="288" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="302" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="316" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="330" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="344" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="358" cy="76" r="5" style="fill:var(--dm-purple)"/><circle cx="28" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="42" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="56" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="70" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="84" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="98" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="112" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="126" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="140" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="154" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="168" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="182" cy="90" r="5" style="fill:var(--dm-lilac)"/><circle cx="204" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="218" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="232" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="246" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="260" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="274" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="288" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="302" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="316" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="330" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="344" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="358" cy="90" r="5" style="fill:var(--dm-purple)"/><circle cx="28" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="42" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="56" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="70" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="84" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="98" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="112" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="126" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="140" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="154" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="168" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="182" cy="104" r="5" style="fill:var(--dm-lilac)"/><circle cx="204" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="218" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="232" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="246" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="260" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="274" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="288" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="302" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="316" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="330" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="344" cy="104" r="5" style="fill:var(--dm-purple)"/><circle cx="358" cy="104" r="5" style="fill:var(--dm-purple)"/>
  <text x="105" y="132" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">A · old version</text>
  <text x="275" y="132" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-purple)">B · new version</text>
  <g v-click="1">
    <text x="392" y="22" class="dg-cap" style="font-size:11px">THUMBS DOWN · ILLUSTRATIVE</text>
    <text x="392" y="56" style="font-size:15px;fill:var(--dm-muted)">A</text><rect x="412" y="42" width="160" height="18" rx="4" style="fill:var(--dm-lilac)"/>
    <text x="392" y="88" style="font-size:15px;font-weight:700;fill:var(--dm-purple)">B</text><rect x="412" y="74" width="96" height="18" rx="4" style="fill:var(--dm-purple)"/>
    <text x="20" y="196" style="font-size:18px;fill:var(--dm-navy)"><tspan style="font-weight:700;fill:var(--dm-purple)">CATCHES </tspan> real outcomes, real questions, real scale</text>
  </g>
  <g v-click="2">
    <circle cx="358" cy="104" r="9" style="fill:none;stroke:var(--dm-coral);stroke-width:3"/>
    <circle cx="358" cy="104" r="5" style="fill:var(--dm-coral)"/>
    <path d="M366 110 L390 126" style="stroke:var(--dm-coral);stroke-width:1.5"/>
    <text x="394" y="136" style="font-size:15px;fill:var(--dm-coral)">already got the wrong answer</text>
    <text x="20" y="232" style="font-size:18px;fill:var(--dm-coral)"><tspan style="font-weight:700">MISSES </tspan> late: a user got it wrong first · rarely says why</text>
  </g>
</svg>
<div class="sl-card">
  <svg class="dg" viewBox="62 24 308 268" style="width: 5.5rem">
    <path d="M182 168 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M252 242 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 z" fill-rule="evenodd" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:4"/>
    <circle cx="336" cy="196" r="11" style="fill:#fff;stroke:var(--dm-purple);stroke-width:3"/>
    <path d="M128 98 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M262 140 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:3"/>
    <circle cx="150" cy="190" r="10" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:3"/>
    <path d="M74 28 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M112 72 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:3"/>
    <circle cx="220" cy="56" r="9" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:3"/>
    <circle cx="200" cy="118" r="13" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:3"/>
    <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
      <circle cx="272" cy="242" r="20" style="fill:none;stroke:var(--dm-coral);stroke-width:4"/>
      <circle cx="336" cy="196" r="11" style="fill:none;stroke:var(--dm-coral);stroke-width:4"/>
    </g>
  </svg>
  <div class="sl-of">SLICE 3 OF 3</div>
  <div v-click="1" class="sl-tags">
    <DmHard kind="expert" /><DmHard kind="moves" /><DmHard kind="answers" grey :coral="$clicks >= 2" /><DmHard kind="steps" grey :coral="$clicks >= 2" />
  </div>
</div>
</div>

<div v-if="$clicks === 2" class="sl-evidence">
  <DmEvidence src="/incidents/04-cursor.png" :tilt="-2" height="4.4rem" style="width: 100%" />
</div>

<style>
.sl-idea { font-size: 1.3rem; color: var(--dm-navy); margin-top: 0.4rem; }
.sl-when { margin-top: 0.9rem; }
.sl-main { display: grid; grid-template-columns: 1fr 13.5rem; gap: 1.5rem; margin-top: 1rem; align-items: start; }
.sl-card { padding: 0.8rem 1rem; border-radius: 0.75rem; background: var(--dm-card); display: flex; flex-direction: column; align-items: center; }
.sl-of { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple); font-weight: 700; margin-top: 0.4rem; }
.sl-tags { display: flex; flex-direction: column; gap: 0.4rem; margin-top: 0.8rem; width: 100%; }
.sl-tags .dm-hard { font-size: 0.85rem; justify-content: flex-start; }
.sl-evidence { position: absolute; left: 25rem; top: 13.5rem; width: 17rem; }
</style>
