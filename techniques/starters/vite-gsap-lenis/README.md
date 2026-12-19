# vite-gsap-lenis

Vanilla Vite + GSAP (ScrollTrigger, SplitText) + Lenis. Pinned: vite 8.4.4, gsap 3.15.1, lenis 1.3.32.

    npm install
    npm run dev       # http://localhost:5207
    npm run build     # -> dist/ (about 54 kB JS gzip)
    npm run preview

- `index.html`: semantic hero + 3 sections; `data-split` / `data-scrub` mark animated elements.
- `src/main.js`: entry; imports CSS and starts motion.
- `src/motion.js`: Lenis on gsap.ticker (lagSmoothing(0)), SplitText line-mask reveal, scrubbed box.
  All inside gsap.matchMedia, so prefers-reduced-motion users get static content.
- `src/style.css`: custom properties, fluid clamp() type, oklch palette, grain, text-wrap: balance.
  Fonts: system-ui only; add a self-hosted @font-face (font-display: swap) when you have one.
- Loader is a CSS-only overlay over already-painted content, so it never blocks LCP.
- Note: GSAP is free including SplitText as of 3.13+; check the license for your use.
