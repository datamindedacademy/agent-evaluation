---
layout: default
outline: 13
tag: 'Can we measure it?'
clicks: 3
---

# Automated tests: fast, but only what you asked

<!--
The first slice, automated tests. The idea: write down tasks, each with what right looks like, let the agent run them, and let a program grade every run, a code check or, later today, a model, with no person in the loop. Held still, run several times, recorded: everything from the last few slides. For us, a task is "compare the methods in our papers from 2023 to 2025", and right means the answer includes the 2023 paper; the day it acts, a task is "share this report", and right means the sharing list. You know this slice: it's your CI, the dbt tests on the table.

[click] What it gives you: it's fast, it's repeatable, it runs on every change, and nobody has to get a wrong answer for you to find out. Of the four tags, it handles everything moves: the same tasks, on a frozen copy, rerun and counted. And many steps: a test can check the steps the task can't skip. It's the only slice that can warn you before a user sees the problem.

[click] What it misses: only what someone thought to test. If the 2023-paper question isn't in the set, the suite stays green. Many right answers and what only an expert knows slip through, unless someone wrote them down first. A set that doesn't look like real use gives false confidence: a green build and unhappy users. And it costs effort to build, and to keep up as the agent and the model change.

[click] When to use it: on every change and before every release, as the gate. Its blind spots are exactly what the other two slices cover.
-->

<div class="sl-idea">Write tasks with what right looks like; a program grades every run</div>

<svg class="dg sl-when" viewBox="0 0 880 58">
  <rect x="0" y="6" width="280" height="32" rx="16" :style="$clicks >= 3 ? 'fill:var(--dm-purple)' : 'fill:var(--dm-surface)'" style="transition: fill 0.4s"/>
  <text x="140" y="27" text-anchor="middle" :style="$clicks >= 3 ? 'fill:#fff;font-weight:700' : 'fill:var(--dm-muted)'" style="font-size:15px">{{ $clicks >= 3 ? 'USE IT · every change, as the gate' : 'on every change' }}</text>
  <rect x="290" y="6" width="280" height="32" rx="16" style="fill:var(--dm-surface)"/>
  <text x="430" y="27" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">before a release</text>
  <rect x="610" y="6" width="270" height="32" rx="16" style="fill:var(--dm-surface)"/>
  <text x="745" y="27" text-anchor="middle" style="font-size:15px;fill:var(--dm-muted)">after launch</text>
  <path d="M590 2 V42" style="stroke:var(--dm-navy);stroke-width:2;stroke-dasharray:3 3"/>
  <text x="590" y="56" text-anchor="middle" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">RELEASE</text>
</svg>

<div class="sl-main">
<svg class="dg" viewBox="0 0 600 270">
  <!-- the suite: tasks with answer keys; at CATCHES a program grades every run, fast -->
  <text x="20" y="22" class="dg-cap" style="font-size:12px">THE TEST SUITE</text>
  <rect x="10" y="34" width="330" height="140" rx="12" :style="$clicks >= 2 ? 'stroke:var(--dm-coral);stroke-dasharray:6 4' : 'stroke:var(--dm-lilac)'" style="fill:none;stroke-width:2"/>
  <rect v-for="i in 40" :key="i" :x="24 + ((i - 1) % 10) * 31" :y="48 + Math.floor((i - 1) / 10) * 30" width="22" height="22" rx="5" :style="{ fill: $clicks >= 1 ? 'var(--dm-navy)' : '#fff', stroke: $clicks >= 1 ? 'var(--dm-navy)' : 'var(--dm-purple)', strokeWidth: 1.5, transition: 'fill 0.25s', transitionDelay: (i * 12) + 'ms' }"/>
  <g v-click="1">
    <text x="360" y="62" style="font-size:16px;font-weight:700;fill:var(--dm-navy)">40 / 40 ✓</text>
    <text x="360" y="84" style="font-size:15px;fill:var(--dm-muted)">graded by a program,</text>
    <text x="360" y="102" style="font-size:15px;fill:var(--dm-muted)">every run, in minutes</text>
    <text x="20" y="206" style="font-size:18px;fill:var(--dm-navy)"><tspan style="font-weight:700;fill:var(--dm-purple)">CATCHES </tspan> fast · repeatable · before any user sees it</text>
  </g>
  <!-- the question nobody wrote down sits outside the suite -->
  <g v-click="2">
    <rect x="362" y="126" width="40" height="40" rx="8" style="fill:#fff;stroke:var(--dm-coral);stroke-width:2.5;stroke-dasharray:5 4"/>
    <text x="382" y="154" text-anchor="middle" style="font-size:22px;font-weight:700;fill:var(--dm-coral)">?</text>
    <text x="414" y="142" style="font-size:15px;fill:var(--dm-coral)">the question</text>
    <text x="414" y="161" style="font-size:15px;fill:var(--dm-coral)">nobody wrote down</text>
    <text x="20" y="246" style="font-size:18px;fill:var(--dm-coral)"><tspan style="font-weight:700">MISSES </tspan> only what someone thought to test</text>
  </g>
</svg>
<div class="sl-card">
  <svg class="dg" viewBox="62 24 308 268" style="width: 5.5rem">
    <path d="M182 168 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M252 242 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:3"/>
    <circle cx="336" cy="196" r="11" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:3"/>
    <path d="M128 98 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M262 140 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" style="fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:3"/>
    <circle cx="150" cy="190" r="10" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:3"/>
    <path d="M74 28 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M112 72 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:4"/>
    <circle cx="220" cy="56" r="9" style="fill:#fff;stroke:var(--dm-purple);stroke-width:3"/>
    <circle cx="200" cy="118" r="13" style="fill:#fff;stroke:var(--dm-purple);stroke-width:3"/>
    <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
      <circle cx="124" cy="72" r="12" style="fill:none;stroke:var(--dm-coral);stroke-width:4"/>
      <circle cx="220" cy="56" r="9" style="fill:none;stroke:var(--dm-coral);stroke-width:4"/>
      <circle cx="200" cy="118" r="13" style="fill:none;stroke:var(--dm-coral);stroke-width:4"/>
    </g>
  </svg>
  <div class="sl-of">SLICE 1 OF 3</div>
  <div v-click="1" class="sl-tags">
    <DmHard kind="steps" /><DmHard kind="moves" /><DmHard kind="expert" grey :coral="$clicks >= 2" /><DmHard kind="answers" grey :coral="$clicks >= 2" />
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
