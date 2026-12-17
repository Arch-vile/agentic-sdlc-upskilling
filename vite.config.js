import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// strictPort: a busy port fails loudly instead of moving to a URL the README doesn't mention.
export default defineConfig({
  plugins: [react()],
  server: {
    port: Number(process.env.PORT) || 8000,
    strictPort: true,
  },
});
