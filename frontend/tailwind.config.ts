import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        obsidian: "#090D16",
        panel: "#111827",
        emeraldPitch: "#10B981",
        turf: "#064E3B",
        cyanTactical: "#38BDF8",
        amberWarn: "#F59E0B",
        crimsonRisk: "#EF4444",
      },
      fontFamily: {
        sans: ["Inter", "Space Grotesk", "system-ui", "sans-serif"],
        mono: ["JetBrains Mono", "ui-monospace", "monospace"],
      },
    },
  },
  plugins: [],
};

export default config;
