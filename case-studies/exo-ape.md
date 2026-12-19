---
site: Exo Ape
url: https://exoape.com
studio: Exo Ape (Netherlands)
award: Awwwards Site of the Month, May 2022 (announced Jun 21, 2022)
sources: [https://awwwards.com/exo-ape-wins-site-of-the-month-may-2022.html (accessed 2026-12-19)]
tags: [portfolio, studio, nuxt, gsap, headless-cms, image-sequence, editorial]
---
# Exo Ape
**One big idea:** A studio site that treats client work as the hero and uses a space-flavored, CGI-driven origin story to give the brand a personality without drowning the case studies.

## Concept and story
- The core tension was showing client work while still building an identity for the studio itself.
- The site doubles as a tribute to clients: each case study gets custom assets and bespoke animation.
- A story page explains where the studio's name comes from through short CGI chapters (3D by Holographik).
- Abstract shapes stand for curiosity, exploration and creativity, borrowing space physics: orbiting, gravity, push and pull, radiating glow.
- The team says the portfolio took a couple of years and most early versions were thrown away.

## Art direction (type, color, imagery, layout)
- Goal: timeless but contemporary. Strong photography plus Lausanne, a Helvetica-inspired sans.
- Very large header images on the homepage and every case study give a magazine feel.
- Traditional editorial layout mixed with modern motion; small micro-interactions stitch the pages together.
- Color is left mostly to the imagery (palette details unverified).

## Motion and interaction language
- Motion was prototyped early in low-fidelity form (After Effects studies, storyboards built from plain shapes) so UX, design and dev agreed on flow before polish.
- The story page runs on video plus scroll-driven image sequences drawn to canvas.
- Work page transitions use a grid overview that also tells the user which direction they are moving.
- Late polish pass focused on easing, textures and lighting rather than adding new effects.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Nuxt on the front end, chosen for route-based transitions and an app-like feel.
- Storyblok headless CMS with reusable components so editors can compose flexible layouts.
- CSS keyframes plus GSAP for animation; Figma, Photoshop, After Effects in the design chain.
- Vercel hosting: publishing in Storyblok fires a webhook that builds a static site and deploys it.
- Performance: nuxt/image and Storyblok's image service deliver next-gen formats per device; assets come off an AWS-backed CDN; load time was monitored closely because the site is media heavy.

## Process and timeline (team size, weeks, steps)
- Credited core team of four plus a 3D partner: art director/visual design, motion and UX, two front-end developers, Holographik for 3D.
- Multi-year, iterative effort with many discarded versions; no week-level schedule published (unverified).
- Order of work: motion concepts and storyboards, then design, then build, then a final easing/lighting pass.

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: restrained type and large photography make a confident editorial system.
- Usability: transitions with a sense of direction and a grid overview help orientation; static builds keep it fast.
- Creativity: the CGI story chapters and space-physics metaphor make an agency site memorable.
- Content: each case study has its own custom assets and animation, so the work is shown in depth.

## Steal this (3-6 concrete, reusable moves a builder can apply)
- Prototype motion with grey-box storyboards before any visual design is final.
- Use scroll-scrubbed image sequences on canvas when you need cinematic 3D without a runtime 3D engine.
- Give the grid overview and the case study views a shared transition so users keep their bearings.
- Pair a headless CMS webhook with static generation for editor freedom and fast delivery.
- Invent one small physical metaphor (here, orbit and gravity) and reuse it across all micro-interactions.
- Save a dedicated late pass for easing and lighting; it is cheaper than adding features.
