<script setup lang="ts">
import type { Speech } from '../types'
defineProps<{ speech: Speech }>()
</script>

<template>
  <div class="bubble" :class="speech.speaker">
    <div class="bubble-round">第 {{ speech.round }} 轮</div>
    <div class="bubble-content">{{ speech.content }}</div>
    <div v-if="speech.citations.length" class="citations">
      <span>证据引用：</span>
      <a v-for="(c, i) in speech.citations" :key="i" :href="c" target="_blank" rel="noopener">[{{ i + 1 }}]</a>
    </div>
  </div>
</template>
