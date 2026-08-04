import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// dev 模式下把 /api 与 /ws 代理到后端，避免跨域
export default defineConfig({
  plugins: [vue()],
  server: {
    host: true,
    port: 5173,
    proxy: {
      '/api': 'http://127.0.0.1:8000',
      '/ws': { target: 'ws://127.0.0.1:8000', ws: true },
    },
  },
})
