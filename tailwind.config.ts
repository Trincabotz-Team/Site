import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "#08090C",
        surface: "#0F1117",
        "surface-raised": "#161922",
        "surface-border": "#232836",
        primary: {
          DEFAULT: "#EC3136", // Trincabotz combat red
          hover: "#FF474C",
          dim: "rgba(236, 49, 54, 0.15)",
        },
        electric: {
          DEFAULT: "#00F0FF", // Telemetry / sensor cyan
          hover: "#4DF4FF",
          dim: "rgba(0, 240, 255, 0.15)",
        },
        titanium: {
          100: "#F0F2F5",
          200: "#D3D7DF",
          300: "#9BA3AF",
          400: "#606775",
          500: "#383E4B",
          600: "#222731",
          700: "#181B22",
        },
      },
      fontFamily: {
        sans: ["var(--font-inter)", "sans-serif"],
        display: ["var(--font-orbitron)", "sans-serif"],
        mono: ["var(--font-jetbrains)", "monospace"],
      },
      keyframes: {
        pulseSlow: {
          "0%, 100%": { opacity: "1" },
          "50%": { opacity: "0.4" },
        },
        scanner: {
          "0%": { transform: "translateY(-100%)" },
          "100%": { transform: "translateY(1000%)" },
        },
      },
      animation: {
        pulseSlow: "pulseSlow 4s ease-in-out infinite",
        scanner: "scanner 3s linear infinite",
      },
    },
  },
  plugins: [],
};
export default config;
