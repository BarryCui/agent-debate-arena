import { ref } from 'vue'
import type { Speech, Verdict, WSEvent } from '../types'

export function useDebateSocket() {
  const speeches = ref<Speech[]>([])
  const factCheck = ref<string>('')
  const verdict = ref<Verdict | null>(null)
  const status = ref<'idle' | 'running' | 'done' | 'error'>('idle')
  const error = ref('')

  function reset() {
    speeches.value = []
    factCheck.value = ''
    verdict.value = null
    status.value = 'idle'
    error.value = ''
  }

  async function start(topic: string, maxRounds: number) {
    reset()
    status.value = 'running'
    try {
      // 1. 创建辩论，拿 debate_id
      const resp = await fetch('/api/debate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic, max_rounds: maxRounds }),
      })
      const { debate_id } = await resp.json()
      // 2. 连 WebSocket 收事件流
      const ws = new WebSocket(`ws://${location.host}/ws/debate/${debate_id}`)
      let current: Speech | null = null

      ws.onmessage = (e) => {
        const ev: WSEvent = JSON.parse(e.data)
        switch (ev.type) {
          case 'speaker_start':
            current = {
              speaker: ev.data.speaker,
              name: ev.data.name,
              round: ev.data.round,
              content: '',
              citations: ev.data.citations || [],
            }
            speeches.value.push(current)
            break
          case 'delta':
            if (current) current.content += ev.data.content
            break
          case 'fact_check':
            factCheck.value = ev.data.content
            break
          case 'verdict':
            verdict.value = ev.data
            break
          case 'done':
            status.value = 'done'
            ws.close()
            break
          case 'error':
            status.value = 'error'
            error.value = ev.data.message
            ws.close()
            break
        }
      }
      ws.onerror = () => {
        status.value = 'error'
        error.value = 'WebSocket 连接错误'
      }
    } catch (e: any) {
      status.value = 'error'
      error.value = e?.message || String(e)
    }
  }

  return { speeches, factCheck, verdict, status, error, start, reset }
}
