<script setup lang="ts">
// The Swiss cheese (Reason's model): three slices, AUTOMATED TESTS, BETA TESTER SESSIONS, PRODUCTION, each a slab drawn in perspective (a skewed rounded parallelogram with a visible edge), on a diagonal from top left to bottom right. Built on slide 8, back grey on 26 and small on 28. One component so the geometry never drifts. The component draws the slices only; pages put their labels, tags and chips in the default slot, drawn on top in the same coordinates.
// Canvas 860 wide. A slice is about 105 x 164 from its top-left corner (labels go below y 225). Spread (8, clicks 1-3): top-left corners 94,0 · 379,24 · 664,48 (centres x 145, 430, 715, the three label columns). Merged (8 click 4, 26, 28): 272,-6 · 379,22 · 486,50 (centres x 323, 430, 537). The through-holes of slices 1 and 2 sit on one line in the merged stack: 318,78 · 425,106; the problem stops on production's face at 532,134.
import { computed } from 'vue'

type Tone = 'violet' | 'navy' | 'grey' | 'dashed'
const props = withDefaults(defineProps<{
  uid: string
  show?: number // slices shown, in order (slide 8 builds 0-3); default all three
  merged?: boolean // the three slices slid together into one stack (a CSS transform transition)
  tones?: Tone[] // one per slice: violet (spoken about), navy (done), grey (the callback, default), dashed (not there yet, 28)
  arrow?: boolean // the problem: a coral arrow through the aligned holes of slices 1 and 2, stopped on production's face with a ✗ (merged only)
  ring?: number[] // slices (1-3) whose through-hole is ringed coral
  closed?: number[] // slices whose through-hole is closed: slice fill, violet ring (26)
  single?: number // one slice (1-3) alone, cropped, as a small icon: <DmCheese uid="30" :single="2" :tones="['violet','violet','violet']" style="width: 3rem" />
  view?: string // the viewBox; default the full canvas 0 0 860 400 (or the slice alone with single)
}>(), { show: 3, tones: () => ['grey', 'grey', 'grey'], ring: () => [], closed: () => [] })

// the face is drawn flat (150 x 114) and turned into perspective by this matrix: squeezed in x, its top edge rising to the right
const A = 0.62, K = -0.3, W = 150, H = 114, R = 16
const FACE = `matrix(${A} ${K} 0 1 0 ${-K * W})`
const EDGE = { x: 12, y: 5 } // the visible thickness, screen offset of the back face, along the stack
const scr = (x: number, y: number) => [A * x, K * x + y - K * W]

const SPREAD = [[94, 0], [379, 24], [664, 48]]
const MERGED = [[272, -6], [379, 22], [486, 50]]
// per slice: the through-hole [x, y, r] and the shallow holes, in face coordinates; slices 1 and 2 share the through-hole spot so the holes line up in the stack, production is solid there
const SLICES = [
  { label: 'AUTOMATED TESTS', hole: [75, 62, 19], pits: [[118, 26, 10], [30, 28, 7], [116, 90, 12], [30, 94, 6]] },
  { label: 'BETA TESTER SESSIONS', hole: [75, 62, 19], pits: [[28, 92, 11], [122, 32, 8], [40, 24, 5], [124, 92, 6]] },
  { label: 'PRODUCTION', hole: [112, 80, 17], pits: [[38, 30, 11], [30, 94, 7], [120, 30, 6], [76, 98, 5]] },
]
const rect = `M${R} 0 H${W - R} A${R} ${R} 0 0 1 ${W} ${R} V${H - R} A${R} ${R} 0 0 1 ${W - R} ${H} H${R} A${R} ${R} 0 0 1 0 ${H - R} V${R} A${R} ${R} 0 0 1 ${R} 0 Z`
const circ = (x: number, y: number, r: number) => `M${x - r} ${y} a${r} ${r} 0 1 0 ${2 * r} 0 a${r} ${r} 0 1 0 ${-2 * r} 0 Z`
const facePath = (s: typeof SLICES[number]) => rect + ' ' + circ(s.hole[0], s.hole[1], s.hole[2])

const COL: Record<Tone, { face: string; edge: string; line: string; pit: string; dash?: string }> = {
  violet: { face: '#cacdf9', edge: '#8a7eea', line: '#543edc', pit: '#a9a1f1' },
  navy: { face: '#e9edff', edge: '#080635', line: '#080635', pit: '#b4b6d6' },
  grey: { face: '#f2f2f4', edge: '#d6d5e0', line: '#c4c3d0', pit: '#dedde7' },
  dashed: { face: '#ffffff', edge: '#f2f2f4', line: '#b4b3c2', pit: '#f2f2f4', dash: '5 4' },
}

const pos = (i: number) => props.single ? [0, 0] : (props.merged ? MERGED : SPREAD)[i]
// draw from the back slice to the front one, the arrow interleaved so it passes in front of a slice until it goes through its hole
const order = computed(() => props.single ? [props.single - 1] : [2, 1, 0])
const hc = (i: number) => { const [x, y] = scr(SLICES[i].hole[0], SLICES[i].hole[1]); return [MERGED[i][0] + x, MERGED[i][1] + y] }
const P = [hc(0), hc(1), [MERGED[2][0] + scr(75, 62)[0], MERGED[2][1] + scr(75, 62)[1]]]
const D = [P[1][0] - P[0][0], P[1][1] - P[0][1]]
const START = [P[0][0] - 1.7 * D[0], P[0][1] - 1.7 * D[1]]
const END = [P[2][0] - 0.2 * D[0], P[2][1] - 0.2 * D[1]]
// the arrow segment drawn just above slice i (between it and the slice in front of it)
const seg = (i: number) => i === 2 ? [P[1], END] : i === 1 ? [P[0], P[1]] : [START, P[0]]
const viewBox = computed(() => props.view ?? (props.single ? '-3 -3 110 167' : '0 0 860 400'))
</script>

<template>
  <svg class="dg dch" :viewBox="viewBox">
    <defs>
      <marker :id="`dch-a-${uid}`" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
    </defs>
    <template v-for="i in order" :key="i">
      <g class="dch-slice" :style="{ transform: `translate(${pos(i)[0]}px, ${pos(i)[1]}px)`, opacity: single || i < show ? 1 : 0 }">
        <!-- the back face, offset: the slab's edge, and the inside wall of the through-hole -->
        <g :transform="`translate(${EDGE.x} ${EDGE.y})`">
          <path :transform="FACE" :d="facePath(SLICES[i])" fill-rule="evenodd" class="dch-ns" :style="{ fill: COL[tones[i]].edge, stroke: COL[tones[i]].line, strokeWidth: 1.4, strokeDasharray: COL[tones[i]].dash }" />
        </g>
        <!-- the front face with its through-hole cut out, and the shallow holes -->
        <path :transform="FACE" :d="facePath(SLICES[i])" fill-rule="evenodd" class="dch-ns" :style="{ fill: COL[tones[i]].face, stroke: COL[tones[i]].line, strokeWidth: 1.6, strokeDasharray: COL[tones[i]].dash }" />
        <g :transform="FACE">
          <circle v-for="(p, j) in SLICES[i].pits" :key="j" :cx="p[0]" :cy="p[1]" :r="p[2]" class="dch-ns" :style="{ fill: COL[tones[i]].pit, stroke: COL[tones[i]].line, strokeWidth: 1, strokeDasharray: COL[tones[i]].dash }" />
          <!-- the through-hole ringed (a hole the problem got through) or closed (it became a test) -->
          <circle :cx="SLICES[i].hole[0]" :cy="SLICES[i].hole[1]" :r="SLICES[i].hole[2]" class="dch-ns dch-ring"
            :style="closed.includes(i + 1) ? { fill: COL[tones[i]].face, stroke: '#543edc', strokeWidth: 2.6, opacity: 1 } : { fill: 'none', stroke: '#fc6b51', strokeWidth: 2.8, opacity: ring.includes(i + 1) ? 1 : 0 }" />
        </g>
      </g>
      <!-- the problem, in front of slice i until it reaches slice i's face -->
      <g v-if="!single" class="dch-arrow" :class="{ on: arrow && merged }">
        <path :d="`M${seg(i)[0][0]} ${seg(i)[0][1]} L${seg(i)[1][0]} ${seg(i)[1][1]}`" style="stroke:#fc6b51;stroke-width:5;fill:none;stroke-linecap:round" :marker-end="i === 2 ? `url(#dch-a-${uid})` : undefined" />
      </g>
    </template>
    <g v-if="!single" class="dch-arrow" :class="{ on: arrow && merged }">
      <text :x="P[2][0] + 4" :y="P[2][1] + 11" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#fc6b51">✗</text>
    </g>
    <slot />
  </svg>
</template>

<style scoped>
.dch-ns { vector-effect: non-scaling-stroke; transition: fill 0.4s, stroke 0.4s, opacity 0.4s; }
.dch-slice { transition: transform 0.8s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.4s; }
.dch-arrow { opacity: 0; transition: opacity 0.2s; }
.dch-arrow.on { opacity: 1; transition: opacity 0.4s 0.8s; }
</style>
