---
layout: default
outline: 30
tag: 'Does it work?'
practice: true
clicks: 2
---

# Users find what the benchmark can't

<!--
That's the hole the benchmark left, so we added the next slice: beta tester sessions with employees. We run one every two weeks, and one every time we connect a new source. [speaker: confirm the cadence]

[click] Each session gave us two things. First, the tasks people actually want, counted over the first three sessions: comparing across papers, finding one measurement, who works on a topic, summarising a project, and questions outside our sources. The biggest group: comparing across papers.

[click] Second, a verdict on every answer: the question, their verdict, and the trace id of the run, in a sheet. The questions people were happy with, we keep: they become the gate. One of the rows is the one we read next.
-->

<svg class="dg mt-1" viewBox="0 0 860 330" style="max-height: 25rem">
  <!-- the second slice of the cheese, violet: where we are (DmCheese, slice 2 alone) -->
  <foreignObject x="0" y="0" width="84" height="72"><DmCheese uid="30" :single="2" :tones="['violet','violet','violet']" style="width: 100%; height: 100%" /></foreignObject>
  <text x="96" y="22" class="dg-cap" style="font-size:14px;font-weight:700;fill:var(--dm-purple)">BETA TESTER SESSIONS</text>
  <text x="96" y="46" style="font-size:17px">with employees</text>
  <text x="96" y="68" style="font-size:15px;fill:var(--dm-muted)">every 2 weeks, and with every new source</text>

  <!-- click 1: the tasks they want; dims at click 2 -->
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

  <!-- click 2: their verdict on every answer; her row lit -->
  <g v-click="2">
    <g>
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
    </g>
    <!-- her row: one failing verdict -->
    <g>
      <rect x="420" y="272" width="440" height="40" style="fill:var(--dm-authentic);stroke:var(--dm-purple);stroke-width:2.5"/>
      <rect x="434" y="287" width="170" height="10" rx="5" style="fill:#c4c3d0"/>
      <path d="M638 284 L654 300 M654 284 L638 300" style="stroke:var(--dm-coral);stroke-width:4;stroke-linecap:round"/>
      <rect x="744" y="287" width="90" height="10" rx="5" style="fill:#c4c3d0"/>
    </g>
  </g>

</svg>
