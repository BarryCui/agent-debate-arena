export type Speaker = 'proponent' | 'opponent' | 'fact_checker' | 'judge'

export interface WSEvent {
  type: 'speaker_start' | 'delta' | 'speaker_end' | 'fact_check' | 'verdict' | 'done' | 'error'
  data: any
}

export interface Speech {
  speaker: Speaker
  name: string
  round: number
  content: string
  citations: string[]
}

export interface Verdict {
  winner: string
  confidence: number
  pro_points: string[]
  con_points: string[]
  risks: string[]
  advice: string
}
