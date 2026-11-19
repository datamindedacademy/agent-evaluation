<script setup lang="ts">
// Recap slide: the loop with this section's station lit on the right, three numbered recall lines on the left, each with a miniature of the diagram the section showed (slots t1, t2, t3, inline SVG on a 200 x 80 box, class "dg"), and the trade-off strip (slot trade) at the last click. n is the click count ($clicks); the page has clicks: 4.
defineProps<{ uid: string, loop: 'broken' | 'why' | 'fix' | 'better', part?: 'test' | 'grader', rows: [string, string][], n: number }>()
</script>

<template>
  <div class="rc">
    <div class="rc-main">
      <div class="rc-list">
        <div v-for="(r, i) in rows" :key="i" v-click="i + 1">
          <div class="rc-row" :class="{ 'rc-now': n === i + 1 }">
            <div class="rc-num">{{ i + 1 }}</div>
            <div class="rc-thumb"><slot :name="`t${i + 1}`" /></div>
            <div class="rc-text"><span class="font-bold">{{ r[0] }}</span><span v-if="r[1]" class="rc-tail">{{ r[1] }}</span></div>
          </div>
        </div>
      </div>
      <div class="rc-loop"><EvalLoop :uid="uid" compact :current="loop" :part="part" /></div>
    </div>
    <div v-click="4" class="rc-trade">
      <div class="rc-cap">TRADE-OFF</div>
      <div class="rc-trade-body"><slot name="trade" /></div>
    </div>
  </div>
</template>

<style>
.rc-main { display: grid; grid-template-columns: 1fr 17rem; gap: 1rem; align-items: start; }
.rc-list { display: flex; flex-direction: column; gap: 0.6rem; }
.rc-row { display: flex; align-items: center; gap: 1rem; font-size: 1.4rem; line-height: 1.25; color: var(--dm-navy); }
.rc-num { flex: none; width: 2.3rem; height: 2.3rem; border-radius: 999px; display: flex; align-items: center; justify-content: center; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 1.1rem; transition: background 0.3s; }
.rc-now .rc-num { background: var(--dm-purple); }
.rc-thumb { flex: none; width: 11rem; height: 4.4rem; border-radius: 0.6rem; background: var(--dm-surface); border: 2px solid transparent; display: flex; align-items: center; justify-content: center; transition: border-color 0.3s, background 0.3s; }
.rc-now .rc-thumb { background: #fff; border-color: var(--dm-purple); }
.rc-thumb svg { width: 100%; height: 100%; }
.rc-tail { color: var(--dm-navy); opacity: 0.75; }
.rc-loop { align-self: center; }
.rc-loop svg { width: 100%; height: auto; display: block; }
.rc-trade { margin-top: 1rem; padding: 0.6rem 1.4rem 0.8rem; border-radius: 0.75rem; background: var(--dm-navy); color: #fff; }
.rc-cap { font-family: 'DM Sans', Arial, sans-serif; font-weight: 700; font-size: 0.85rem; letter-spacing: 0.08em; color: var(--dm-lilac); }
.rc-trade-body { margin-top: 0.2rem; font-size: 1.25rem; font-weight: 700; }
.rc-trade-body .rc-dim { font-weight: 400; color: var(--dm-lilac); }
.rc-trade-body .rc-pair { display: flex; align-items: center; gap: 1rem; }
.rc-trade-body .rc-pair + .rc-pair { margin-top: 0.4rem; }
.rc-trade-body .rc-x { color: var(--dm-authentic); }
</style>
