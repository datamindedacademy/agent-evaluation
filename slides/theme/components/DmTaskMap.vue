<script setup lang="ts">
// The task map of slide 41: every task users could bring the on-call agent, one dot each (100 fixed dots). One idea only: similar tasks sit close together, the position means nothing else. Four known clusters, plus one hidden cluster bottom right that nobody wrote down. Built on 41 (grow); thumb draws the dots alone, small (no slide uses it this round).
// Map area x 110-630, y 0-270; legends sit right of it from x 664. Dots: 0-21 top left (labels[0]) · 22-39 bottom left (labels[3]) · 40-63 top right (labels[2]) · 64-77 middle (labels[1]) · 78-99 scattered. The hidden cluster is centred on (540, 198).
import { computed } from 'vue'

const props = defineProps<{
  grow?: number // slide 41, 0-3: the grey map with its four clusters, + ten past incidents lit, + the hidden cluster the beta testers find, + production fills in the rest
  thumb?: 'plain' // the dots alone, small, none lit
  labels?: string[] // the four cluster labels: top left, middle, top right, bottom left
}>()
const L = computed(() => props.labels ?? ['late loads', 'access requests', 'failed jobs', 'schema changes'])

const DOTS: number[][] = [[182,44],[160,35],[226,43],[203,40],[137,48],[136,17],[169,59],[208,52],[170,29],[204,20],[192,54],[126,34],[187,28],[210,31],[231,14],[154,50],[241,45],[217,16],[237,33],[146,36],[165,46],[254,42],[191,210],[205,225],[169,217],[218,217],[191,222],[283,218],[237,200],[232,232],[151,210],[227,196],[231,216],[293,200],[156,196],[172,196],[246,223],[252,203],[205,200],[177,233],[545,38],[426,57],[501,33],[521,45],[565,28],[550,58],[475,52],[510,41],[413,35],[518,33],[508,56],[565,59],[430,27],[456,40],[481,43],[577,41],[439,33],[469,31],[479,17],[534,37],[536,49],[558,48],[523,15],[583,19],[399,155],[357,134],[442,125],[402,137],[384,124],[355,122],[412,127],[465,140],[327,138],[395,118],[425,148],[343,118],[373,114],[449,138],[167,165],[357,12],[298,151],[338,247],[612,98],[273,124],[222,141],[368,72],[603,124],[400,252],[242,97],[330,195],[300,72],[196,113],[302,23],[445,199],[345,51],[465,225],[269,163],[318,244],[167,131],[540,139]]
const UNKNOWN: number[][] = [[495,185],[505,212],[521,173],[563,173],[583,190],[575,214],[541,224],[515,220]] // the "?" cluster, hollow // the hidden cluster
const INCIDENTS = new Set([0, 9, 15, 23, 31, 41, 50, 62, 66, 73]) // 41: ten past incidents, spread over the four known clusters

const g = computed(() => props.thumb ? 0 : props.grow ?? 3)
// the newest group is violet, the groups before it navy (in the test set), the rest grey
const tone = (group: number) => group === g.value ? 'var(--dm-purple)' : group < g.value ? 'var(--dm-navy)' : '#b9b8c9'
const dotGroup = (i: number) => INCIDENTS.has(i) ? 1 : 3
const fill = (i: number) => tone(dotGroup(i))
const big = (i: number) => g.value >= 1 && dotGroup(i) <= g.value
const viewBox = computed(() => props.thumb ? '104 -6 532 282' : '70 -14 800 330')
const legend = [
  { n: 1, t: '10 PAST INCIDENTS' },
  { n: 2, t: 'BETA TESTERS' },
  { n: 3, t: 'PRODUCTION' },
]
</script>

<template>
  <svg class="dg dtm" :viewBox="viewBox">
    <!-- the hidden cluster: found by the beta testers -->
    <g v-if="g >= 2">
      <ellipse cx="540" cy="198" rx="66" ry="42" class="dtm-unk" :style="{ stroke: tone(2) }"/>
      <circle v-for="(d, i) in UNKNOWN" :key="i" :cx="d[0]" :cy="d[1]" r="7" class="dtm-dot" :style="{ fill: tone(2) }"/>
      <text x="540" y="264" class="dtm-cl dtm-new" :style="{ fill: tone(2) }">never thought of</text>
    </g>
    <circle v-for="(d, i) in DOTS" :key="i" :cx="d[0]" :cy="d[1]" :r="big(i) ? 7 : 4.5" :style="{ fill: fill(i) }" class="dtm-dot"/>
    <g v-if="!thumb" class="dtm-cl">
      <text x="190" y="80">{{ L[0] }}</text>
      <text x="390" y="178">{{ L[1] }}</text>
      <text x="496" y="80">{{ L[2] }}</text>
      <text x="220" y="262">{{ L[3] }}</text>
    </g>
    <template v-if="!thumb">
      <text x="110" y="300" class="dtm-note">one dot: a task users bring</text>
      <g v-for="l in legend" :key="l.n" v-show="g >= l.n">
        <circle cx="686" :cy="(l.n - 1) * 46 + 34" r="7" :style="{ fill: tone(l.n) }"/>
        <text x="702" :y="(l.n - 1) * 46 + 39" class="dtm-cap" :style="{ fill: l.n === g ? 'var(--dm-purple)' : 'var(--dm-navy)' }">{{ l.t }}</text>
      </g>
    </template>
  </svg>
</template>

<style>
.dg.dtm text { text-anchor: end; }
.dg.dtm .dtm-cap { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 15px; letter-spacing: 0.08em; text-anchor: start; }
.dg.dtm .dtm-cl text, .dg.dtm text.dtm-cl { font-size: 17px; fill: var(--dm-muted); text-anchor: middle; }
.dg.dtm text.dtm-new { font-weight: 700; }
.dg.dtm .dtm-note { font-size: 14px; fill: var(--dm-muted); font-style: italic; text-anchor: start; }
.dg.dtm .dtm-dot { transition: r 0.3s, fill 0.3s; }
.dg.dtm .dtm-unk { fill: none; stroke-width: 2; stroke-dasharray: 6 5; transition: stroke 0.3s; }
</style>
