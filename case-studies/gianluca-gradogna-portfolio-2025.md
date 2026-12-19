---
site: Gianluca Gradogna Portfolio '25
url: https://gianlucagradogna.com
studio: Gianluca Gradogna (design) with Gabriel Norman (development)
award: Awwwards Site of the Day with Developer Award and Portfolio Honors, Jan 23, 2025; FWA Site of the Day (per Codrops interview)
sources: [https://tympanus.net/codrops/2025/01/30/case-study-gianluca-gradogna-portfolio-25/ (accessed 2026-12-19), https://tympanus.net/codrops/2026/02/27/gabriel-norman-from-gaming-culture-to-high-end-interactive-experiences/ (accessed 2026-12-19)]
tags: [portfolio, personal, nuxt, gsap, typography, infinite-scroll, photography, editorial]
---
# Gianluca Gradogna Portfolio '25
**One big idea:** Two disciplines, design and photography, get two typefaces and two scroll behaviors inside one confident, editorial, deliberately plain system.

## Concept and story
- A Florence-based multidisciplinary designer wanted design and travel photography to read as connected parts of one identity.
- The homepage is an infinite scroll exploring both; a separate horizontal-scroll page gives the photography room.
- Brief: confident, editorial, typography-led, balanced (per the developer's later interview).

## Art direction (type, color, imagery, layout)
- Clean sans inspired by Swiss typography for the design side.
- A different, simpler and more refined face for photography, distinct yet cohesive.
- Color specifics not documented in the sources (unverified).
- Layout leans on visual balance and large imagery over decoration.

## Motion and interaction language
- Animation is kept basic on purpose: position, opacity and clip masks, with easing and timing doing the work.
- Interactions were prototyped in After Effects before development.
- Developer says transitions support the typographic structure and avoid looking "tacky".

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Nuxt.js, GSAP, SCSS.
- A custom scroll system keeps the homepage's looping animations in sync and drives the horizontal photography scroll.
- The Codrops article names no specific performance optimizations (unverified beyond that).
- A search summary mentioned Vue, Three.js, Howler and Rive for this site, but the interview did not confirm them; treat as unverified.

## Process and timeline (team size, weeks, steps)
- Two people: the designer shared the concept; the developer (solo implementer) experimented with the infinite scroll and built the custom scroll logic.
- Several animation approaches were tested and simplified; no dated schedule (unverified).

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: confident type pairing, restraint.
- Usability: seamless scrolling; two scroll modes for two content types.
- Creativity: infinite scroll plus horizontal photography page executed without gimmicks.
- Content: photography and design share one narrative.

## Steal this (3-6 concrete, reusable moves a builder can apply)
- Assign a distinct typeface per content type, then unify with spacing.
- Use infinite scroll for the main reel and a different axis for deep dives.
- Limit motion to position, opacity and clip; tune easing carefully.
- Prototype interactions in After Effects before coding.
- Build a custom scroll controller when loops must stay synchronized.
- Test the simplest motion first; add complexity only if the layout still feels flat.
