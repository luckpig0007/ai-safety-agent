import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// /api 代理到后端 8000，前端 5173。对应 backend/app/main.py。
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
