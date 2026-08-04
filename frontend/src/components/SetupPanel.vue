<script setup lang="ts">
defineProps<{ topic: string; maxRounds: number; status: string }>()
defineEmits<{
  'update:topic': [string]
  'update:maxRounds': [number]
  start: []
}>()
</script>

<template>
  <div class="setup">
    <input
      :value="topic"
      @input="$emit('update:topic', ($event.target as HTMLInputElement).value)"
      placeholder="输入你的决策议题，如：我该不该裸辞创业"
      :disabled="status === 'running'"
    />
    <label>
      轮数
      <input
        type="number" min="1" max="10"
        :value="maxRounds"
        @input="$emit('update:maxRounds', Number(($event.target as HTMLInputElement).value))"
        :disabled="status === 'running'"
      />
    </label>
    <button @click="$emit('start')" :disabled="!topic || status === 'running'">
      {{ status === 'running' ? '辩论中…' : '开辩' }}
    </button>
  </div>
</template>
