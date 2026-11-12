<script setup lang="ts">
const props = defineProps<{ kind: 'expert' | 'answers' | 'steps' | 'moves'; grey?: boolean; coral?: boolean }>()
const TAGS = {
  expert: ['i-ph-graduation-cap-bold', 'Only an expert can tell'],
  answers: ['i-ph-arrows-split-bold', 'Many right answers'],
  steps: ['i-ph-steps-bold', 'Many steps'],
  moves: ['i-ph-shuffle-bold', 'Everything moves'],
}
</script>

<template>
  <span class="dm-hard" :class="{ 'dm-hard--grey': grey && !coral, 'dm-hard--coral': coral }">
    <span :class="TAGS[props.kind][0]" class="dm-hard-icon" />{{ TAGS[props.kind][1] }}
  </span>
</template>

<style scoped>
.dm-hard {
  display: inline-flex; align-items: center; gap: 0.4rem; white-space: nowrap;
  padding: 0.2rem 0.7rem; border: 1.5px solid var(--dm-purple); border-radius: 999px;
  color: var(--dm-purple); transition: color 0.3s, border-color 0.3s; font-size: 0.85rem; font-weight: 600; background: #fff;
}
.dm-hard-icon { width: 1.05em; height: 1.05em; }
.dm-hard--grey { border-color: #c4c3d0; color: var(--dm-muted); }
.dm-hard--coral { border-color: var(--dm-coral); color: var(--dm-coral); }
</style>
