<script setup lang="ts">
import { ref } from 'vue'
import SetupPanel from '../components/SetupPanel.vue'
import DebateFeed from '../components/DebateFeed.vue'
import VerdictCard from '../components/VerdictCard.vue'
import { useDebateSocket } from '../composables/useDebateSocket'

const { speeches, factCheck, verdict, status, error, start } = useDebateSocket()
const topic = ref('我该不该裸辞创业')
const maxRounds = ref(2)

function onStart() {
  start(topic.value, maxRounds.value)
}
</script>

<template>
  <div class="arena">
    <header class="arena-header">
      <h1>🥊 Agent 辩论擂台</h1>
      <p>多智能体对抗 · 事实核查 · 裁判裁决</p>
    </header>

    <SetupPanel
      v-model:topic="topic"
      v-model:maxRounds="maxRounds"
      :status="status"
      @start="onStart"
    />

    <DebateFeed
      :speeches="speeches"
      :fact-check="factCheck"
      :status="status"
      :error="error"
    />

    <VerdictCard v-if="verdict" :verdict="verdict" />
  </div>
</template>
