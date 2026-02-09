import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      screens: {
        'mobile': '375px',
        'tablet': '768px',
        'desktop': '1024px',
      },
      colors: {
        'blue-shine': '#0096FF',
        'blue-glow': '#00C8FF',
        'blue-dark': '#0064C8',
        'black-bg': '#000000',
        'black-card': '#0A0A14',
      },
      backgroundImage: {
        'gradient-radial': 'radial-gradient(var(--tw-gradient-stops))',
        'gradient-conic':
          'conic-gradient(from 180deg at 50% 50%, var(--tw-gradient-stops))',
        'gradient-blue': 'linear-gradient(135deg, #0096FF, #0064C8)',
      },
      boxShadow: {
        'blue-glow': '0 4px 15px rgba(0, 150, 255, 0.4)',
        'blue-glow-lg': '0 8px 32px rgba(0, 150, 255, 0.3)',
      },
    },
  },
  plugins: [],
}
export default config
