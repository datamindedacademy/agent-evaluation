<script setup lang="ts">
// The anchor of the deck, the improvement loop: a closed clockwise track with four stations (Does it work? · Why? · Fix it · Better or worse?), the knowledge agent in production as the hub, and an on-ramp just before "Does it work?". Built on slide 5; back on every goal and remember slide, on 55 and 56. Same visual grammar as DmAnchor. All texts live here so the slides cannot drift.
import { computed } from 'vue'

type K = 'broken' | 'why' | 'fix' | 'better'
const props = defineProps<{
  uid: string
  step?: number // build, 0-5: the hub, + Does it work?, + Why?, + Fix it, + Better or worse? (the track closes), + the on-ramp
  rampFirst?: boolean // slide 5: the on-ramp at step 1, the stations at 2-5 (the track closes on 5); the #ramp slot shows with it
  current?: K // the lit station; the ones before it are ticked, the ones after it muted
  part?: 'test' | 'grader' // with current="broken", compact: the part named under the question (the grader implies the test set ticked)
  next?: K | 'grader' // remember slides: the station marked NEXT, the ones before it ticked; 'grader': Does it work? lit, the test set ticked, the grader NEXT
  done?: number // stations ticked in order (4: all, the closing arc navy too, slide 54)
  fix?: boolean | string // the short line under Fix it: true = the team's fix (Part 2), a string = that text (23: "other modules")
  team?: boolean // Part 2: the hub is the knowledge agent, "In production · about 6,000 users"; default (Part 1) a generic "Your agent · in production"
  filled?: number // slide 55: stations ticked and filled with what the team did, in order (0-4)
  again?: boolean // the on-ramp lit, Does it work? lit again, earlier ticks and texts fade (55)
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
const FIX_LINE = 'a ‘compare papers’ skill'

type St = 'neutral' | 'lit' | 'next' | 'ticked' | 'muted'
const build = computed(() => props.step !== undefined)
const s = computed(() => props.step ?? 9)
// the station build: with rampFirst the stations come one step later
const sSt = computed(() => props.rampFirst ? s.value - 1 : s.value)
const curI = computed(() => props.next === 'grader' ? 0 : keys.indexOf(props.current as K))
const nextI = computed(() => keys.indexOf(props.next as K))
const passed = computed(() => props.done ?? props.filled ?? Math.max(curI.value, nextI.value, 0))
const st = computed<St[]>(() => keys.map((_, i) => {
  // the build: the newest station lit, except Fix it (another module, grey)
  if (build.value) return i === sSt.value - 1 && keys[i] !== 'fix' ? 'lit' : 'neutral'
  if (props.again && i === 0) return 'lit'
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

const ramp = computed(() => !props.compact && (build.value ? s.value >= (props.rampFirst ? 1 : 5) : !!props.again))
const filledMode = computed(() => props.filled !== undefined)
const fixText = computed(() => typeof props.fix === 'string' ? props.fix : FIX_LINE)
const fixLine = computed(() => props.fix || (props.filled ?? 0) >= 3)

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

// slide 55: what the team did at each station (Fix it gets FIX_LINE under its label)
const fills = [
  { i: 0, x: 110, y: 104, end: true, lines: [['ev', '‘Misses the 2023 paper’'], ['les', 'A task with a reference']] },
  { i: 1, x: 890, y: 98, end: false, lines: [['ev evl-mono', 'fetch_document never called'], ['les', 'Read the trace,'], ['les', 'name the mistake']], chip: 'Phoenix' },
  { i: 3, x: 110, y: 300, end: true, lines: [['nv', 'Same snapshot: old ✗, new ✓'], ['nv', '41 / 41 still pass'], ['les', 'Several runs, a label']] },
] as const
const chipW = (t: string) => t.length * 15 + 36

// compact remember slides (next or done): each station's name in small grey, above the top row and below the bottom row
const names = computed(() => !!props.compact && (props.next !== undefined || props.done !== undefined))
const viewBox = computed(() => props.compact ? (names.value ? '136 8 728 476' : props.ground ? '136 60 728 470' : '136 60 728 400') : filledMode.value ? '-315 -92 1610 612' : '-30 0 1010 480')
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
        <path d="M-300 40 H100 C190 40 205 120 276 120" class="evl-ramp" :marker-end="`url(#evl-${uid})`"/>
        <text x="-300" y="-16" class="evl-rtext">Go round again, new tasks first</text>
      </template>
      <template v-else>
        <path d="M-20 90 H110 C190 90 205 120 276 120" class="evl-ramp" :marker-end="`url(#evl-${uid})`"/>
        <text x="-20" y="28" class="evl-rtext">Something is broken</text>
        <text x="-20" y="60" class="evl-rtext">We want more</text>
      </template>
    </g>

    <!-- the hub: your agent in production (team: the knowledge agent) -->
    <g v-if="hub" :class="`evl-hub evl-hub-${hub}`">
      <rect x="310" y="190" width="380" height="84" rx="20"/>
      <foreignObject x="328" y="206" width="52" height="52"><div class="evl-fo"><i :class="team ? 'i-ph-books-bold' : 'i-ph-robot-bold'"/></div></foreignObject>
      <template v-if="compact"><text x="396" y="246" class="evl-htitle" style="font-size:40px">In production</text></template>
      <template v-else>
        <text x="396" y="226" class="evl-htitle">{{ team ? 'In production' : 'Your agent' }}</text>
        <text x="396" y="257" class="evl-hsub">{{ team ? 'about 6,000 users' : 'in production' }}</text>
      </template>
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
      <g :class="[`evl-st evl-${st[i]}`, { 'evl-fix': g.k === 'fix' }]">
        <circle v-if="st[i] === 'lit'" r="54" class="evl-halo"/>
        <circle :r="st[i] === 'lit' ? 46 : 40" class="evl-disc"/>
        <path v-if="st[i] === 'ticked'" d="M-13 0 L-4 10 L14 -10" class="evl-tick"/>
        <foreignObject v-else x="-20" y="-20" width="40" height="40"><div class="evl-ic"><i :class="g.icon"/></div></foreignObject>
        <template v-if="!compact">
          <text :y="g.y < 200 ? -68 : 88" class="evl-label">{{ g.t }}</text>
          <text v-if="g.k === 'fix'" y="122" class="evl-sub">other modules</text>
          <text v-if="g.k === 'fix' && fixLine" y="156" class="evl-sub evl-fixline" :class="{ 'evl-faded': again }">{{ fixText }}</text>
        </template>
        <text v-if="compact && names" :y="g.y < 200 ? -60 : 80" class="evl-name">{{ g.t }}</text>
        <text v-if="compact && g.k === 'fix' && fix" :y="names ? 118 : 92" class="evl-sub evl-fixline" style="font-size:28px">{{ fixText }}</text>
      </g>
    </g>

    <!-- slide 55: what the team did, beside each station it fills -->
    <g v-if="filledMode && !compact">
      <g v-for="f in fills" :key="f.i" v-show="(filled ?? 0) > f.i" :class="{ 'evl-faded': again, 'evl-old': f.i !== (filled ?? 0) - 1 }">
        <text v-for="(l, j) in f.lines" :key="j" :x="f.x" :y="f.y + j * 36" :class="`evl-fl evl-fl-${l[0]}`" :style="{ textAnchor: f.end ? 'end' : 'start' }">{{ l[1] }}</text>
        <g v-if="'chip' in f" class="evl-chip" :transform="`translate(${f.end ? f.x - chipW(f.chip) : f.x} ${f.y + f.lines.length * 36 - 10})`">
          <rect :width="chipW(f.chip)" height="40" rx="20"/>
          <text :x="chipW(f.chip) / 2" y="28">{{ f.chip }}</text>
        </g>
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
/* Fix it is always grey: another module's station */
.dg.evl .evl-fix .evl-disc { stroke: var(--dm-muted); stroke-opacity: 0.45; }
.dg.evl .evl-fix .evl-ic { color: var(--dm-muted); }
.dg.evl .evl-fix .evl-label { fill: var(--dm-muted); }
.dg.evl .evl-fix.evl-ticked .evl-disc { fill: #fff; }
.dg.evl .evl-fix.evl-ticked .evl-tick { stroke: var(--dm-muted); }
.dg.evl .evl-fix.evl-next .evl-disc { stroke: var(--dm-purple); stroke-opacity: 1; } .dg.evl .evl-fix.evl-next .evl-ic { color: var(--dm-purple); }
.dg.evl.evl-grey .evl-label { fill: var(--dm-muted); }
.dg.evl.evl-grey .evl-chev { stroke: var(--dm-muted); }
.dg.evl.evl-grey .evl-neutral .evl-disc { stroke: var(--dm-lilac); }
.dg.evl.evl-grey .evl-neutral .evl-ic { color: var(--dm-muted); }
.dg.evl.evl-grey .evl-lit .evl-label { fill: var(--dm-purple); }
.dg.evl.evl-again .evl-ticked .evl-disc { fill: var(--dm-surface); stroke: var(--dm-muted); stroke-opacity: 0.45; }
.dg.evl.evl-again .evl-ticked .evl-tick { stroke: var(--dm-muted); }
.dg.evl .evl-faded { opacity: 0.6; }
/* under again, what the team did fades to grey, never light violet */
.dg.evl.evl-again .evl-faded .evl-fl, .dg.evl.evl-again .evl-fixline { fill: var(--dm-muted); }
.dg.evl .evl-name { font-size: 26px; fill: var(--dm-muted); }
.dg.evl .evl-cap { font-family: ui-monospace, Menlo, monospace; font-size: 28px; letter-spacing: 0.14em; fill: var(--dm-purple); }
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
.dg.evl .evl-fl { font-size: 26px; }
.dg.evl .evl-fl-ev { fill: var(--dm-muted); }
.dg.evl .evl-mono { font-family: ui-monospace, Menlo, monospace; font-size: 23px; }
.dg.evl .evl-fl-nv { font-weight: 700; fill: var(--dm-navy); }
.dg.evl .evl-fl-les { font-weight: 700; fill: var(--dm-purple); }
/* only the newest lesson is violet; the earlier ones are done, grey */
.dg.evl .evl-old .evl-fl-les { fill: var(--dm-muted); }
.dg.evl .evl-chip rect { fill: var(--dm-surface); stroke: var(--dm-lilac); stroke-width: 2; }
.dg.evl .evl-chip text { font-size: 24px; font-weight: 700; }
</style>
