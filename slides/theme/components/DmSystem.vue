<script setup lang="ts">
// The system picture of slide 8: INPUT -> AGENT (a model-tools loop) <-> ENVIRONMENT, AGENT -> OUTCOME. Built on 8, back grey on 9 and 32 with only the new part in colour. One component so the geometry never drifts.
// Frames (x, y, w, h), all 76 high: INPUT 0,60,200 · AGENT 280,60,260 · OUTCOME 620,60,240 · ENVIRONMENT 280,230,260. The loop arc sits above AGENT (y 14-60), the AGENT-ENVIRONMENT arrow at x 510.
// The default slot is drawn inside the same <svg>, on top, in these coordinates: pages put their own labels there (wrap each in <g v-click>), and the canvas (-24 -58 908 456) leaves margins above and below for them; `view` overrides it only where a page must.
import { computed } from 'vue'

type B = 'input' | 'agent' | 'environment' | 'outcome' | 'loop'
const props = withDefaults(defineProps<{
  uid: string
  step?: number // slide 8 build, 1-4: the boxes shown, in order input, agent, environment, outcome
  hi?: B[] // boxes (or the loop) drawn in violet
  grey?: boolean // the callback: everything not in hi in grey
  compact?: boolean // labels only, larger, no sub-labels: for a small picture beside something else
  view?: string // the viewBox, to make room for a page's own labels; defaults fit the picture
}>(), { hi: () => [] })

const boxes = [
  { k: 'input', label: 'INPUT', x: 0, y: 60, w: 200 },
  { k: 'agent', label: 'AGENT', sub: 'model + instructions + tools', x: 280, y: 60, w: 260 },
  { k: 'environment', label: 'ENVIRONMENT', x: 280, y: 230, w: 260 },
  { k: 'outcome', label: 'OUTCOME', sub: 'changes + the answer', x: 620, y: 60, w: 240 },
] as const

const shown = computed(() => boxes.slice(0, Math.min(props.step ?? 4, 4)))
const has = (k: string) => shown.value.some(b => b.k === k)
const tone = (k: B) => props.hi.includes(k) ? 'v' : props.grey ? 'g' : 'n'
const line = computed(() => props.grey ? 'g' : 'n')
// one canvas for 8, 9 and 32 so the boxes sit in the same place on every slide; pages draw in its margins (y -58 to 0 above, 320 to 398 below)
const viewBox = computed(() => props.view ?? (props.compact ? '-4 4 868 306' : '-24 -58 908 456'))
</script>

<template>
  <svg class="dg dsy" :viewBox="viewBox">
    <defs>
      <marker v-for="t in ['n', 'g', 'v']" :key="t" :id="`dsy-${t}-${uid}`" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" :class="`dsy-mk-${t}`"/></marker>
    </defs>

    <!-- arrows: input to agent, the loop, agent to and from the environment, agent to outcome -->
    <path v-if="has('agent')" d="M200 98 H274" :class="`dsy-ln dsy-${line}`" :marker-end="`url(#dsy-${line}-${uid})`"/>
    <path v-if="has('agent')" d="M350 60 C 350 8, 470 8, 470 54" :class="`dsy-loop dsy-${tone('loop')}`" :marker-end="`url(#dsy-${tone('loop')}-${uid})`"/>
    <path v-if="has('environment')" d="M510 142 V224" :class="`dsy-ln dsy-${line}`" :marker-start="`url(#dsy-${line}-${uid})`" :marker-end="`url(#dsy-${line}-${uid})`"/>
    <path v-if="has('outcome')" d="M540 98 H614" :class="`dsy-ln dsy-${line}`" :marker-end="`url(#dsy-${line}-${uid})`"/>

    <g v-for="b in shown" :key="b.k" :class="`dsy-box dsy-${tone(b.k)}`">
      <rect :x="b.x" :y="b.y" :width="b.w" height="76" rx="4"/>
      <text v-if="compact" :x="b.x + b.w / 2" :y="b.y + 48" class="dsy-cap dsy-cap-big">{{ b.label }}</text>
      <template v-else>
        <text :x="b.x + 16" :y="'sub' in b ? b.y + 30 : b.y + 44" class="dsy-cap">{{ b.label }}</text>
        <text v-if="'sub' in b" :x="b.x + 16" :y="b.y + 58" class="dsy-sub">{{ b.sub }}</text>
      </template>
    </g>

    <slot />
  </svg>
</template>

<style>
.dg.dsy .dsy-box rect { fill: #fff; stroke: var(--dm-navy); stroke-width: 1.6; }
.dg.dsy .dsy-cap { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 15px; letter-spacing: 0.08em; fill: var(--dm-navy); }
.dg.dsy .dsy-cap-big { font-size: 26px; text-anchor: middle; }
.dg.dsy .dsy-sub { font-size: 17px; fill: var(--dm-navy); }
.dg.dsy .dsy-ln { fill: none; stroke-width: 1.6; }
.dg.dsy .dsy-loop { fill: none; stroke-width: 2; }
.dg.dsy path.dsy-n { stroke: var(--dm-navy); } .dg.dsy .dsy-mk-n { fill: var(--dm-navy); }
.dg.dsy path.dsy-g { stroke: var(--dm-lilac); } .dg.dsy .dsy-mk-g { fill: var(--dm-lilac); }
.dg.dsy path.dsy-v { stroke: var(--dm-purple); } .dg.dsy .dsy-mk-v { fill: var(--dm-purple); }
.dg.dsy .dsy-loop.dsy-v { stroke-width: 3; }
.dg.dsy .dsy-box.dsy-g rect { stroke: var(--dm-lilac); }
.dg.dsy .dsy-box.dsy-g text { fill: var(--dm-muted); }
.dg.dsy .dsy-box.dsy-v rect { fill: var(--dm-authentic); stroke: var(--dm-purple); stroke-width: 2.6; }
.dg.dsy .dsy-box.dsy-v .dsy-cap, .dg.dsy .dsy-box.dsy-v .dsy-sub { fill: var(--dm-purple); }
</style>
