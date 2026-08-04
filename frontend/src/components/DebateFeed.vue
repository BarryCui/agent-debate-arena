<script setup lang="ts">
import type { Speech } from '../types'
import MessageBubble from './MessageBubble.vue'

defineProps<{ speeches: Speech[]; factCheck: string; status: string; error: string }>()
</script>

<template>
  <div class="feed">
    <div class="ring">
      <div class="side pro">
        <div class="side-label">正方 · 支持</div>
        <MessageBubble
          v-for="s in speeches.filter((x) => x.speaker === 'proponent')"
          :key="'p' + s.round"
          :speech="s"
        />
      </div>
      <div class="vs">⚔️</div>
      <div class="side con">
        <div class="side-label">反方 · 反对</div>
        <MessageBubble
          v-for="s in speeches.filter((x) => x.speaker === 'opponent')"
          :key="'c' + s.round"
          :speech="s"
        />
      </div>
    </div>

    <div v-if="factCheck" class="fact-check">
      <div class="fc-label">🔍 事实核查报告</div>
      <pre>{{ factCheck }}</pre>
    </div>

    <div v-if="status === 'running'" class="loading">辩论进行中，正反方正在发言…</div>
    <div v-if="error" class="error">⚠️ {{ error }}</div>
  </div>
</template>
