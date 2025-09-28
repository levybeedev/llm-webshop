/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      colors: {
        background: '#ffffff',
        foreground: '#030213',
        card: '#ffffff',
        border: 'rgba(0, 0, 0, 0.1)',
        primary: '#030213',
        danger: '#D4183D',
        muted: '#666666',
        input: '#f9f9f9',
        placeholder: '#999999',
      },
      boxShadow: {
        'dialog': '0px 10px 38px -10px rgba(22, 23, 24, 0.35), 0px 10px 20px -15px rgba(22, 23, 24, 0.2)',
      }
    },
  },
  plugins: [],
}
