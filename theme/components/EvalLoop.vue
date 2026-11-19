<script setup lang="ts">
// The loop of the deck: a closed clockwise track with four stations (Does it work? · Why? · Fix it · Better or worse?), "Your agent" as the hub, and an on-ramp just before "Does it work?". Asked as four questions on slide 4, answered on slide 42. Same visual grammar as DmAnchor. All texts live here so the slides cannot drift.
import { computed } from 'vue'

type K = 'broken' | 'why' | 'fix' | 'better'
const props = defineProps<{
  uid: string
  step?: number // build, 0-5: the hub, + Does it work?, + Why?, + Fix it, + Better or worse? (the track closes), + the on-ramp
  rampFirst?: boolean // slide 5: the on-ramp at step 1, the stations at 2-5 (the track closes on 5); the #ramp slot shows with it
  rampStart?: boolean // slide 4: the on-ramp "Something broke / We want more" shown from step 0, the stations at 1-4
  current?: K // the lit station; the ones before it are ticked, the ones after it muted
  part?: 'test' | 'grader' // with current="broken", compact: the part named under the question (the grader implies the test set ticked)
  next?: K | 'grader' // remember slides: the station marked NEXT, the ones before it ticked; 'grader': Does it work? lit, the test set ticked, the grader NEXT
  done?: number // stations ticked in order (4: all, the closing arc navy too, slide 54)
  fix?: string // a short line under Fix it
  team?: boolean // retired: the hub always reads "Your agent" (kept so old pages don't break)
  filled?: number // slide 39: stations answered in order (0-4), the newest lit with its answer in violet, the earlier ones ticked with theirs in navy
  again?: boolean // the on-ramp lit ("Go round again"), Does it work? lit again, earlier ticks and answers fade to grey (39)
  compact?: boolean // the track only, cropped, with the lit or next question (or the hub) in the middle: the corner of goal and remember slides
  grey?: boolean // the callback: labels and hub in grey (55); with compact, the whole loop grey (16)
  ground?: boolean // compact, slide 4: two violet blocks under the track, test set and grader, the ground every station stands on; the hub grey
  base?: 'test' | 'grader' // with ground: only that block violet, the other grey (9: test set, 13: grader)
}>()

const keys: K[] = ['broken', 'why', 'fix', 'better']
const stations = [
  { k: 'broken', x: 350, y: 120, t: 'Does it work?', icon: 'i-ph-list-checks-bold' },
  { k: 'why', x: 650, y: 120, t: 'Why?', icon: 'i-ph-tree-structure-bold' },
  { k: 'fix', x: 650, y: 340, t: 'Fix it', icon: 'i-ph-wrench-bold' },
  { k: 'better', x: 350, y: 340, t: 'Better or worse?', icon: 'i-ph-scales-bold' },
] as const

type St = 'neutral' | 'lit' | 'next' | 'ticked' | 'muted'
const build = computed(() => props.step !== undefined)
const s = computed(() => props.step ?? 9)
// the station build: with rampFirst the stations come one step later
const sSt = computed(() => props.rampFirst ? s.value - 1 : s.value)
const curI = computed(() => props.next === 'grader' ? 0 : keys.indexOf(props.current as K))
const nextI = computed(() => keys.indexOf(props.next as K))
const passed = computed(() => props.done ?? props.filled ?? Math.max(curI.value, nextI.value, 0))
const st = computed<St[]>(() => keys.map((_, i) => {
  // the build: the newest station lit
  if (build.value) return i === sSt.value - 1 ? 'lit' : 'neutral'
  if (props.again && i === 0) return 'lit'
  // slide 39: the newest answered station lit, the earlier ones ticked, the rest open
  if (filledMode.value) return i < passed.value - 1 || (props.again && i < passed.value) ? 'ticked' : i === passed.value - 1 ? 'lit' : 'neutral'
  if (i < passed.value) return 'ticked'
  if (i === curI.value) return 'lit'
  if (i === nextI.value) return 'next'
  return curI.value >= 0 || nextI.value >= 0 ? 'muted' : 'neutral'
}))
// the segment after a passed station is walked (navy), up to the lit or next station; with filled, only up to the last ticked one; the closing one (Better or worse? to Does it work?) only when all four are done
const reach = computed(() => props.filled !== undefined ? passed.value - 1 : passed.value)
const walked = computed(() => [0, 1, 2, 3].map(i => !build.value && !props.again && i < reach.value && (i < 3 || (props.done ?? 0) >= 4)))
const segShown = computed(() => [sSt.value >= 2, sSt.value >= 3, sSt.value >= 4, sSt.value >= 4])
const segs = ['M350 120 H650', 'M650 120 H740 A110 110 0 0 1 740 340 H650', 'M650 340 H350', 'M350 340 H260 A110 110 0 0 1 260 120 H350']
const chev = ['M488 108 L502 120 L488 132', 'M838 218 L850 232 L862 218', 'M512 328 L498 340 L512 352', 'M138 242 L150 228 L162 242']

const ramp = computed(() => !props.compact && (build.value ? s.value >= (props.rampStart ? 0 : props.rampFirst ? 1 : 5) : !!props.again))
const filledMode = computed(() => props.filled !== undefined)
const fixText = computed(() => props.fix ?? '')

// compact: what the middle of the loop shows
const focusI = computed(() => st.value.findIndex(x => x === 'lit' || x === 'next'))
const focus = computed(() => focusI.value >= 0 ? stations[focusI.value] : undefined)
const focusNext = computed(() => focusI.value >= 0 && st.value[focusI.value] === 'next')
const parts = computed(() => {
  if (focus.value?.k !== 'broken' || !(props.part || props.next === 'grader')) return []
  const p = [
    { t: props.part === 'test' ? 'test set' : '✓ test set', s: props.part === 'test' ? 'lit' : 'ticked' },
    { t: props.next === 'grader' ? 'NEXT: grader' : 'grader', s: props.part === 'grader' ? 'lit' : props.next === 'grader' ? 'next' : 'neutral' },
  ]
  const w = p.map(c => c.t.length * 15.5 + 36)
  const x0 = 500 - (w[0] + w[1] + 16) / 2
  return p.map((c, i) => ({ ...c, w: w[i], x: i === 0 ? x0 : x0 + w[0] + 16 }))
})
const hub = computed(() => {
  if (!props.compact) return props.grey ? 'grey' : build.value && s.value >= 1 ? 'navy' : 'live'
  if (focus.value) return ''
  return passed.value >= 4 || props.grey || props.ground ? 'grey' : 'live'
})

// slide 39: the answer this module gave at each station, beside it
const fills = [
  { i: 0, x: 130, y: 96, end: true, lines: ['trials · references', 'graders · benchmark'] },
  { i: 1, x: 870, y: 96, end: false, lines: ['traces', 'error analysis'] },
  { i: 2, x: 870, y: 352, end: false, lines: ['the kind of fix'] },
  { i: 3, x: 130, y: 352, end: true, lines: ['freeze what moves', 'hill and gate'] },
] as const

// compact remember slides (next or done): each station's name in small grey, above the top row and below the bottom row
const names = computed(() => !!props.compact && (props.next !== undefined || props.done !== undefined))
const viewBox = computed(() => props.compact ? (names.value ? '136 8 728 476' : props.ground ? '136 60 728 470' : '136 60 728 400') : filledMode.value ? '-200 -40 1370 540' : '-30 0 1010 480')
</script>

<template>
  <!-- with a #ramp slot: a wrapper so the callback chips can sit at the start of the on-ramp, left of the svg -->
  <div v-if="$slots.ramp" class="evl-wrap">
    <EvalLoop v-bind="props" />
    <!-- the slot's callback chips carry the on-ramp's words, so the svg label is hidden -->
    <div v-show="ramp" class="evl-rampslot"><slot name="ramp" /></div>
  </div>
  <svg v-else class="dg evl" :class="{ 'evl-grey': grey, 'evl-again': again }" :viewBox="viewBox">
    <defs>
      <marker :id="`evl-${uid}`" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3" markerHeight="3" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    </defs>

    <!-- the track: clockwise, closed, no finish line -->
    <path v-for="(d, i) in segs" :key="d" v-show="segShown[i]" :d="d" class="evl-track"/>
    <path v-for="(d, i) in segs" :key="'w' + d" v-show="walked[i]" :d="d" class="evl-track evl-walked"/>
    <path v-for="(d, i) in chev" :key="d" v-show="segShown[i] && !walked[i]" :d="d" class="evl-chev"/>

    <!-- the on-ramp: something is broken or we want more (the hook's words) joins the loop before "Does it work?" -->
    <g v-if="ramp">
      <template v-if="filledMode">
        <path d="M-180 24 H110 C190 24 205 120 276 120" class="evl-ramp" :marker-end="`url(#evl-${uid})`"/>
        <text x="-180" y="-6" class="evl-rtext" style="font-size:32px">Something broke · We want more</text>
      </template>
      <template v-else>
        <path d="M-20 90 H110 C190 90 205 120 276 120" class="evl-ramp" :marker-end="`url(#evl-${uid})`"/>
        <template v-if="build && rampStart">
          <text x="-20" y="28" class="evl-rtext">Something broke</text>
          <text x="-20" y="62" class="evl-rtext">We want more</text>
        </template>
        <text v-else x="-20" y="60" class="evl-rtext">{{ build ? 'A new change' : 'Go round again' }}</text>
      </template>
    </g>

    <!-- the hub: your agent -->
    <g v-if="hub" :class="`evl-hub evl-hub-${hub}`">
      <rect x="350" y="190" width="300" height="84" rx="20"/>
      <foreignObject x="374" y="206" width="52" height="52"><div class="evl-fo"><i class="i-ph-robot-bold"/></div></foreignObject>
      <text x="442" y="244" class="evl-htitle" :style="compact ? 'font-size:40px' : ''">Your agent</text>
    </g>

    <!-- compact: the lit or next question in the middle, with the parts of "Does it work?" -->
    <g v-if="compact && focus">
      <text v-if="focusNext" x="500" y="200" class="evl-cap">NEXT</text>
      <text x="500" :y="parts.length ? 214 : focusNext ? 256 : 246" class="evl-mq">{{ focus.t }}</text>
      <g v-for="c in parts" :key="c.t" :class="`evl-part evl-part-${c.s}`">
        <rect :x="c.x" y="236" :width="c.w" height="46" rx="23"/>
        <text :x="c.x + c.w / 2" y="268">{{ c.t }}</text>
      </g>
    </g>

    <!-- slide 4: the ground under the loop, the test set and the grader -->
    <g v-if="compact && ground">
      <g v-for="(b, i) in [['test', 'test set'], ['grader', 'grader']]" :key="b[0]" :class="{ 'evl-gdim': base && base !== b[0] }">
        <rect :x="150 + i * 358" y="416" width="342" height="96" rx="20" class="evl-ground"/>
        <text :x="321 + i * 358" y="478" class="evl-gtext">{{ b[1] }}</text>
      </g>
    </g>

    <!-- the stations -->
    <g v-for="(g, i) in stations" :key="g.k" v-show="sSt > i" :transform="`translate(${g.x} ${g.y})`">
      <circle r="40" fill="#fff"/>
      <g :class="`evl-st evl-${st[i]}`">
        <circle v-if="st[i] === 'lit'" r="54" class="evl-halo"/>
        <circle :r="st[i] === 'lit' ? 46 : 40" class="evl-disc"/>
        <path v-if="st[i] === 'ticked'" d="M-13 0 L-4 10 L14 -10" class="evl-tick"/>
        <foreignObject v-else x="-20" y="-20" width="40" height="40"><div class="evl-ic"><i :class="g.icon"/></div></foreignObject>
        <template v-if="!compact">
          <text :y="g.y < 200 ? -68 : 88" class="evl-label">{{ g.t }}</text>
          <text v-if="g.k === 'fix' && fix" y="122" class="evl-sub evl-fixline">{{ fixText }}</text>
        </template>
        <text v-if="compact && names" :y="g.y < 200 ? -60 : 80" class="evl-name">{{ g.t }}</text>
        <text v-if="compact && g.k === 'fix' && fix" :y="names ? 118 : 92" class="evl-sub evl-fixline" style="font-size:28px">{{ fixText }}</text>
      </g>
    </g>

    <!-- slide 39: the answers, beside each station -->
    <g v-if="filledMode && !compact">
      <g v-for="f in fills" :key="f.i" v-show="(filled ?? 0) > f.i" :class="{ 'evl-faded': again, 'evl-old': again || f.i !== (filled ?? 0) - 1 }">
        <text v-for="(l, j) in f.lines" :key="j" :x="f.x" :y="f.y + j * 44" class="evl-fl" :style="{ textAnchor: f.end ? 'end' : 'start' }">{{ l }}</text>
      </g>
    </g>
  </svg>
</template>

<style>
.evl-wrap { position: relative; }
.evl-wrap > .evl { width: 100%; }
.evl-wrap .evl-rtext { display: none; }
.dg.evl .evl-ground { fill: var(--dm-purple); }
.dg.evl .evl-gtext { font-size: 44px; font-weight: 700; fill: #fff; }
.dg.evl .evl-gdim .evl-ground { fill: var(--dm-lilac); }
.evl-rampslot { position: absolute; right: calc(100% + 0.6rem); top: 18.75%; transform: translateY(-50%); display: flex; flex-direction: column; align-items: flex-end; gap: 0.5rem; }
.dg.evl text { text-anchor: middle; }
.dg.evl .evl-track { fill: none; stroke: var(--dm-lilac); stroke-width: 10; stroke-linecap: round; }
.dg.evl .evl-walked { stroke: var(--dm-navy); }
.dg.evl .evl-chev { fill: none; stroke: var(--dm-purple); stroke-width: 5; stroke-linecap: round; stroke-linejoin: round; }
.dg.evl .evl-ramp { fill: none; stroke: var(--dm-purple); stroke-width: 8; stroke-linecap: round; }
.dg.evl .evl-rtext { font-size: 26px; font-weight: 700; fill: var(--dm-purple); text-anchor: start; }
.dg.evl .evl-rline { font-size: 26px; fill: var(--dm-purple); text-anchor: start; }
.dg.evl .evl-disc { fill: #fff; stroke: var(--dm-navy); stroke-width: 3; }
.dg.evl .evl-ic { display: flex; align-items: center; justify-content: center; width: 40px; height: 40px; font-size: 34px; color: var(--dm-navy); }
.dg.evl .evl-label { font-size: 30px; font-weight: 700; }
.dg.evl .evl-sub { font-size: 24px; fill: var(--dm-muted); }
.dg.evl .evl-halo { fill: var(--dm-authentic); }
.dg.evl .evl-lit .evl-disc { fill: var(--dm-purple); stroke: var(--dm-purple); }
.dg.evl .evl-lit .evl-ic { color: #fff; }
.dg.evl .evl-lit .evl-label { fill: var(--dm-purple); }
.dg.evl .evl-next .evl-disc { stroke: var(--dm-purple); stroke-width: 5; }
.dg.evl .evl-next .evl-ic { color: var(--dm-purple); }
.dg.evl .evl-ticked .evl-disc { fill: var(--dm-navy); }
.dg.evl .evl-ticked .evl-label { fill: var(--dm-muted); }
.dg.evl .evl-tick { fill: none; stroke: #fff; stroke-width: 5; stroke-linecap: round; stroke-linejoin: round; }
.dg.evl .evl-muted { opacity: 0.4; }
.dg.evl.evl-grey .evl-label { fill: var(--dm-muted); }
.dg.evl.evl-grey .evl-chev { stroke: var(--dm-muted); }
.dg.evl.evl-grey .evl-neutral .evl-disc { stroke: var(--dm-lilac); }
.dg.evl.evl-grey .evl-neutral .evl-ic { color: var(--dm-muted); }
.dg.evl.evl-grey .evl-lit .evl-label { fill: var(--dm-purple); }
.dg.evl.evl-again .evl-ticked .evl-disc { fill: var(--dm-surface); stroke: var(--dm-muted); stroke-opacity: 0.45; }
.dg.evl.evl-again .evl-ticked .evl-tick { stroke: var(--dm-muted); }
.dg.evl .evl-faded { opacity: 0.6; }
/* under again, the answers fade to grey, never light violet */
.dg.evl.evl-again .evl-faded .evl-fl { fill: var(--dm-muted); }
.dg.evl .evl-name { font-size: 26px; fill: var(--dm-muted); }
.dg.evl .evl-cap { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 28px; letter-spacing: 0.08em; fill: var(--dm-purple); }
.dg.evl .evl-mq { font-size: 46px; font-weight: 700; fill: var(--dm-purple); }
.dg.evl .evl-part text { font-size: 28px; font-weight: 700; }
.dg.evl .evl-part-lit rect { fill: var(--dm-purple); } .dg.evl .evl-part-lit text { fill: #fff; }
.dg.evl .evl-part-ticked rect { fill: var(--dm-navy); } .dg.evl .evl-part-ticked text { fill: #fff; }
.dg.evl .evl-part-next rect { fill: #fff; stroke: var(--dm-purple); stroke-width: 3; } .dg.evl .evl-part-next text { fill: var(--dm-purple); }
.dg.evl .evl-part-neutral rect { fill: #fff; stroke: var(--dm-lilac); stroke-width: 3; } .dg.evl .evl-part-neutral text { fill: var(--dm-muted); }
.dg.evl .evl-hub rect { fill: var(--dm-purple); }
.dg.evl .evl-fo { display: flex; align-items: center; justify-content: center; width: 52px; height: 52px; font-size: 46px; color: #fff; }
.dg.evl .evl-htitle { font-size: 30px; font-weight: 700; fill: #fff; text-anchor: start; }
.dg.evl .evl-hsub { font-size: 24px; fill: var(--dm-lilac); text-anchor: start; }
.dg.evl .evl-hub-grey rect { fill: var(--dm-surface); }
/* the step build: once the first piece arrives the hub is context, navy */
.dg.evl .evl-hub-navy rect { fill: var(--dm-navy); }
.dg.evl .evl-hub-grey .evl-fo { color: var(--dm-muted); }
.dg.evl .evl-hub-grey .evl-htitle, .dg.evl .evl-hub-grey .evl-hsub { fill: var(--dm-muted); }
.dg.evl .evl-fl { font-size: 34px; font-weight: 700; fill: var(--dm-purple); }
/* only the newest answer is violet; the earlier ones are in place, navy */
.dg.evl .evl-old .evl-fl { fill: var(--dm-navy); }
</style>
