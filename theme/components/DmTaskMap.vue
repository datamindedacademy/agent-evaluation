<script setup lang="ts">
// The task map of slide 16: every question employees could ask the knowledge agent, one dot each (100 fixed dots, illustrative). x = how much the answer needs (one lookup -> many sources combined), y = what it's about (papers, slide decks, people). Built on 16, back grey on 17, as a thumbnail on 19 and with the gate dots on 53.
// Map area x 110-630, y 0-270 (band lines at y 90 and 180); legends sit right of it from x 680. Same viewBox on 16 and 17, so the callback keeps its size; 16 stacks its source chips in the right column. Dots: 0-21 "find a paper" · 22-39 "who works on …?" · 40-63 "compare across papers" (48 is the 2023-paper question) · 64-77 "summarise a project" · 78-99 scattered.
import { computed } from 'vue'

const props = defineProps<{
  step?: number // slide 16 build, 0-4: the empty axes, + the dots and cluster labels, + the test set lit, + what the score covers, + "Which dots?"
  users?: number // slide 17, on the grey map: 1 the tests you'd write lit with halos, 2 they go grey again and what users need appears (and the 2023-paper question), 3 what users need dims and the user-sessions chip appears, 4 the three other sources
  thumb?: 'plain' | 'first20' | 'gate' // the dots alone, small: 17 (none lit), 18 (the first 20 tasks, violet) and 52 (the gate, navy)
}>()

const DOTS: number[][] = [[182,44],[160,35],[226,43],[203,40],[137,48],[136,17],[169,59],[208,52],[170,29],[204,20],[192,54],[126,34],[187,28],[210,31],[231,14],[154,50],[241,45],[217,16],[237,33],[146,36],[165,46],[254,42],[191,210],[205,225],[169,217],[218,217],[191,222],[283,218],[237,200],[232,232],[151,210],[227,196],[231,216],[293,200],[156,196],[172,196],[246,223],[252,203],[205,200],[177,233],[545,38],[426,57],[501,33],[521,45],[565,28],[550,58],[475,52],[510,41],[413,35],[518,33],[508,56],[565,59],[430,27],[456,40],[481,43],[577,41],[439,33],[469,31],[479,17],[534,37],[536,49],[558,48],[523,15],[583,19],[399,155],[357,134],[442,125],[402,137],[384,124],[355,122],[412,127],[465,140],[327,138],[395,118],[425,148],[343,118],[373,114],[449,138],[167,165],[357,12],[298,151],[338,247],[593,78],[273,124],[222,141],[368,72],[603,124],[552,237],[242,97],[576,190],[498,172],[196,113],[302,23],[445,199],[345,51],[465,225],[269,163],[293,258],[167,131],[540,139]]
const range = (a: number, b: number) => Array.from({ length: b - a + 1 }, (_, i) => a + i)
const SETS: Record<string, number[]> = {
  plain: [],
  test: [0, 9, 23, 42, 59, 68, 80, 95], // 15: a handful, spread out
  yours: [0, 3, 5, 12, 19, 22, 26, 30], // 16: the tests you'd write, one lookup, a known answer
  first20: [...range(40, 55), ...range(64, 67)], // 18: the first twenty tasks, where the failures crowd
  gate: [...range(0, 13), ...range(22, 33), ...range(64, 73), ...range(40, 44)], // 52: the 41 questions users were happy with
}

const s = computed(() => props.step ?? 9)
const u = computed(() => props.users ?? 0)
const lit = computed(() => new Set(props.thumb ? SETS[props.thumb] : s.value === 9 ? (u.value === 1 ? SETS.yours : []) : s.value >= 2 ? SETS.test : []))
const litColor = computed(() => props.thumb === 'gate' ? 'var(--dm-navy)' : 'var(--dm-purple)')
const halo = computed(() => !props.thumb && (s.value === 9 ? u.value === 1 : s.value >= 3))
const viewBox = computed(() => props.thumb ? '104 -6 532 282' : '-40 -34 900 380')
</script>

<template>
  <svg class="dg dtm" :viewBox="viewBox">
    <path d="M110 90 H630 M110 180 H630" class="dtm-band"/>
    <g v-if="!thumb">
      <text x="100" y="51" class="dtm-axis">Papers</text>
      <text x="100" y="141" class="dtm-axis">Slide decks</text>
      <text x="100" y="231" class="dtm-axis">People</text>
      <text transform="translate(-22 135) rotate(-90)" class="dtm-cap dtm-axcap" style="text-anchor: middle">WHAT IT'S ABOUT</text>
      <path d="M110 282 H622" class="dg-line" style="stroke-width: 1.6"/><path d="M614 276 L626 282 L614 288" class="dg-line" style="stroke-width: 1.6"/>
      <text x="110" y="306" class="dtm-axis" style="text-anchor: start">one lookup</text>
      <text x="630" y="306" class="dtm-axis">many sources combined</text>
      <text x="370" y="332" class="dtm-cap dtm-axcap" style="text-anchor: middle">HOW MUCH THE ANSWER NEEDS</text>
    </g>

    <g v-if="halo"><circle v-for="i in lit" :key="i" :cx="DOTS[i][0]" :cy="DOTS[i][1]" r="30" class="dtm-halo"/></g>
    <g v-if="s >= 1">
      <circle v-for="(d, i) in DOTS" :key="i" :cx="d[0]" :cy="d[1]" :r="lit.has(i) ? 7 : 4.5" :style="{ fill: lit.has(i) ? litColor : '#b9b8c9' }" class="dtm-dot"/>
    </g>
    <g v-if="s >= 1 && !thumb" class="dtm-cl">
      <text x="190" y="80">find a paper</text>
      <text x="496" y="80">compare across papers</text>
      <text x="390" y="171">summarise a project</text>
      <text x="220" y="262">who works on …?</text>
    </g>
    <text v-if="s >= 1 && !thumb" x="110" y="332" class="dtm-note">illustrative</text>

    <!-- slide 16: the legends -->
    <template v-if="step !== undefined">
      <g v-if="s >= 2" :class="{ 'dg-dim': s >= 4 }">
        <circle cx="686" cy="34" r="7" style="fill: var(--dm-purple)"/>
        <text x="702" y="39" class="dtm-cap">YOUR TEST SET</text>
        <text x="680" y="68" class="dtm-leg">each dot a task:</text>
        <text x="680" y="92" class="dtm-leg dtm-mut">a question + what's right</text>
      </g>
      <g v-if="s >= 3" :class="{ 'dg-dim': s >= 4 }">
        <circle cx="686" cy="150" r="13" class="dtm-halo"/>
        <text x="708" y="146" class="dtm-leg" style="fill: var(--dm-purple)">what your</text>
        <text x="708" y="168" class="dtm-leg" style="fill: var(--dm-purple)">score covers</text>
        <rect x="672" y="194" width="188" height="76" rx="8" class="dtm-chip"/>
        <text x="686" y="216" class="dtm-cap dtm-axcap">1936 POLL</text>
        <text x="686" y="239" class="dtm-leg" style="font-size: 16px">10 million ballots</text>
        <text x="686" y="260" class="dtm-leg" style="font-size: 16px">→ wrong winner</text>
      </g>
      <text v-if="s >= 4" x="680" y="318" class="dtm-big">Which dots?</text>
    </template>

    <!-- slide 17: where you test, where users ask -->
    <template v-if="users">
      <g :class="{ 'dg-dim': users >= 2 }">
        <circle cx="686" cy="34" r="7" :style="{ fill: users >= 2 ? '#b9b8c9' : 'var(--dm-purple)' }"/>
        <text x="702" y="39" class="dtm-cap">YOUR TESTS</text>
        <text x="680" y="66" class="dtm-leg dtm-mut">where you know</text>
        <text x="680" y="88" class="dtm-leg dtm-mut">the answer</text>
      </g>
      <g v-if="users >= 2">
        <g :class="{ 'dg-dim': users >= 3 }">
          <ellipse cx="497" cy="36" rx="114" ry="30" class="dtm-need"/>
          <ellipse cx="690" cy="130" rx="12" ry="8" class="dtm-need"/>
          <text x="712" y="135" class="dtm-cap">WHAT USERS NEED</text>
        </g>
        <circle cx="510" cy="41" r="11" class="dtm-ring"/>
        <text x="510" y="-12" class="dtm-cl" style="fill: var(--dm-coral)">the 2023-paper question</text>
      </g>
      <g v-if="users >= 3">
        <rect x="664" y="150" width="196" height="52" rx="8" class="dtm-chip" style="stroke: var(--dm-purple); stroke-width: 2"/>
        <text x="676" y="171" class="dtm-leg" style="font-size: 15px; font-weight: 700">Beta tester sessions</text>
        <text x="676" y="192" class="dtm-leg" style="font-size: 14px; fill: var(--dm-coral)">✗ Misses the 2023 paper</text>
      </g>
      <g v-if="users >= 4" class="dtm-src">
        <rect x="664" y="210" width="196" height="30" rx="8" class="dtm-chip"/>
        <text x="676" y="230" class="dtm-leg">Production transcripts</text>
        <rect x="664" y="248" width="196" height="30" rx="8" class="dtm-chip"/>
        <text x="676" y="268" class="dtm-leg">Bugs, release checks</text>
        <rect x="664" y="286" width="196" height="30" rx="8" class="dtm-chip"/>
        <text x="676" y="306" class="dtm-leg">Generated questions</text>
      </g>
    </template>
  </svg>
</template>

<style>
.dg.dtm text { text-anchor: end; }
.dg.dtm .dtm-band { stroke: var(--dm-card-border); stroke-width: 1.4; stroke-dasharray: 4 5; fill: none; }
.dg.dtm .dtm-axis { font-size: 17px; fill: var(--dm-muted); }
.dg.dtm .dtm-cap { font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; fill: var(--dm-purple); text-anchor: start; }
.dg.dtm .dtm-cl text, .dg.dtm text.dtm-cl { font-size: 16px; fill: var(--dm-muted); text-anchor: middle; }
.dg.dtm .dtm-axcap { fill: var(--dm-muted); }
.dg.dtm .dtm-note { font-size: 14px; fill: var(--dm-muted); font-style: italic; text-anchor: start; }
.dg.dtm .dtm-src text { font-size: 15px; font-weight: 700; }
.dg.dtm .dtm-chip { fill: var(--dm-surface); stroke: none; }
.dg.dtm .dtm-dot { transition: r 0.3s, fill 0.3s; }
.dg.dtm .dtm-halo { fill: var(--dm-lilac); opacity: 0.55; }
.dg.dtm .dtm-leg { font-size: 17px; text-anchor: start; }
.dg.dtm .dtm-mut { fill: var(--dm-muted); }
.dg.dtm .dtm-big { font-size: 30px; font-weight: 700; fill: var(--dm-purple); text-anchor: start; }
.dg.dtm .dtm-need { fill: none; stroke: var(--dm-purple); stroke-width: 2.4; }
.dg.dtm .dtm-ring { fill: none; stroke: var(--dm-coral); stroke-width: 3; }
</style>
