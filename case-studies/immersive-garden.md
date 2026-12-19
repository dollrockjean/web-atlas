---
site: Immersive Garden website (2025 version)
url: https://immersive-garden.com
studio: Immersive Garden (Paris)
award: Awwwards Site of the Day, Jan 7, 2025 (score 8.0); studio profile also reports Site of the Month Jan 2025 (unverified)
sources: [https://www.awwwards.com/case-study-immersive-gardens-new-website.html (accessed 2026-12-19), https://www.awwwards.com/sites/immersive-garden-website (accessed 2026-12-19)]
tags: [portfolio, studio, webgl, three-js, nuxt, bas-relief, ktx2, minimal]
---
# Immersive Garden website (2025)
**One big idea:** A near-monochrome, atmospheric showroom where tactile 3D bas-relief and Roman-numeral menu glyphs make a dense case-study archive feel like one quiet object.

## Concept and story
- The site is a showcase of a decade of projects, built so each case study can go deep.
- Minimal and atmospheric on the surface; a hidden "Backstage" section works like a behind-the-scenes documentary (tool breakdowns, early sketches, design rationale, obstacles, easter eggs).
- The team states that more time went into removing elements than adding them.
- Navigation aim: one-click access to everything without overwhelming the visitor.

## Art direction (type, color, imagery, layout)
- Palette is two values: black and a light grey (#000000 and #c2c2c2 per the Awwwards listing).
- Bas-relief 3D compositions show natural elements and textures, giving a carved, tactile feel.
- Each menu section has its own 3D Roman numeral with unique detailing, acting as a visual anchor.
- Layout elements the jury page highlights: project listing, contact page, content sections, menu transition.

## Motion and interaction language
- Menu transitions and a "rapid scroll" feature are called out as signature elements.
- Subtle animations and micro-interactions reward exploration, especially in Backstage.
- GSAP drives transitions; Lenis handles scroll behavior.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- three.js for WebGL; assets crafted in Blender, Houdini and ZBrush.
- Vue and Nuxt for the interface; Strapi plus Node.js for CMS and API (Awwwards page also lists Contentful, so the exact CMS is unclear); Vercel for deployment and analytics.
- Stated hard problem: realism without heavy GPU or memory use.
- Loading strategy: server-side KTX (GPU-compressed) textures for project assets, channel packing of textures where possible.
- Modular asset workflow with model variants; export automated with gltf-transform plus custom JavaScript and Blender scripts.

## Process and timeline (team size, weeks, steps)
- Team size and duration are not stated in the write-up (unverified).
- Visible steps: concept of a showcase plus Backstage, asset production, pipeline automation for fast iteration, then content structuring per case study.

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: a disciplined two-tone system with high-quality 3D material.
- Usability: one-click navigation and clear structure for lots of content.
- Creativity: bas-relief 3D and numeral glyphs are distinctive without being noisy.
- Content: Backstage exposes process, a strong trust signal for a studio audience.

## Steal this (3-6 concrete, reusable moves a builder can apply)
- Limit the palette to two values and let 3D materials carry richness.
- Ship GPU-compressed (KTX) textures and channel-pack maps to cut memory on image-heavy WebGL pages.
- Automate model export (gltf-transform plus scripts) so variants are cheap to iterate.
- Turn menu items into small 3D glyphs to make navigation a visual motif.
- Add a hidden "behind the scenes" layer to case studies for credibility.
- Treat deletion as design work: audit each element for what it adds.
