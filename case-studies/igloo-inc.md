---
site: Igloo Inc
url: https://www.igloo.inc
studio: Abeto (with Bureaux as the creative partner and client-side art supplier)
award: Awwwards Site of the Year 2024 and Developer Site of the Year 2024 (Annual Awards 2024; exact announcement date unverified)
sources: [https://awwwards.com/igloo-inc-case-study.html (accessed 2026-12-19), https://www.awwwards.com/annual-awards-2024/site-of-the-year (search snippet only, accessed 2026-12-19)]
tags: [brand, corporate-landing, webgl, three.js, procedural, particles, sound, soty]
---
# Igloo Inc

**One big idea:** A three-section corporate landing page turned into a cold, crystalline WebGL world where every portfolio project is a unique block of procedurally grown ice.

## Concept and story
- Client is Igloo Inc, the parent company of Pudgy Penguins. The job was a landing page that presents its portfolio projects through simple scroll navigation while staying inside brand guidelines.
- Bureaux brought moodboards, renders, 3D assets and a content outline; Abeto owned interaction, shaders and build.
- Only three sections exist, so the real brief became: keep people engaged while they scroll. The answer was density of interaction, not more content.
- The team worried that an outdoor opening would clash with the brand's futuristic tone, so they added a tech-flavoured intro instead.

## Art direction (type, color, imagery, layout)
- Palette and mood come from ice, frost and glow: cold blues and whites with luminous particles.
- Imagery is mostly real-time 3D. Even the UI is drawn in WebGL, not HTML.
- Layout is a vertical journey: intro, ice-block showcase, then a particle "links" finale in the footer.
- Each project is an ice-encased object. A single shared block made projects feel samey while scrolling, so each got its own shape and crystal pattern.

## Motion and interaction language
- Scene transitions stack chromatic aberration, a tech-style displacement and a frost effect. Chromatic aberration was discovered by accident during experiments and then kept because it suited the look.
- Particles in the footer swirl into different shapes depending on which external link is hovered. Their colour reacts to speed, and they glow as they re-form.
- Music and effects supplied by Bureaux are synced to particle movement, so sound is part of the choreography.
- Glitch and text-scramble effects are shader-based and used as the brand's UI accent.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Code: Three.js, three-mesh-bvh, Svelte, GSAP, Vite, vanilla JavaScript. 3D: Houdini, Blender. Design: Figma, Photoshop, Affinity Photo. Sound edit: DaVinci Resolve.
- Ice growth: a procedural algorithm simulates crystal formation inside a base shape (cube, cylinder). Chosen over hand modelling for time and for reuse on future projects.
- Particle shapes: volume data (VDB) is exported through a custom exporter into a web-friendly format and compressed to less than a typical web image.
- UI in WebGL: glitches are cheap shader effects that avoid CSS clipping and masking cost; text scrambles offset an SDF texture instead of changing DOM text, which avoids repeated style recalculation.
- The intro is rendered live from code and shaders, keeping file weight tiny and edits instant.
- Other tooling: a fluid simulation, geometry exporters, background asset loading and shader pre-compilation to shorten first load.

## Process and timeline (team size, weeks, steps)
- Started from grey mockups and sketches to map the journey, key interactions and navigation.
- Hard-to-explain moments (for example the camera path into the footer particles) were shown as untextured "previs" animations.
- Design and development ran in parallel in the browser, with custom tools for live shader, texture and model tweaks. Performance was measured throughout so low-end devices stayed smooth.
- Team size and number of weeks are not stated in the write-up (unverified).

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: a single coherent material idea (ice) carried by lighting, particles and type effects. Stated jury remark per a search summary: immersive 3D with easy-to-follow scroll (secondary, unverified wording).
- Usability: only scroll and hover are needed; the content is three sections, so nothing is hidden.
- Creativity: procedural ice, VDB-driven particle morphs, and WebGL-rendered UI are all uncommon on a corporate page.
- Content: the portfolio is shown as objects rather than a list, so the content is the experience.
- Developer award angle: aggressive asset compression, background loading and shader precompile.

## Steal this
- When a page has few sections, spend the budget on interaction depth per section, not extra sections.
- Make repeated items distinct with a generator (procedural variation) instead of modelling each by hand.
- Preview tricky camera or transition moments as untextured previs before committing to art.
- Compress volumetric or particle data with a custom exporter so a hero effect weighs less than a photo.
- Render UI text effects in SDF/WebGL when you need scramble or glitch, to dodge DOM style recalculation.
- Treat a happy accident (here, chromatic aberration) as a brand device and apply it consistently.
