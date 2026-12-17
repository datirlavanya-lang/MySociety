import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: 'static/QuizApp',
    emptyOutDir: true,
    rollupOptions: {
      input: 'frontend/main.jsx',
      output: {
        entryFileNames: 'frontend/main.js',
        assetFileNames: 'frontend/[name][extname]',
      },
    },
  },
})
