---
layout: default
outline: 37
tag: The typical mistakes, in traces
clicks: 5
---

# Meet <span class="dm-accent">Phoenix</span>: what happened?

<!--
You know what a trace is. Phoenix is the tool that collects them. It's made by Arize, it's free to self-host, and it's the one we use with Atlas. Think of the receptionist who logs every visitor at the door: you do your work as usual, and the log is there afterwards when someone asks "who came in, and when?".

[click] First, your agent runs exactly as before.

[click] Then you add instrumentation: a library that wraps your model calls and tool calls and emits one span for each. For the common frameworks it's one line, register with auto-instrument on, and no change to your agent code. You do need the instrumentation package for your framework installed, for example openinference-instrumentation-openai. The project name is just an example.

[click] The spans travel to Phoenix over OpenTelemetry, a standard way to ship traces, so Phoenix doesn't care which framework or model you use. Phoenix stores them as traces.

[click] Then you open the screen and click through: the tree of spans, what went in and out of each, the cost and the time.

[click] So use Phoenix to understand a failure, step by step. It doesn't run your agent and it doesn't decide pass or fail. One licence note: Arize calls Phoenix open source, but the Elastic License 2.0 is a source-available licence. You can run it yourself for free; what you can't do is offer it to others as a hosted service.
-->

<div class="flex items-center gap-4 mt-2">
  <img src="/tools/phoenix.svg" alt="Phoenix" style="height: 2.4rem" />
  <div>
    <div class="text-lg">Collects your agent's traces and lets you click through them.</div>
    <div class="text-sm" style="color: var(--dm-muted)">Arize AI · Elastic License 2.0 · free to self-host</div>
  </div>
</div>

<div class="mt-5 mb-1 font-bold text-sm" style="color: var(--dm-muted); letter-spacing: 0.08em">HOW IT WORKS</div>

<svg class="dg" viewBox="0 0 860 250">
  <defs>
    <marker id="arr-n5p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-node"><rect x="0" y="10" width="182" height="76" rx="3"/></g>
    <text x="14" y="34" class="dg-cap">YOUR AGENT</text>
    <text x="14" y="62" style="font-size:16px;font-weight:700">Runs as before</text>
  </g>
  <g v-click>
    <path d="M182 48 H222" class="dg-line" marker-end="url(#arr-n5p)"/>
    <g class="dg-node"><rect x="226" y="10" width="182" height="76" rx="3"/></g>
    <text x="240" y="34" class="dg-cap">INSTRUMENTATION</text>
    <text x="240" y="62" style="font-size:16px;font-weight:700">One span per step</text>
    <g class="dg-ghost"><rect x="0" y="116" width="560" height="64" rx="3"/></g>
    <text x="16" y="142" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">from phoenix.otel import register</text>
    <text x="16" y="164" style="font-family:ui-monospace,Menlo,monospace;font-size:14px">register(project_name="my-agent", auto_instrument=True)</text>
    <text x="570" y="164" class="dg-note">my-agent: an example name</text>
    <path d="M317 86 V116" class="dg-line-soft"/>
  </g>
  <g v-click>
    <path d="M408 48 H448" class="dg-line" marker-end="url(#arr-n5p)"/>
    <g class="dg-node"><rect x="452" y="10" width="182" height="76" rx="3"/></g>
    <text x="466" y="34" class="dg-cap">PHOENIX</text>
    <text x="466" y="62" style="font-size:16px;font-weight:700">Stores the traces</text>
    <text x="466" y="78" class="dg-note">sent over OpenTelemetry</text>
  </g>
  <g v-click>
    <path d="M634 48 H674" class="dg-line" marker-end="url(#arr-n5p)"/>
    <g class="dg-node"><rect x="678" y="10" width="182" height="76" rx="3"/></g>
    <text x="692" y="34" class="dg-cap">THE SCREEN</text>
    <text x="692" y="62" style="font-size:16px;font-weight:700">Click through them</text>
    <text x="692" y="78" class="dg-note">tree · in/out · cost · time</text>
  </g>
</svg>

<div v-click class="mt-4 text-center text-xl font-bold" style="color: var(--dm-purple)">Use it to: understand a failure, step by step</div>
