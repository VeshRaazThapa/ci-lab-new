import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

const api = { "/api": { target: "http://localhost:8000", rewrite: (path: string) => path.replace(/^\/api/, "") } };

export default defineConfig({
  plugins: [react()],
  server: { proxy: api },
  preview: { proxy: api },
  test: { environment: "jsdom" },
});
