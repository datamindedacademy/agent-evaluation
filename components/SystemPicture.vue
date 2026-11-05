<script setup lang="ts">
// The system picture: INPUT -> AGENT (loop) <-> ENVIRONMENT, AGENT -> OUTCOME.
// Place it inside an <svg class="dg"> with a transform.
// Box frames (x, y, w, h): INPUT 0,40,190,70 · AGENT 260,40,220,70 · OUTCOME 560,40,210,70 ·
// ENVIRONMENT 260,185,220,70. The loop arc sits above AGENT (y 0-40); the AGENT-ENVIRONMENT
// arrow is at x 450, so text under AGENT fits in x 260-430. Area is 770 x 255.
// show: how many boxes are drawn, in build order input, agent, environment, outcome.
// hi: boxes drawn in violet. grey: everything else muted, for context.
import { computed, useId } from 'vue'
const props = withDefaults(defineProps<{ show?: number; hi?: string[]; grey?: boolean; sub?: boolean }>(),
  { show: 4, hi: () => [], grey: false, sub: true })
const id = `sp-${useId()}`
const BOXES = [
  { k: 'input', label: 'INPUT', sub: 'a question, a message', x: 0, y: 40, w: 190 },
  { k: 'agent', label: 'AGENT', sub: 'model + instructions + tools', x: 260, y: 40, w: 220 },
  { k: 'environment', label: 'ENVIRONMENT', sub: 'documents, data, APIs, files', x: 260, y: 185, w: 220 },
  { k: 'outcome', label: 'OUTCOME', sub: 'what changed + the answer', x: 560, y: 40, w: 210 },
]
const shown = computed(() => BOXES.slice(0, props.show))
const has = (k: string) => shown.value.some(b => b.k === k)
const stroke = (k: string) => props.hi.includes(k) ? 'var(--dm-purple)' : props.grey ? '#b9b8c9' : 'var(--dm-navy)'
const ink = (k: string) => props.hi.includes(k) ? 'var(--dm-purple)' : props.grey ? '#8f8da6' : 'var(--dm-navy)'
const line = computed(() => props.grey ? '#b9b8c9' : 'var(--dm-navy)')
</script>

<template>
  <g>
    <defs>
      <marker :id="id" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" :fill="line"/></marker>
    </defs>
    <path v-if="has('agent')" d="M190 75 H256" :style="{ stroke: line, strokeWidth: 1.2, fill: 'none' }" :marker-end="`url(#${id})`"/>
    <path v-if="has('agent')" d="M320 40 C 320 4, 420 4, 420 36" :style="{ stroke: stroke('agent'), strokeWidth: 1.4, fill: 'none' }" :marker-end="`url(#${id})`"/>
    <path v-if="has('environment')" d="M450 114 V181" :style="{ stroke: line, strokeWidth: 1.2, fill: 'none' }" :marker-start="`url(#${id})`" :marker-end="`url(#${id})`"/>
    <path v-if="has('outcome')" d="M480 75 H556" :style="{ stroke: line, strokeWidth: 1.2, fill: 'none' }" :marker-end="`url(#${id})`"/>
    <g v-for="b in shown" :key="b.k">
      <rect :x="b.x" :y="b.y" height="70" rx="3" :width="b.w"
        :style="{ fill: hi.includes(b.k) ? 'var(--dm-card)' : '#fff', stroke: stroke(b.k), strokeWidth: hi.includes(b.k) ? 2.2 : 1.2 }"/>
      <text :x="b.x + 14" :y="b.y + 26" class="dg-cap" :style="{ fontSize: '12px', fill: ink(b.k) }">{{ b.label }}</text>
      <text v-if="sub" :x="b.x + 14" :y="b.y + 50" :style="{ fontSize: '13px', fill: ink(b.k) }">{{ b.sub }}</text>
    </g>
  </g>
</template>
