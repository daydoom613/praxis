/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./app/**/*.{js,ts,jsx,tsx}", "./components/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        praxis: {
          primary: "#4F46E5",
          success: "#10B981",
          warning: "#F59E0B",
          danger: "#F43F5E",
        },
      },
    },
  },
  plugins: [],
};
