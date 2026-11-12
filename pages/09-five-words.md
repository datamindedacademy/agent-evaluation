---
layout: default
outline: 9
tag: 'Can we measure it?'
clicks: 5
---

# Five words for one test

<!--
Five words for the rest of the day, and each one is a piece of this picture. They are the words Anthropic uses in its article on agent evals. You know all five already, under other names.

[click] A task is one test: an input plus what success looks like. Compare the methods in our papers from 2023 to 2025, and success means the answer includes the 2023 paper. Your word for it: a test case.

[click] A trial is one run of the whole picture on that task. Agents vary, so you run the same task several times, and each run is a trial. One run of a job.

[click] A transcript is the full record of a trial: every message, every tool call, every result. Here: the calls to search_source and query_source, what came back, and the answer. Your run log. You'll also hear it called a trace; we open one after the break.

[click] The outcome is what's left in the environment at the end. Take the acting stage from the start: the agent can end its transcript with "Done, shared with your team", and the outcome is the document's sharing list, which may be empty. Like the state of the table after the job ran, whatever the log says. It's the drop-off. Today the knowledge agent only reads, so its answer is all there is to check.

[click] A grader checks the transcript or the outcome against what success looks like. Here, a simple check: is the 2023 paper among the sources in the answer? Your assertion. A task can have several graders, one per thing you care about. Now run that one task three times.
-->

<DmSystem uid="10" grey style="max-height: 22rem">
  <g v-click><g :class="{ 'dg-dim': $clicks > 1 }">
    <rect x="0" y="60" width="200" height="76" rx="4" style="fill:none;stroke:var(--dm-purple);stroke-width:2.6"/>
    <text x="0" y="168" class="dsy-cap" style="fill:var(--dm-purple)">TASK</text>
    <text x="0" y="194" style="font-size:17px">Compare the methods in our</text>
    <text x="0" y="216" style="font-size:17px">papers, 2023 to 2025</text>
    <text x="0" y="246" style="font-size:17px;font-weight:700">Success: the 2023 paper</text>
    <text x="0" y="268" style="font-size:17px;font-weight:700">is in the answer</text>
  </g></g>
  <g v-click><g :class="{ 'dg-dim': $clicks > 2 }">
    <rect x="-16" y="-24" width="892" height="342" rx="8" style="fill:none;stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:8 6"/>
    <text x="-16" y="-36" class="dsy-cap" style="fill:var(--dm-purple)">TRIAL 1, 2, 3</text>
  </g></g>
  <g v-click><g :class="{ 'dg-dim': $clicks > 3 }">
    <path d="M350 60 C 350 8, 470 8, 470 54" style="fill:none;stroke:var(--dm-purple);stroke-width:3"/>
    <text x="560" y="4" class="dsy-cap" style="fill:var(--dm-purple)">TRANSCRIPT</text>
    <text x="560" y="26" style="font-size:15px;font-family:ui-monospace,Menlo,monospace">search_source · query_source</text>
    <text x="560" y="44" style="font-size:15px;font-family:ui-monospace,Menlo,monospace">· answer</text>
  </g></g>
  <g v-click><g :class="{ 'dg-dim': $clicks > 4 }">
    <rect x="620" y="60" width="240" height="76" rx="4" style="fill:none;stroke:var(--dm-purple);stroke-width:2.6"/>
    <rect x="620" y="156" width="168" height="26" rx="13" style="fill:var(--dm-surface)"/>
    <text x="704" y="174" text-anchor="middle" style="font-size:13px;letter-spacing:0.08em;fill:var(--dm-muted)">WHAT IF · IT ACTS</text>
    <text x="620" y="212" style="font-size:17px;fill:var(--dm-muted)">“Done, shared with your team”</text>
    <text x="620" y="240" style="font-size:17px;font-weight:700;fill:var(--dm-purple)">Sharing list: empty</text>
  </g></g>
  <g v-click>
    <rect x="280" y="340" width="300" height="50" rx="4" style="fill:#fff;stroke:var(--dm-purple);stroke-width:2.4"/>
    <text x="296" y="371" class="dsy-cap" style="fill:var(--dm-purple)">GRADER</text>
    <rect x="392" y="354" width="20" height="20" rx="3" style="fill:none;stroke:var(--dm-navy);stroke-width:2"/>
    <text x="422" y="371" style="font-size:17px">2023 paper cited?</text>
  </g>
</DmSystem>
