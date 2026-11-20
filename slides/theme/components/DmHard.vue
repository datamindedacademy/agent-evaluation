<script setup lang="ts">
const props = defineProps<{ kind: 'expert' | 'tasks' | 'answers' | 'moves' | 'steps'; grey?: boolean; coral?: boolean; wrap?: boolean }>()
const TAGS = {
  expert: ['i-ph-graduation-cap-bold', 'Only an expert can tell'],
  tasks: ['i-ph-question-bold', "You don't know the tasks"],
  answers: ['i-ph-arrows-split-bold', 'Same input, different output'],
  moves: ['i-ph-shuffle-bold', 'Everything moves'],
  steps: ['i-ph-steps-bold', 'Errors compound'],
}
</script>

<template>
  <span class="dm-hard" :class="{ 'dm-hard--grey': grey && !coral, 'dm-hard--coral': coral, 'dm-hard--wrap': wrap }">
    <span :class="TAGS[props.kind][0]" class="dm-hard-icon" />{{ TAGS[props.kind][1] }}
  </span>
</template>

<style scoped>
.dm-hard {
  display: inline-flex; align-items: center; gap: 0.4rem; white-space: nowrap;
  padding: 0.2rem 0.7rem; border: 1.5px solid var(--dm-purple); border-radius: 999px;
  color: var(--dm-purple); transition: color 0.3s, border-color 0.3s; font-size: 0.85rem; font-weight: 600; background: #fff;
}
.dm-hard-icon { width: 1.05em; height: 1.05em; flex: none; }
.dm-hard--grey { border-color: #c4c3d0; color: var(--dm-muted); }
.dm-hard--coral { border-color: var(--dm-coral); color: var(--dm-coral); }
.dm-hard--wrap { white-space: normal; text-align: left; border-radius: 0.9rem; line-height: 1.2; padding: 0.3rem 0.6rem; }
</style>
