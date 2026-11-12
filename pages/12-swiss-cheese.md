---
layout: default
outline: 12
tag: 'Can we measure it?'
clicks: 4
---

# You can't be perfect, but you can have Swiss cheese

<!--
Four things make an agent hard to judge, and you've met all four: only an expert can tell, many right answers, many steps, everything moves. Freezing helps with one, and only for tests. No single check handles all four. So we do what safety engineers do: Swiss cheese. Each slice has holes; stack them and a problem has to slip through all the holes at once. You already do this with data: dbt tests in CI, the finance team checking a new dashboard before go-live, and the finance user who emails that the number looks off. Anthropic draws the same picture for agents: no single layer catches every issue.

[click] The first slice: automated tests, the most held still.

[click] The second: beta tester sessions, people who know the field trying the new version before release.

[click] The third: production A/B testing, the most real: real users, real questions.

[click] Remember the question from the start: how did we find out? Not from a test: we had tests on whether it found the right documents, and none of them had her question. She told us in a session with users, a session on the new version, before it reached everyone. That's the second slice. Each slice catches different things, so let's take them one at a time.
-->

<div v-click="4" class="dm-atlas-tag" style="position: absolute; top: -2.75rem; right: 9.4rem">IN PRACTICE</div>

<div class="flex gap-3" style="margin-top: 0.6rem"><DmHard kind="expert" grey /><DmHard kind="answers" grey /><DmHard kind="steps" grey /><DmHard kind="moves" grey /></div>

<svg class="dg" viewBox="0 0 860 340" style="max-height: 21.5rem; margin-top: 0.6rem">
  <defs>
    <marker id="arr-12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#4a4868"/></marker>
  </defs>
  <!-- slices, back to front: production A/B testing, beta tester sessions, automated tests -->
  <g v-click="3">
    <path d="M182 168 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M252 242 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 z" fill-rule="evenodd" :style="$clicks === 3 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4'"/>
    <circle cx="336" cy="196" r="11" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <path d="M366 228 H392" class="dg-line-soft"/>
    <text x="402" y="234" class="dg-cap" :style="$clicks === 3 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">PRODUCTION A/B TESTING</text>
  </g>
  <g v-click="2">
    <path d="M128 98 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M262 140 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 z" fill-rule="evenodd" :style="$clicks === 2 || $clicks >= 4 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4'"/>
    <circle cx="150" cy="190" r="10" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <path d="M312 150 H392" class="dg-line-soft"/>
    <text x="402" y="156" class="dg-cap" :style="$clicks === 2 || $clicks >= 4 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">BETA TESTER SESSIONS</text>
  </g>
  <g v-click="1">
    <path d="M74 28 h176 a8 8 0 0 1 8 8 v104 a8 8 0 0 1 -8 8 h-176 a8 8 0 0 1 -8 -8 v-104 a8 8 0 0 1 8 -8 z M112 72 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0 z" fill-rule="evenodd" :style="$clicks === 1 ? 'fill:var(--dm-lilac);stroke:var(--dm-purple);stroke-width:2' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.4'"/>
    <circle cx="220" cy="56" r="9" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <circle cx="200" cy="118" r="13" style="fill:#fff;stroke:var(--dm-lilac);stroke-width:1.4"/>
    <path d="M258 72 H392" class="dg-line-soft"/>
    <text x="402" y="78" class="dg-cap" :style="$clicks === 1 ? 'font-size:17px;font-weight:700' : 'font-size:17px;fill:var(--dm-muted)'">AUTOMATED TESTS</text>
    <!-- the trade-off: held still to real use -->
    <path d="M74 310 H360" style="stroke:var(--dm-muted);stroke-width:1.5" marker-end="url(#arr-12)"/>
    <text x="74" y="334" style="font-size:15px;fill:var(--dm-muted)">held still</text>
    <text x="360" y="334" text-anchor="end" style="font-size:15px;fill:var(--dm-muted)">real use</text>
  </g>
  <!-- the complaint's path: through a hole of slice one, stopped on the solid part of slice two -->
  <g v-click="4">
    <path d="M124 72 Q150 120 196 160" style="fill:none;stroke:var(--dm-coral);stroke-width:2.5;stroke-dasharray:6 5"/>
    <circle cx="124" cy="72" r="4" style="fill:var(--dm-coral)"/>
    <path d="M184 162 H210" style="stroke:var(--dm-coral);stroke-width:4;stroke-linecap:round"/>
  </g>
  <!-- the complaint card: grey top right, then under the label of slice two, coral -->
  <g :style="{ transform: $clicks >= 4 ? 'translate(494px, 184px) scale(0.75)' : 'translate(738px, 66px)', transition: 'transform 0.7s ease' }">
    <rect x="-122" y="-24" width="244" height="48" rx="10" :style="$clicks >= 4 ? 'fill:#fff;stroke:var(--dm-coral);stroke-width:3' : 'fill:var(--dm-surface);stroke:var(--dm-lilac);stroke-width:1.5'"/>
    <text x="0" y="7" text-anchor="middle" :style="$clicks >= 4 ? 'font-size:19px;font-weight:700;fill:var(--dm-coral)' : 'font-size:19px;fill:var(--dm-muted)'">Misses the 2023 paper</text>
  </g>
</svg>
