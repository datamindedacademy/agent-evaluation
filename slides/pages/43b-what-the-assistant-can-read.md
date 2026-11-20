---
layout: default
outline: 43b
tag: 'Lab'
---

# What the assistant can read

<!--
What it has to work with: a model, a prompt and seven tools, plain Python functions. The model only sees their names and descriptions, never the code. Each tool reads one part of the frituur's data: get_menu every product with today's price, get_allergens the allergens of one product, get_orders the orders between two dates with what was in them, get_feedback the reviews, get_customer one loyalty customer by id, and the two document tools the house rules, the menu changes and Rita's logbook. Some answers are only in the documents. No tool reads old prices or the deliveries.

Two things hold still for every run. Today is always Sunday 1 November 2026, otherwise "last Tuesday" means another day every time you run it. And every question the agent answers is recorded as a trace in Phoenix.

Don't mention yet that get_orders stops at 250 orders and that its end date is excluded: that's what exercise 3 lets people find.
-->

<div class="sk" style="height: 348px">
  <div class="sk-left" style="top: 134px">
    <div class="sk-bot"><span class="i-ph-robot-bold"></span>Rita's assistant</div>
    <div class="sk-chip"><span class="i-ph-calendar-blank-bold"></span>Today: Sun 1 Nov 2026</div>
    <div class="sk-chip"><span class="i-ph-eye-bold"></span>Traced in Phoenix</div>
  </div>
  <div class="sk-panel" style="top: -6px; height: 299px"><span><span class="i-ph-database-bold"></span> frituur.db</span></div>
  <div class="sk-panel" style="top: 300px; height: 54px"></div>
  <svg class="sk-lines" width="272" height="348" viewBox="0 0 272 348">
    <path d="M0,168 C70,168 70,21 120,21 L272,21" style="fill:none; stroke:var(--dm-purple); stroke-width:2"/><path d="M0,168 C70,168 70,70 120,70 L272,70" style="fill:none; stroke:var(--dm-purple); stroke-width:2"/><path d="M0,168 C70,168 70,119 120,119 L272,119" style="fill:none; stroke:var(--dm-purple); stroke-width:2"/><path d="M0,168 C70,168 70,168 120,168 L272,168" style="fill:none; stroke:var(--dm-purple); stroke-width:2"/><path d="M0,168 C70,168 70,217 120,217 L272,217" style="fill:none; stroke:var(--dm-purple); stroke-width:2"/><path d="M0,168 C70,168 70,327 120,327 L272,327" style="fill:none; stroke:var(--dm-purple); stroke-width:2"/>
    <g class="sk-labels"><text x="128" y="14">get_menu</text><text x="128" y="63">get_allergens</text><text x="128" y="112">get_orders</text><text x="128" y="161">get_feedback</text><text x="128" y="210">get_customer</text><text x="128" y="320">list_documents</text><text x="128" y="346">read_document</text></g>
  </svg>
  <div class="sk-data">
    <div class="sk-tile"><span class="i-ph-hamburger-bold"></span>Menu and today's prices</div>
    <div class="sk-tile"><span class="i-ph-warning-bold"></span>Allergens</div>
    <div class="sk-tile"><span class="i-ph-receipt-bold"></span>Orders and what was in them</div>
    <div class="sk-tile"><span class="i-ph-star-bold"></span>Reviews</div>
    <div class="sk-tile"><span class="i-ph-identification-card-bold"></span>Loyalty customers</div>
    <div class="sk-tile sk-none"><span class="i-ph-truck-bold"></span>Deliveries, old prices<small>no tool</small></div>
    <div class="sk-docs"><div class="sk-tile"><span class="i-ph-file-text-bold"></span>House rules</div><div class="sk-tile"><span class="i-ph-file-text-bold"></span>Menu changes</div><div class="sk-tile"><span class="i-ph-file-text-bold"></span>Logbook</div></div>
  </div>
</div>

<style>
.sk { position: relative; margin-top: 1.6rem; }
.sk-left { position: absolute; left: 0; width: 200px; display: flex; flex-direction: column; gap: 8px; }
.sk-bot { height: 68px; display: flex; align-items: center; gap: 10px; padding: 0 16px; border-radius: 14px; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 17px; }
.sk-bot span { font-size: 28px; color: var(--dm-lilac); flex: none; }
.sk-chip { display: flex; align-items: center; gap: 6px; font-size: 13px; color: var(--dm-muted); }
.sk-lines { position: absolute; left: 200px; top: 0; z-index: 1; }
.sk-labels text { font-family: var(--slidev-code-font-family, monospace); font-size: 15px; font-weight: 600; fill: var(--dm-purple); }
.sk-panel { position: absolute; left: 460px; right: 0; border-radius: 14px; background: var(--dm-surface); }
.sk-panel > span { position: absolute; right: 14px; top: 10px; font-family: var(--slidev-code-font-family, monospace); font-size: 13px; color: var(--dm-muted); display: flex; align-items: center; gap: 4px; }
.sk-data { position: absolute; left: 472px; right: 0; top: 0; display: grid; grid-auto-rows: 42px; row-gap: 7px; }
.sk-tile { justify-self: start; display: flex; align-items: center; gap: 10px; padding: 0 14px; border-radius: 10px; background: #fff; font-size: 16px; color: var(--dm-navy); white-space: nowrap; }
.sk-tile > span { font-size: 20px; color: var(--dm-purple); flex: none; }
.sk-none { background: none; border: 1.5px dashed var(--dm-muted); color: var(--dm-muted); }
.sk-none > span { color: var(--dm-muted); }
.sk-none small { font-size: 13px; margin-left: 4px; }
.sk-docs { transform: translateY(12px); display: flex; gap: 6px; }
.sk-docs .sk-tile { gap: 6px; padding: 0 10px; font-size: 15px; }
.sk-docs .sk-tile > span { font-size: 18px; }
</style>
