<script setup lang="ts">
// Content slide as in the Dataminded template: optional section tag and a pill top-right (practice: true, or whatif: acts | code), optional corner loop (loop: the station lit, see EvalLoop), optional source line, page number and brandmark bottom-right.
defineProps<{ tag?: string, source?: string, practice?: boolean, atlas?: boolean, whatif?: 'acts' | 'code', loop?: 'broken' | 'why' | 'fix' | 'better' }>()
const loopLabel = { broken: 'Does it work?', why: 'Why?', fix: 'Fix it', better: 'Better or worse?' }
const whatifLabel = { acts: 'WHAT IF · IT ACTS', code: 'WHAT IF · IT RUNS CODE' }
</script>

<template>
  <div class="slidev-layout dm-default">
    <header class="dm-default-header">
      <div v-if="practice || atlas" class="dm-atlas-tag">IN PRACTICE</div>
      <div v-else-if="whatif" class="dm-agent-tag">{{ whatifLabel[whatif] }}</div>
      <div v-if="loop" class="dm-corner-loop"><EvalLoop :uid="`corner-${$page}`" compact :current="loop" /><span>{{ loopLabel[loop] }}</span></div>
      <div v-if="tag" class="dm-default-tag">{{ tag }}</div>
    </header>
    <main class="dm-default-body"><slot /></main>
    <footer class="dm-default-footer">
      <div class="dm-default-source" v-if="source" v-html="'Source: ' + source" />
    </footer>
    <DmFooter page />
  </div>
</template>

<style scoped>
.dm-default { position: relative; padding: 1.6rem 3.2rem 2.4rem; overflow: hidden; }
.dm-default-header { display: flex; justify-content: flex-end; align-items: center; gap: 0.8rem; min-height: 1.4rem; margin-bottom: 1.4rem; font-size: 0.95rem; }
.dm-default-tag { font-size: 0.65rem; color: var(--dm-muted); text-transform: uppercase; letter-spacing: 0.08em; }
.dm-default-body { position: relative; z-index: 1; }
.dm-default-footer {
  position: absolute; left: 3.2rem; right: 7rem; bottom: 0.9rem;
  display: flex; justify-content: space-between; align-items: flex-end;
  font-size: 0.6rem; color: var(--dm-muted);
}
.dm-default-source { max-width: 85%; }
.dm-corner-loop { display: flex; align-items: center; gap: 0.5rem; height: 1.4rem; font-size: 1rem; font-weight: 700; color: var(--dm-purple); }
/* the loop is taller than the header row: it overflows evenly into the gap above the title, so the page layout does not move */
.dm-corner-loop :deep(svg) { width: 6.4rem; height: auto; flex: none; }
.dm-corner-loop :deep(.evl-disc) { r: 52px; }
.dm-corner-loop :deep(.evl-lit .evl-disc) { r: 58px; }
.dm-corner-loop :deep(.evl-halo) { r: 70px; }
.dm-corner-loop :deep(.evl-tick) { transform-box: fill-box; transform-origin: center; transform: scale(1.5); stroke-width: 4; }
.dm-corner-loop :deep(.evl-track) { stroke-width: 12; }
/* CSS transforms on a foreignObject are ignored by the browser, so the icon box is resized through its geometry instead */
.dm-corner-loop :deep(.dg.evl .evl-st foreignObject) { x: -48px; y: -48px; width: 96px; height: 96px; }
.dm-corner-loop :deep(.dg.evl .evl-ic) { width: 96px; height: 96px; font-size: 76px; }
.dm-corner-loop :deep(.evl-mq), .dm-corner-loop :deep(.evl-cap), .dm-corner-loop :deep(.evl-part) { display: none; }
</style>
