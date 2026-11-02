// Builds the site to one self-contained dist/index.html: scripts, styles, fonts and images inlined,
// so the preview satisfies the contract's single-file clause while using library components.
import { fileURLToPath, URL } from "node:url";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";
import { defineConfig } from "vite";
import { viteSingleFile } from "vite-plugin-singlefile";

export default defineConfig({
  plugins: [react(), tailwindcss(), viteSingleFile()],
  resolve: { alias: { "@": fileURLToPath(new URL("./src", import.meta.url)) } },
  build: { assetsInlineLimit: 100_000_000, chunkSizeWarningLimit: 100_000_000 },
});
