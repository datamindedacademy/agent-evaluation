---
layout: default
outline: 25
tag: 'Does it work?'
clicks: 2
practice: true
---

# Users find what the benchmark can't

<!--
That's the hole the benchmark left, so we added the next slice and asked them: beta tester sessions, for us sessions with employees. We run one every two weeks, and one every time we connect a new source. [speaker: confirm the cadence]

[click] Each session gave us two things. First, the tasks people actually want, counted over the first three sessions: comparing across papers, finding one measurement, finding who works on a topic, summarising a project, and questions outside our sources. Most of them are clusters on the task map from the test set part, now counted. The biggest group: comparing across papers. That's where the next sprint goes, and where new tasks for the test set come from.

[click] Second, a verdict on every answer: the question, their verdict, and the trace id of the run, in a sheet. The questions people were happy with, we keep: they become the tests that must keep passing on every change. The trace id points to the full transcript of what the agent did; we'll open one when we ask why. And one row in that sheet is where this story really starts.
-->

<svg class="dg mt-2" viewBox="0 0 860 350" style="max-height: 25rem">
  <!-- the second slice of the cheese, violet: where we are (slide 10's slice path and holes) -->
  <g transform="translate(0 4) scale(0.4)">
    <path d="M8 0 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M142 44 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" style="fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:3"/>
    <circle cx="30" cy="92" r="10" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2"/>
  </g>
  <text x="96" y="22" class="dg-cap" style="font-size:14px;font-weight:700;fill:var(--dm-purple)">BETA TESTER SESSIONS</text>
  <text x="96" y="46" style="font-size:17px">with employees</text>
  <text x="96" y="68" style="font-size:15px;fill:var(--dm-muted)">every 2 weeks, and with every new source</text>

  <!-- click 1: the tasks they want -->
  <g v-click="1">
    <line x1="0" y1="84" x2="860" y2="84" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
    <g :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s">
      <text x="0" y="118" class="dg-cap" style="font-size:14px;font-weight:700">1 · THE TASKS THEY WANT</text>
      <text x="0" y="140" style="font-size:13px;fill:var(--dm-muted)">questions per task type, first three sessions</text>
      <g v-for="(t, i) in [['Compare across papers', 150], ['Find one measurement', 112], ['Who works on …?', 71], ['Summarise a project', 33], ['Outside our sources', 22]]" :key="i">
        <text x="0" :y="180 + i * 36" style="font-size:16px">{{ t[0] }}</text>
        <rect x="196" :y="166 + i * 36" :width="t[1]" height="18" style="fill:var(--dm-purple)"/>
      </g>
    </g>
  </g>

  <!-- click 2: their verdict on every answer -->
  <g v-click="2">
    <text x="420" y="118" class="dg-cap" style="font-size:14px;font-weight:700">2 · A VERDICT ON EVERY ANSWER</text>
    <rect x="420" y="154" width="440" height="34" style="fill:var(--dm-surface)"/>
    <text x="434" y="176" class="dg-cap" style="font-size:13px;font-weight:700">QUESTION</text>
    <text x="634" y="176" class="dg-cap" style="font-size:13px;font-weight:700">VERDICT</text>
    <text x="744" y="176" class="dg-cap" style="font-size:13px;font-weight:700">TRACE ID</text>
    <g v-for="r in 2" :key="r">
      <line x1="420" :y1="188 + r * 40" x2="860" :y2="188 + r * 40" style="stroke:var(--dm-card-border);stroke-width:1.5"/>
      <rect x="434" :y="162 + r * 40" width="170" height="10" rx="5" style="fill:#e2e1ea"/>
      <rect x="634" :y="162 + r * 40" width="80" height="10" rx="5" style="fill:#e2e1ea"/>
      <rect x="744" :y="162 + r * 40" width="90" height="10" rx="5" style="fill:#e2e1ea"/>
    </g>
    <!-- the row the next slide opens: one failing verdict -->
    <rect x="420" y="272" width="440" height="40" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2.5"/>
    <rect x="434" y="287" width="170" height="10" rx="5" style="fill:#c4c3d0"/>
    <path d="M638 284 L654 300 M654 284 L638 300" style="stroke:var(--dm-coral);stroke-width:4;stroke-linecap:round"/>
    <rect x="744" y="287" width="90" height="10" rx="5" style="fill:#c4c3d0"/>
  </g>
</svg>
