<script setup lang="ts">
// The task map for Atlas: 100 fixed dots, one per question a user could ask. Place it inside an
// <svg class="dg"> with a transform. Area: x 0..640, y 0..310 (with `bare`: x 110..630, y 0..270).
// x = how much the answer needs (one lookup -> many sources combined); y = what it's about (bands).
// Dots: 0-21 "find a paper" · 22-39 "who works on ...?" · 40-63 "compare across papers"
// (47 is the 2023-paper question) · 64-77 "summarise a project" · 78-99 scattered.
import { computed } from 'vue'
const props = withDefaults(defineProps<{
  lit?: number[] | 'test' | 'yours' | 'hurt' | 'first20'
  litColor?: string
  dots?: boolean
  labels?: boolean
  halo?: boolean
  bare?: boolean
}>(), { lit: () => [], litColor: 'var(--dm-purple)', dots: true, labels: false, halo: false, bare: false })
const DOTS: number[][] = [[182,44],[160,35],[226,43],[203,40],[137,48],[136,17],[169,59],[208,52],[170,29],[204,20],[192,54],[126,34],[187,28],[210,31],[231,14],[154,50],[241,45],[217,16],[237,33],[146,36],[165,46],[254,42],[191,210],[205,225],[169,217],[218,217],[191,222],[283,218],[237,200],[232,232],[151,210],[227,196],[231,216],[293,200],[156,196],[172,196],[246,223],[252,203],[205,200],[177,233],[545,38],[426,57],[501,33],[521,45],[565,28],[550,58],[475,52],[510,41],[413,35],[518,33],[508,56],[565,59],[430,27],[456,40],[481,43],[577,41],[439,33],[469,31],[479,17],[534,37],[536,49],[558,48],[523,15],[583,19],[399,155],[357,134],[442,125],[402,137],[384,124],[355,122],[412,127],[465,140],[327,138],[395,118],[425,148],[343,118],[373,114],[449,138],[167,165],[357,12],[298,151],[338,247],[593,78],[273,124],[222,141],[368,72],[603,124],[552,237],[242,97],[576,190],[498,172],[196,113],[302,23],[445,199],[345,51],[465,225],[269,163],[293,258],[167,131],[540,139]]
const range = (a: number, b: number) => Array.from({ length: b - a + 1 }, (_, i) => a + i)
const SETS = {
  test: [0, 9, 23, 42, 59, 68, 80, 95],          // a handful, spread out
  yours: [0, 3, 5, 12, 19, 22, 26, 30],          // the tests you'd write: one lookup, known answer
  hurt: range(40, 63),                           // where users get hurt most
  first20: [...range(40, 55), ...range(64, 67)], // the first twenty tasks
}
const litSet = computed(() => new Set(Array.isArray(props.lit) ? props.lit : SETS[props.lit]))
const litDots = computed(() => DOTS.filter((_, i) => litSet.value.has(i)))
</script>

<template>
  <g>
    <g style="stroke:var(--dm-card-border);stroke-width:1;stroke-dasharray:3 4">
      <path d="M110 90 H630 M110 180 H630" />
    </g>
    <g v-if="!bare" class="dg-note" style="font-size:12px">
      <text x="100" y="49" text-anchor="end">Papers</text>
      <text x="100" y="139" text-anchor="end">Slide decks</text>
      <text x="100" y="229" text-anchor="end">People</text>
      <text transform="translate(16 135) rotate(-90)" text-anchor="middle" class="dg-cap" style="font-size:10px;fill:var(--dm-muted)">WHAT IT'S ABOUT</text>
      <path d="M110 282 H622" class="dg-line" /><path d="M616 277 L626 282 L616 287" class="dg-line" style="fill:none" />
      <text x="110" y="302">one lookup</text>
      <text x="630" y="302" text-anchor="end">many sources combined</text>
      <text x="370" y="302" text-anchor="middle" class="dg-cap" style="font-size:10px;fill:var(--dm-muted)">HOW MUCH THE ANSWER NEEDS</text>
    </g>
    <g v-if="halo" style="fill:var(--dm-lavender);opacity:0.55">
      <circle v-for="(d, i) in litDots" :key="i" :cx="d[0]" :cy="d[1]" r="30" />
    </g>
    <g v-if="dots">
      <circle v-for="(d, i) in DOTS" :key="i" :cx="d[0]" :cy="d[1]"
        :r="litSet.has(i) ? 5.5 : 3.5"
        :style="{ fill: litSet.has(i) ? litColor : '#b9b8c9', transition: 'r 0.3s, fill 0.3s' }" />
    </g>
    <g v-if="labels" class="dg-note" style="font-size:12px;fill:var(--dm-muted)">
      <text x="190" y="80" text-anchor="middle">find a paper</text>
      <text x="505" y="80" text-anchor="middle">compare across papers</text>
      <text x="390" y="170" text-anchor="middle">summarise a project</text>
      <text x="220" y="258" text-anchor="middle">who works on …?</text>
    </g>
  </g>
</template>
