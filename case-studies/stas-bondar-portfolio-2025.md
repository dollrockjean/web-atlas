---
site: Stas Bondar Portfolio '25
url: https://stabondar.com
studio: Stas Bondar (solo, with Den Potapov credited)
award: Awwwards Site of the Day, Feb 14, 2025 (7.38); GSAP Site of the Week and Site of the Month (per Codrops/Awwwards case study)
sources: [https://tympanus.net/codrops/2025/03/25/stas-bondar-25-the-code-techniques-behind-a-next-level-portfolio/ (accessed 2026-12-19), https://www.awwwards.com/case-study-stas-bondar-25.html (accessed 2026-12-19, search snippet only), https://www.awwwards.com/sites/stas-bondar-portfolio-website (accessed 2026-12-19, search snippet only)]
tags: [portfolio, personal, gsap, astro, three-js, dithering, matter-js, barba]
---
# Stas Bondar Portfolio '25
**One big idea:** A creative developer's portfolio that proves its thesis by being a catalogue of animation techniques, unified by a retro ordered-dither image treatment.

## Concept and story
- Goal: show what animation and interaction can do in web development, with the site itself as the demo.
- More than a year of planning and iteration, built in evenings and weekends; launched around January 2025.
- Many scenarios were built, thrown away and rebuilt when results fell short.
- Moved off Webflow to Astro once Webflow was mostly acting as a static HTML generator for hand-written code.

## Art direction (type, color, imagery, layout)
- A Bayer-matrix ordered-dither shader on most images and video gives a playful retro feel that stays restrained.
- Hover swaps media between dithered and full color.
- Multi-column case grid; a 3D cube for awards; an "about" block whose text breaks apart physically.
- Exact fonts and palette are not covered in the write-up (unverified).

## Motion and interaction language
- GSAP SplitText for character/line reveals, ScrollTrigger for scroll-linked effects, Draggable with inertia, Flip for grid-thumbnail-to-hero transitions, MorphSVG on one case study.
- Matter.js turns each character of the "about" text into a physics body that falls on scroll.
- Thumbnails distort in a fragment shader according to scroll velocity.
- Section titles scramble in on section change; project images drift at slightly randomized parallax rates.
- The awards cube is pure CSS 3D transforms driven by GSAP, reacting to scroll and mouse.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Astro (static-first, partial hydration), GSAP plus plugins, Three.js with custom GLSL, Barba.js transitions, Matter.js, Lenis.
- gsap.quickTo reuses tweens for continuous mouse/scroll updates instead of spawning new ones.
- Scrubbed rather than time-based animation for continuous input.
- Case-study 3D modules loaded with dynamic import so they cost nothing until visited.
- Text split only where needed; a small custom event emitter coordinates modules.

## Process and timeline (team size, weeks, steps)
- Essentially solo with one credited collaborator; about a year of part-time work, launch Jan 2025, write-ups Mar-Apr 2025.
- Steps: prototype effects, discard weak ones, port from Webflow to Astro, replace hand-keyed animation with GSAP code.

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Creativity: physics text and shader distortion feel inventive but coherent.
- Design: one unifying treatment (dither) ties disparate case media together.
- Usability: Flip transitions preserve context between grid and detail.
- Content: the build explains itself, which suits a developer's pitch.

## Steal this (3-6 concrete, reusable moves a builder can apply)
- Pick one image filter (dither, grain, duotone) and apply it site-wide to unify mixed media.
- Use quickTo for pointer-driven effects to avoid tween garbage.
- Lazy-import heavy 3D per route instead of bundling everything.
- Use Flip for thumbnail-to-hero transitions.
- Make a physics moment (falling text) once, not everywhere.
- Choose Astro when the site is mostly static with islands of JS.
