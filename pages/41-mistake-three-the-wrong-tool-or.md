---
layout: default
outline: 41
tag: The typical mistakes, in traces
---

# Mistake 3: right idea, <span class="dm-accent">wrong call</span>

<!--
Like using a hammer where you needed a screwdriver, or asking the right colleague the wrong question.

[click] Two flavours. The agent picks the wrong tool, or it picks the right one and fills in the arguments badly. In the τ-bench customer-service benchmark, wrong arguments or wrong information were the biggest class of failures. [verify the share]

[click] In the trace you see a tool span with a wrong or malformed argument, a tool error right after, or many invalid-parameter errors on one tool, which usually means the description is poor.

[click] To catch it: check every call's arguments against the tool's schema, and count errors per tool. The fix is usually a better tool description. Phoenix ships ready-made checks for tool choice and arguments; how checks like that work comes in the next section. There is a third kind, which the next slide shows: a tool that should have been called and wasn't. A check on each call never sees it.
-->

<div class="dg-capx" style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; color: var(--dm-purple); margin-top: 0.4rem">WRONG TOOL OR ARGUMENTS</div>

<div v-click class="grid grid-cols-2 gap-6 mt-8 text-center">
  <div class="p-4 rounded-xl font-bold" style="background: var(--dm-card); color: var(--dm-purple)">wrong tool</div>
  <div class="p-4 rounded-xl font-bold" style="background: var(--dm-card); color: var(--dm-purple)">right tool, wrong arguments</div>
</div>

<div v-click class="mt-5 p-5 rounded-xl grid items-center gap-x-6 gap-y-5" style="background: var(--dm-surface); grid-template-columns: 9rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">IN THE TRACE</div>
  <div style="font-size: 1.05rem">bad argument in a tool span · error right after · many invalid-parameter errors</div>
</div>
<div v-click class="mt-3 p-5 rounded-xl grid items-center gap-x-6" style="background: var(--dm-surface); grid-template-columns: 9rem 1fr">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 10px; letter-spacing: 0.14em; color: var(--dm-purple)">CATCH IT WITH</div>
  <div style="font-size: 1.05rem">schema check on arguments · errors per tool</div>
</div>
