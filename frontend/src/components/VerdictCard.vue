<script setup lang="ts">
import type { Verdict } from '../types'
defineProps<{ verdict: Verdict }>()

const winnerName = (w: string) =>
  (({ proponent: '🫅 正方胜', opponent: '🫅 反方胜', tie: '🤝 平局' } as Record<string, string>)[w] || w)
</script>

<template>
  <div class="verdict">
    <h2>⚖️ 裁判裁决</h2>
    <div class="verdict-winner" :class="verdict.winner">{{ winnerName(verdict.winner) }}</div>

    <div class="confidence">
      <span>置信度</span>
      <div class="bar"><div class="fill" :style="{ width: verdict.confidence + '%' }"></div></div>
      <span>{{ verdict.confidence }}%</span>
    </div>

    <div class="points">
      <div class="point pro">
        <h4>正方核心论点</h4>
        <ul><li v-for="(p, i) in verdict.pro_points" :key="i">{{ p }}</li></ul>
      </div>
      <div class="point con">
        <h4>反方核心论点</h4>
        <ul><li v-for="(p, i) in verdict.con_points" :key="i">{{ p }}</li></ul>
      </div>
    </div>

    <div class="risks">
      <h4>⚠️ 决策风险</h4>
      <ul><li v-for="(r, i) in verdict.risks" :key="i">{{ r }}</li></ul>
    </div>

    <div class="advice">💡 {{ verdict.advice }}</div>
  </div>
</template>
