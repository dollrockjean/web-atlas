# astro-gsap-r3f

Astro + GSAP/Lenis client script + lazy React Three Fiber island.
Pinned: astro 7.5.2, @astrojs/react 7.1.10, react/react-dom 19.3.1 (r3f 9.8.2 needs <19.4),
three 0.187.0, @react-three/fiber 9.8.2, @react-three/drei 10.7.9, gsap 3.15.1, lenis 1.3.32.

    npm install
    npm run dev       # http://localhost:5208
    npm run build     # -> dist/
    npm run preview

- `astro.config.mjs`: registers the React integration.
- `src/pages/index.astro`: page; `<Hero3D client:visible />` hydrates only when scrolled into view.
- `src/components/Hero3D.jsx`: torus knot, MeshTransmissionMaterial, dpr [1,2], frameloop="demand"
  (Float/drei invalidate as needed); CSS poster sits behind the canvas as fallback.
- `src/scripts/motion.js` + `main.js`: Lenis via gsap.ticker, SplitText reveal, scrub, matchMedia.
- `src/styles/global.css`: tokens, fluid type, oklch, grain, loader.
- Page transitions: add `<ClientRouter />` from `astro:transitions` in head, then run initMotion on
  `astro:page-load` and revert the previous matchMedia on `astro:before-swap`.
- Hero3D chunk is about 260 kB gzip but loads only on visibility; it is not in the LCP path.
