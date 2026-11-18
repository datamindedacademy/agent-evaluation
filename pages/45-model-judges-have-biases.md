---
layout: default
outline: 45
tag: 'Backup'
clicks: 2
---

# Model judges have biases

<!--
If someone asks about judge bias. In a 2023 study, GPT-4 as a judge agreed with people 85% of the time on non-tie votes, more than people agreed with each other, 81 to 82%.

[click] But swap the order of two answers and it gave the same verdict only 65% of the time; weaker judges did worse.

[click] And older judges fell for padding: a repetitive list fooled two of the three judge models over 90% of the time. These are 2023 models; the lesson stands. Check your judge against a person, and when it compares two answers, run both orders.
-->

<div class="mt-10 px-6 flex flex-col gap-7">
  <div class="bias-row" :class="{ 'dg-dim': $clicks >= 1 }"><div class="bias-num">85%</div><div><div class="bias-label">agreed with people</div><div class="bias-note">people with each other: 81–82%</div></div></div>
  <div v-click="1"><div class="bias-row" :class="{ 'dg-dim': $clicks >= 2 }"><div class="bias-num">65%</div><div class="bias-label">same verdict, order swapped</div></div></div>
  <div v-click="2" class="bias-row"><div class="bias-num">91%</div><div><div class="bias-label">fooled by padding</div><div class="bias-note">older judges</div></div></div>
</div>

<div class="mt-10 px-6 text-sm" style="color: var(--dm-muted)">2023 models</div>

<style>
.bias-row { display: grid; grid-template-columns: 8rem 1fr; align-items: baseline; gap: 1.5rem; transition: opacity 0.3s; }
.bias-num { font-family: 'El Messiri', Arial, serif; font-weight: 700; font-size: 3rem; line-height: 1; color: var(--dm-purple); font-variant-numeric: tabular-nums; }
.bias-row.dg-dim { opacity: 0.85; }
.bias-row.dg-dim .bias-num { color: var(--dm-navy); }
.bias-label { font-size: 1.4rem; font-weight: 700; color: var(--dm-navy); }
.bias-note { font-size: 1.1rem; color: var(--dm-muted); }
</style>
