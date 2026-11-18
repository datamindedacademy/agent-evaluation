<script setup lang="ts">
// One agent, three stages on one scale (reads today; what if it acts; what if it runs code). Row 1 is copied word for word from Agents in production; rows 2 and 3 are this course's own. rows="1": the tiles and the scale · rows="2" (slide 10): the same build, then LOOK AT THE END · rows="3" (slide 33): rows 1 and 2 return muted and compact, then GRADED BY. tile="reads|acts|code": one stage tile alone (22, 28, 29, 42, 48).
// Rows already seen stay visible, muted; the newest row is the emphasised one. All texts live here so the slides cannot drift.
// Clicks are registered by the component itself: rows 1 = 4 clicks (tile, tile, tile, scale) · rows 2 = 5 clicks (the same 4, then the whole LOOK AT THE END row) · rows 3 = 4 clicks (rows 1 and 2 return, then one GRADED BY cell per stage) · tile = no clicks.
defineProps<{ rows?: 1 | 2 | 3, tile?: 'reads' | 'acts' | 'code', full?: boolean }>()

const stages = [
  { k: 'reads', icon: 'i-ph-magnifying-glass-bold', verb: 'READS', text: 'Searches documents and queries data', tag: 'Today', mine: true, note: 'Also writes SQL, read-only', change: 'Nothing', look: 'The answer and its sources', graded: 'Code: cited · judge: grounded' },
  { k: 'acts', icon: 'i-ph-share-network-bold', verb: 'ACTS', text: 'Shares a document for you', tag: 'What if', change: 'What its tools allow', look: 'The document system itself', graded: 'Code: sharing list' },
  { k: 'code', icon: 'i-ph-terminal-window-bold', verb: 'RUNS CODE', text: 'Writes a Python report and runs it', tag: 'What if', change: 'Whatever its code can reach', look: 'Run its code, check numbers', graded: 'Run, compare' },
]
</script>

<template>
  <!-- tile="…": one stage tile alone; compact (icon, verb, tag) or full (with its sentence) -->
  <div v-if="tile" class="dma">
    <template v-for="a in stages" :key="a.k">
      <div v-if="a.k === tile" class="dma-tile" :class="full ? 'dma-tile-one' : 'dma-tile-compact dma-tile-small'">
        <div class="dma-head"><div :class="a.icon" class="dma-icon" /><div class="dma-name">{{ a.verb }}</div><div v-if="!full" class="dma-tag" :class="{ 'dma-tag-mine': a.mine }">{{ a.tag }}</div></div>
        <template v-if="full">
          <div class="dma-text">{{ a.text }}</div>
          <div class="dma-tag" :class="{ 'dma-tag-mine': a.mine }">{{ a.tag }}</div>
        </template>
      </div>
    </template>
  </div>

  <div v-else class="dma" :class="{ 'dma-tight': rows === 2 }">
    <!-- rows 1 and 2: the tiles appear one per click, then the scale; rows 2 adds LOOK AT THE END on one click -->
    <template v-if="rows !== 3">
      <div class="dma-agent"><div class="i-ph-books-bold dma-icon" /><div class="dma-name">Knowledge agent</div></div>
      <div class="dma-grid">
        <div v-for="a in stages" :key="a.verb" v-click class="dma-tile" :class="{ 'dma-tile-whatif': !a.mine }">
          <div class="dma-head"><div :class="a.icon" class="dma-icon" /><div class="dma-name">{{ a.verb }}</div></div>
          <div class="dma-text">{{ a.text }}</div>
          <div class="dma-tag" :class="{ 'dma-tag-mine': a.mine }">{{ a.tag }}</div>
          <div v-if="a.note" class="dma-note">{{ a.note }}</div>
        </div>
      </div>
      <div v-click class="dma-scale">
        <div class="dma-cap">WHAT IT CAN CHANGE</div>
        <div class="dma-line"><div class="dma-line-bar" /><div class="dma-line-head" /></div>
        <div class="dma-grid dma-stops">
          <div v-for="(a, i) in stages" :key="a.verb" class="dma-stop"><div class="dma-dotbox"><div class="dma-dot" :class="'dma-dot-' + i" /></div><div class="dma-change">{{ a.change }}</div></div>
        </div>
      </div>
      <div v-if="rows === 2" v-click>
        <div class="dma-cap">LOOK AT THE END</div>
        <div class="dma-grid"><div v-for="a in stages" :key="a.verb" class="dma-cell dma-look">{{ a.look }}</div></div>
      </div>
    </template>

    <!-- rows 3: the agent and rows 1 and 2 return muted and compact on the first click, GRADED BY appears one per click -->
    <template v-else>
      <div v-click class="dg-dim">
        <div class="dma-agent"><div class="i-ph-books-bold dma-icon" /><div class="dma-name">Knowledge agent</div></div>
        <div class="dma-grid">
          <div v-for="a in stages" :key="a.verb" class="dma-tile dma-tile-compact">
            <div class="dma-head"><div :class="a.icon" class="dma-icon" /><div class="dma-name">{{ a.verb }}</div></div>
          </div>
        </div>
        <div class="dma-grid" style="margin-top:0.5rem">
          <div v-for="a in stages" :key="a.verb" class="dma-cell dma-look dma-cell-small">{{ a.look }}</div>
        </div>
      </div>
      <div class="dma-cap">GRADED BY</div>
      <div class="dma-grid">
        <div v-for="a in stages" :key="a.verb" v-click class="dma-cell dma-graded">{{ a.graded }}</div>
      </div>
    </template>
  </div>
</template>

<style>
.dma { font-family: 'DM Sans', Arial, sans-serif; color: var(--dm-navy); }
.dma-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; }
.dma-tile { background: var(--dm-surface); border-radius: 8px; padding: 0.9rem 1rem; }
/* a stage the agent doesn't have yet: dashed, so it doesn't look as real as READS */
.dma-grid > .dma-tile { border: 2px solid transparent; }
.dma-grid > .dma-tile-whatif { border: 2px dashed var(--dm-lilac); }
.dma-agent { display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.7rem; }
.dma-agent .dma-icon { font-size: 1.5rem; }
.dma-agent .dma-name { font-size: 1.05rem; }
.dma-head { display: flex; align-items: center; gap: 0.6rem; }
.dma-icon { font-size: 2rem; color: var(--dm-purple); flex: none; }
.dma-name { font-size: 1.25rem; font-weight: 700; line-height: 1.15; letter-spacing: 0.04em; }
.dma-text { font-size: 1.05rem; line-height: 1.3; margin-top: 0.5rem; min-height: 2.6em; text-wrap: balance; }
.dma-tag { display: inline-block; margin-top: 0.6rem; font-size: 0.7rem; padding: 0.15rem 0.6rem; border-radius: 999px; background: #fff; color: var(--dm-muted); }
.dma-tag-mine { background: var(--dm-purple); color: #fff; }
.dma-note { margin-top: 0.5rem; font-size: 0.8rem; color: var(--dm-muted); }
.dma-tile-compact { padding: 0.5rem 0.9rem; display: flex; align-items: center; justify-content: space-between; }
.dma-tile-compact .dma-icon { font-size: 1.5rem; }
.dma-tile-compact .dma-name { font-size: 1rem; }
/* one tile alone: compact sits inline with its tag; full is a fixed-width card */
.dma-tile-small { display: inline-flex; white-space: nowrap; gap: 0.8rem; }
.dma-tile-small .dma-tag { margin: 0 0 0 0.3rem; }
.dma-tile-one { display: inline-block; width: 16rem; }
.dma-cap { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 0.75rem; letter-spacing: 0.08em; color: var(--dm-purple); margin: 1rem 0 0.4rem; }
/* the cap of a row appears with its first cell, never alone */
.dma-cap:has(+ .dma-grid > .dma-cell.slidev-vclick-hidden:first-child) { visibility: hidden; }
.dma-cell { border-radius: 8px; padding: 0.7rem 1rem; font-size: 1.05rem; line-height: 1.3; }
.dma-cell-small { padding: 0.35rem 0.8rem; font-size: 0.85rem; }
.dma-look { background: var(--dm-authentic); color: var(--dm-purple); font-weight: 700; }
.dma-graded { background: var(--dm-navy); color: #fff; font-weight: 700; }
.dma-scale { margin-top: 1rem; }
/* rows 2: four rows on one slide, so everything sits closer */
.dma-tight .dma-agent { margin-bottom: 0.4rem; }
.dma-tight .dma-tile { padding: 0.6rem 1rem; }
.dma-tight .dma-text { margin-top: 0.3rem; }
.dma-tight .dma-tag { margin-top: 0.35rem; }
.dma-tight .dma-note { margin-top: 0.3rem; }
.dma-tight .dma-scale { margin-top: 1rem; }
.dma-tight .dma-cap { margin: 0.6rem 0 0.3rem; }
.dma-tight .dma-change { margin-top: 0; }
.dma-tight .dma-look { padding: 0.5rem 0.9rem; font-size: 1rem; }
.dma-line { position: relative; height: 14px; margin: 0.2rem 0 0; }
.dma-line-bar { position: absolute; left: 0; right: 8px; top: 6px; height: 3px; background: var(--dm-navy); transform-origin: left; transform: scaleX(1); transition: transform 0.9s ease; }
.dma-line-head { position: absolute; right: 0; top: 0; border-left: 12px solid var(--dm-navy); border-top: 7px solid transparent; border-bottom: 7px solid transparent; transition: opacity 0.3s 0.8s; }
.slidev-vclick-hidden.dma-scale .dma-line-bar { transform: scaleX(0); }
.slidev-vclick-hidden.dma-scale .dma-line-head { opacity: 0; }
.dma-stops { margin-top: -21px; }
.dma-stop { text-align: center; }
.dma-dotbox { height: 28px; display: flex; align-items: center; justify-content: center; }
.dma-dot { display: inline-block; border-radius: 50%; background: var(--dm-purple); }
.dma-dot-0 { width: 14px; height: 14px; } .dma-dot-1 { width: 20px; height: 20px; } .dma-dot-2 { width: 28px; height: 28px; }
.dma-change { font-size: 1.05rem; font-weight: 700; margin-top: 0.2rem; }
</style>
