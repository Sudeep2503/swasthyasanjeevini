/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', 'sans-serif'],
      },
      colors: {
        nexus: {
          bg: '#f4f7fb',
          border: '#e2e8f0',
          blue: '#2563eb',
          softBlue: '#eff6ff',
          textNavy: '#0f172a',
          textSlate: '#64748b',
          redBg: '#fef2f2',
          redBorder: '#fecaca',
          redText: '#dc2626'
        }
      }
    },
  },
  plugins: [],
}
