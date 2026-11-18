<script setup lang="ts">
// The task map of slide 10: every input users could send an agent, one dot each (100 fixed dots, illustrative). No axes: similar inputs sit close together, the position means nothing else. Plus one grey cluster of hollow dots with a "?": the inputs nobody wrote down. Built on 10, back grey on 11, as a thumbnail elsewhere.
// Map area x 110-630, y 0-270 (viewBox top -14 so the caption row clears the page number); legends sit right of it from x 664. Same viewBox on 10 and 11, so the callback keeps its size. Dots: 0-21 top left (labels[0]) · 22-39 bottom left (labels[3]) · 40-63 top right (labels[2]) · 64-77 middle (labels[1]) · 78-99 scattered. The "?" cluster is centred on (540, 195).
import { computed } from 'vue'

const props = defineProps<{
  step?: number // slide 10 build, 0-5: the dots, + the cluster labels, + the "?" cluster and the tasks tag, + the test set lit (aim: a few per cluster), + what the score covers, + the 1936 poll
  users?: number // slide 11, on the grey map: 1 the tests you'd write lit with halos, 2 they stay large but go darker grey, no halos, and what users need is outlined (compare several and the "?" cluster), 3 beta tester sessions (violet border), 4 production transcripts, 5 bug reports, 6 those dim and "Start with 20" lands under them
  thumb?: 'plain' | 'first20' | 'gate' // the dots alone, small: none lit, the first 20 tasks (violet), the gate (navy)
  labels?: string[] // the four cluster labels: top left, middle, top right, bottom left
}>()
const L = computed(() => props.labels ?? ['look one thing up', 'summarise', 'compare several', 'change something'])

const DOTS: number[][] = [[182,44],[160,35],[226,43],[203,40],[137,48],[136,17],[169,59],[208,52],[170,29],[204,20],[192,54],[126,34],[187,28],[210,31],[231,14],[154,50],[241,45],[217,16],[237,33],[146,36],[165,46],[254,42],[191,210],[205,225],[169,217],[218,217],[191,222],[283,218],[237,200],[232,232],[151,210],[227,196],[231,216],[293,200],[156,196],[172,196],[246,223],[252,203],[205,200],[177,233],[545,38],[426,57],[501,33],[521,45],[565,28],[550,58],[475,52],[510,41],[413,35],[518,33],[508,56],[565,59],[430,27],[456,40],[481,43],[577,41],[439,33],[469,31],[479,17],[534,37],[536,49],[558,48],[523,15],[583,19],[399,155],[357,134],[442,125],[402,137],[384,124],[355,122],[412,127],[465,140],[327,138],[395,118],[425,148],[343,118],[373,114],[449,138],[167,165],[357,12],[298,151],[338,247],[612,98],[273,124],[222,141],[368,72],[603,124],[400,252],[242,97],[330,195],[300,72],[196,113],[302,23],[445,199],[345,51],[465,225],[269,163],[318,244],[167,131],[540,139]]
const UNKNOWN: number[][] = [[495,185],[505,212],[521,173],[563,173],[583,190],[575,214],[541,224],[515,220]] // the "?" cluster, hollow
const range = (a: number, b: number) => Array.from({ length: b - a + 1 }, (_, i) => a + i)
const SETS: Record<string, number[]> = {
  plain: [],
  test: [0, 11, 23, 30, 48, 55, 73, 72], // 13: two per cluster you can see, none in the "?"; halos clear each other and the labels
  yours: [2, 4, 5, 6, 8, 9, 14, 21], // 11: the tests you'd write, all in "look one thing up"
  first20: [...range(40, 55), ...range(64, 67)], // 15: the first twenty tasks, where the failures crowd
  gate: [...range(0, 13), ...range(22, 33), ...range(64, 73), ...range(40, 44)], // 33: the 41 questions users were happy with
}

const s = computed(() => props.step ?? 9)
const u = computed(() => props.users ?? 0)
const lit = computed(() => new Set(props.thumb ? SETS[props.thumb] : s.value === 9 ? (u.value >= 1 ? SETS.yours : []) : s.value >= 3 ? SETS.test : []))
const litColor = computed(() => props.thumb === 'gate' ? 'var(--dm-navy)' : u.value >= 2 ? '#8d8ca3' : 'var(--dm-purple)')
const halo = computed(() => !props.thumb && (s.value === 9 ? u.value === 1 : s.value >= 4))
const viewBox = computed(() => props.thumb ? '104 -6 532 282' : '70 -14 800 360')
</script>

<template>
  <svg class="dg dtm" :viewBox="viewBox">
    <g v-if="halo" style="opacity: 0.55"><circle v-for="i in lit" :key="i" :cx="DOTS[i][0]" :cy="DOTS[i][1]" r="24" class="dtm-halo"/></g>
    <g>
      <circle v-for="(d, i) in DOTS" :key="i" :cx="d[0]" :cy="d[1]" :r="lit.has(i) ? 7 : 4.5" :style="{ fill: lit.has(i) ? litColor : '#b9b8c9' }" class="dtm-dot"/>
    </g>
    <g v-if="s >= 1 && !thumb" class="dtm-cl">
      <text x="190" y="80">{{ L[0] }}</text>
      <text x="390" y="178">{{ L[1] }}</text>
      <text x="496" y="80">{{ L[2] }}</text>
      <text x="220" y="262">{{ L[3] }}</text>
    </g>
    <text v-if="!thumb" x="110" y="300" class="dtm-note">illustrative</text>

    <!-- the questions nobody wrote down -->
    <g v-if="s >= 2">
      <ellipse cx="540" cy="198" rx="62" ry="38" class="dtm-unk"/>
      <circle v-for="(d, i) in UNKNOWN" :key="i" :cx="d[0]" :cy="d[1]" r="4.5" class="dtm-hollow"/>
      <text x="540" y="210" class="dtm-q">?</text>
    </g>

    <!-- slide 10: the tag and the legends -->
    <template v-if="step !== undefined">
      <foreignObject v-if="s >= 2" x="420" y="242" width="240" height="34">
        <div style="display: flex; justify-content: center"><DmHard kind="tasks" grey /></div>
      </foreignObject>
      <g v-if="s >= 3">
        <circle cx="686" cy="34" r="7" style="fill: var(--dm-purple)"/>
        <text x="702" y="39" class="dtm-cap">YOUR TEST SET</text>
        <text x="680" y="68" class="dtm-leg dtm-mut">aim: a few per cluster</text>
      </g>
      <g v-if="s >= 4">
        <circle cx="686" cy="122" r="13" class="dtm-halo" style="opacity: 0.55"/>
        <text x="708" y="118" class="dtm-leg dtm-mut">what your</text>
        <text x="708" y="140" class="dtm-leg dtm-mut">score covers</text>
      </g>
      <g v-if="s >= 5">
        <rect x="672" y="180" width="188" height="76" rx="8" class="dtm-chip"/>
        <text x="686" y="202" class="dtm-cap dtm-axcap">1936 POLL</text>
        <text x="686" y="225" class="dtm-leg" style="font-size: 16px">10 million ballots</text>
        <text x="686" y="246" class="dtm-leg" style="font-size: 16px">→ wrong winner</text>
      </g>
    </template>

    <!-- slide 11: where you test, where users ask, where to start -->
    <template v-if="users">
      <g :class="{ 'dg-dim': users >= 2 }">
        <circle cx="686" cy="34" r="7" :style="{ fill: users >= 2 ? '#8d8ca3' : 'var(--dm-purple)' }"/>
        <text x="702" y="39" class="dtm-cap">YOUR TESTS</text>
        <text x="680" y="66" class="dtm-leg dtm-mut">where you know</text>
        <text x="680" y="88" class="dtm-leg dtm-mut">the reference</text>
      </g>
      <g v-if="users >= 2" :class="{ 'dg-dim': users >= 3 }">
        <ellipse cx="503" cy="51" rx="128" ry="50" class="dtm-need"/>
        <ellipse cx="540" cy="198" rx="74" ry="48" class="dtm-need"/>
        <ellipse cx="690" cy="122" rx="12" ry="8" class="dtm-need"/>
        <text x="712" y="127" class="dtm-cap">WHAT USERS NEED</text>
      </g>
      <g v-if="users >= 3" :class="{ 'dg-dim': users >= 6 }">
        <rect x="664" y="148" width="196" height="50" rx="8" class="dtm-chip" style="stroke: var(--dm-purple); stroke-width: 2"/>
        <text x="676" y="168" class="dtm-leg" style="font-size: 15px; font-weight: 700">Beta tester sessions</text>
        <text x="676" y="189" class="dtm-leg dtm-mut" style="font-size: 14px">the second slice</text>
      </g>
      <g v-if="users >= 4" class="dtm-src" :class="{ 'dg-dim': users >= 6 }">
        <rect x="664" y="204" width="196" height="30" rx="8" class="dtm-chip"/>
        <text x="676" y="224" class="dtm-leg">Production transcripts</text>
      </g>
      <g v-if="users >= 5" class="dtm-src" :class="{ 'dg-dim': users >= 6 }">
        <rect x="664" y="240" width="196" height="30" rx="8" class="dtm-chip"/>
        <text x="676" y="260" class="dtm-leg">Bug reports</text>
      </g>
      <g v-if="users >= 6">
        <rect x="664" y="278" width="200" height="48" rx="8" style="fill: var(--dm-purple)"/>
        <text x="676" y="298" class="dtm-leg" style="font-size: 15px; font-weight: 700; fill: #fff">Start with 20</text>
        <text x="676" y="317" class="dtm-leg" style="font-size: 13.5px; fill: #fff">from real failures · this week</text>
      </g>
    </template>
  </svg>
</template>

<style>
.dg.dtm text { text-anchor: end; }
.dg.dtm .dtm-cap { font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; fill: var(--dm-purple); text-anchor: start; }
.dg.dtm .dtm-cl text, .dg.dtm text.dtm-cl { font-size: 16px; fill: var(--dm-muted); text-anchor: middle; }
.dg.dtm .dtm-axcap { fill: var(--dm-muted); }
.dg.dtm .dtm-note { font-size: 14px; fill: var(--dm-muted); font-style: italic; text-anchor: start; }
.dg.dtm .dtm-src text { font-size: 15px; font-weight: 700; }
.dg.dtm .dtm-chip { fill: var(--dm-surface); stroke: none; }
.dg.dtm .dtm-dot { transition: r 0.3s, fill 0.3s; }
.dg.dtm .dtm-halo { fill: var(--dm-lilac); }
.dg.dtm .dtm-leg { font-size: 17px; text-anchor: start; }
.dg.dtm .dtm-mut { fill: var(--dm-muted); }
.dg.dtm .dtm-need { fill: none; stroke: var(--dm-purple); stroke-width: 2.4; }
.dg.dtm .dtm-unk { fill: none; stroke: #b9b8c9; stroke-width: 1.6; stroke-dasharray: 5 5; }
.dg.dtm .dtm-hollow { fill: #fff; stroke: #b9b8c9; stroke-width: 1.6; }
.dg.dtm .dtm-q { font-size: 34px; font-weight: 700; fill: #b9b8c9; text-anchor: middle; }
</style>
