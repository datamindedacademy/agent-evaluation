---
layout: default
outline: 36
tag: The typical mistakes, in traces
---

# A trace is the <span class="dm-accent">flight recorder</span> of one run

<!--
Remember the loop in our picture, and the 95%: to see where a run broke, you need its path. That path is the transcript, and recorded step by step, with timings, it's called a trace. Think of the black box in a plane: it doesn't stop the crash, it tells you what happened.

[click] A trace is that for one agent run, from the question to the answer.

[click] It is built from spans. A span is one step with a start, an end and a label: one model call, one tool call, one search.

[click] Spans nest, like folders in folders, so a trace is a tree.

[click] The top span is the whole run, and everything the agent did hangs underneath it, in order.
-->

<svg class="dg mt-2" viewBox="0 0 860 330" style="max-height: 22rem">
  <g v-click>
    <g class="dg-group"><rect x="60" y="10" width="520" height="312" rx="6"/></g>
    <text x="78" y="34" class="dg-cap">RUN</text>
    <text x="120" y="34" class="dg-note">1 question → 1 answer</text>
  </g>
  <g v-click class="dg-node">
    <rect x="80" y="52" width="340" height="40" rx="3"/>
    <text x="96" y="77" style="font-size:14px">span: one step (start, end, label)</text>
  </g>
  <g v-click>
    <path d="M100 92 V274 M100 130 H130 M100 178 H130 M100 274 H130 M150 196 V226 H170" class="dg-line"/>
    <g class="dg-node">
      <rect x="130" y="112" width="300" height="36" rx="3"/>
      <text x="146" y="135" style="font-size:14px">span</text>
      <rect x="130" y="160" width="300" height="36" rx="3"/>
      <text x="146" y="183" style="font-size:14px">span</text>
      <rect x="170" y="208" width="260" height="36" rx="3"/>
      <text x="186" y="231" style="font-size:14px">span</text>
      <rect x="130" y="256" width="300" height="36" rx="3"/>
      <text x="146" y="279" style="font-size:14px">span</text>
    </g>
    <text x="418" y="135" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">one model call</text>
    <text x="418" y="183" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">one tool call</text>
    <text x="418" y="279" text-anchor="end" style="font-size:14px;fill:var(--dm-muted)">one search</text>
  </g>
  <g v-click>
    <path d="M460 52 H476 V292 H460" class="dg-line"/>
    <text x="620" y="160" class="dg-cap" style="font-size:12px">TRACE</text>
    <text x="620" y="186" style="font-size:18px;font-weight:700">trace = the whole tree</text>
    <path d="M476 172 H600" class="dg-line-soft"/>
  </g>
</svg>
