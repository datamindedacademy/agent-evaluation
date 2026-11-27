---
layout: default
outline: 1b
tag: 'The question'
clicks: 3
---

# About me

<!--
A bit of background: I did a master's in AI at KU Leuven, and almost a PhD in neuroscience, also at KU Leuven.

[click] Today I use AI for everything: code, slides, video, whatever the job is.

[click] A random fact: last month I used 2 billion tokens in Claude Code. I am not super proud of it.

[click] And I am from Spain, and that is where I live.
-->

<div class="me">
  <div class="row">
    <div class="lbl">BACKGROUND</div>
    <div>
      <div class="big">Master in AI <span class="where">KU Leuven</span></div>
      <div class="big"><span class="accent">Almost</span> a PhD in neuroscience <span class="where">KU Leuven</span></div>
    </div>
  </div>
  <div v-click class="row">
    <div class="lbl">AI FOR EVERYTHING</div>
    <div class="tags">
      <span class="tag">code</span><span class="tag">slides</span><span class="tag">video</span><span class="whatever">whatever the job is</span>
    </div>
  </div>
  <div v-click class="row">
    <div class="lbl">RANDOM FACT</div>
    <div>
      <div class="num">2,000,000,000</div>
      <div class="sub">Claude Code tokens last month. Not super proud of it.</div>
    </div>
  </div>
  <div v-click class="row">
    <div class="lbl">HOME</div>
    <div class="big">From Spain, and I live there</div>
  </div>
</div>

<style>
.me { margin-top: 1.4rem; }
.me .row { display: grid; grid-template-columns: 11rem 1fr; align-items: baseline; gap: 1.5rem; padding: 0.85rem 0; border-top: 1px solid var(--dm-card-border); }
.me .row:last-child { border-bottom: 1px solid var(--dm-card-border); }
.me .lbl { font-family: ui-monospace, Menlo, monospace; font-size: 0.72rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.me .big { font-size: 1.35rem; font-weight: 700; line-height: 1.35; color: var(--dm-navy); }
.me .where { font-weight: 400; font-size: 1rem; color: var(--dm-muted); margin-left: 0.4rem; }
.me .accent { color: var(--dm-purple); font-style: italic; }
.me .tags { display: flex; align-items: center; flex-wrap: wrap; gap: 0.55rem; }
.me .tag { font-size: 1.2rem; font-weight: 700; color: var(--dm-navy); border: 1.5px solid var(--dm-purple); border-radius: 9999px; padding: 0.15rem 0.95rem; }
.me .whatever { font-size: 1.1rem; color: var(--dm-muted); margin-left: 0.3rem; }
.me .num { font-size: 3.4rem; font-weight: 700; line-height: 1; letter-spacing: -0.02em; color: var(--dm-purple); font-variant-numeric: tabular-nums; }
.me .sub { font-size: 1rem; color: var(--dm-muted); margin-top: 0.4rem; }
</style>
