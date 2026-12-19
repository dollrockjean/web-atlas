---
site: GQ & Audemars Piguet: The Extraordinary Lab
url: https://www.awwwards.com/sites/gq-ap-the-extraordinary-lab
studio: Immersive Garden (with Conde Nast, GQ and Audemars Piguet)
award: Awwwards Site of the Month, April 2026 (per Awwwards listing via search; Developer Award page also listed, unverified)
sources: [https://www.awwwards.com/gq-audemars-piguet-the-extraordinary-lab.html (accessed 2026-12-19), https://www.awwwards.com/sites/gq-ap-the-extraordinary-lab (search snippet only, accessed 2026-12-19)]
tags: [campaign, editorial, luxury, product, webgl, three.js, dark, cinematic, timeline, theater.js]
---
# GQ & Audemars Piguet: The Extraordinary Lab

**One big idea:** A podcast conversation about the Audemars Piguet RD#5 watch turned into one scrubbable, cinematic WebGL timeline set in a dark, precise lab.

## Concept and story
- An editorial campaign around the RD#5 watch. The content spine is a podcast-style talk between Jay Balvin and GQ's watch editor Cam Wolf.
- Goal: feel like a film and an engineering lab, not a standard luxury page or product spec sheet.
- The first concept looked like a podcast player; it evolved into a single continuous timeline that carries dialogue, camera, scenes and sound together.
- The brand's research and ultra-thin engineering story is told through environments rather than copy blocks.

## Art direction (type, color, imagery, layout)
- World described as dark, elegant, precise and slightly electric: futuristic without sci-fi cliche.
- Reflective materials, atmospheric lighting, industrial surfaces, huge projections and layered interface elements.
- Silhouettes of the two hosts are projected inside scenes, so the speakers exist in the space.
- Visuals serve the story and product instead of decorating; exact typefaces and hex values are not given in the write-up (unverified).

## Motion and interaction language
- One timeline, controlled by scroll or drag, drives camera moves, scene changes, dialogue sync, transitions, environmental changes, effects and audio.
- Audio is treated as navigation: fades, pauses and sync adapt to scrubbing so playback never sounds sped-up or broken.
- Theater.js was used so designers and developers could author timing live inside the actual experience.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- HTML, CSS, JavaScript with Three.js, Theater.js and GSAP.
- 3D in Blender with PBR and HDR lighting; custom shaders; billboard and planar reflections; parallax mapping to fake depth cheaply.
- Scroll-synced timelines plus drag navigation.
- Performance target: smooth 60 FPS on older phones such as iPhone 11 and 12.
- AI tools were tried for the host silhouettes but results were inconsistent, so final work stayed with traditional 3D, art direction and compositing.

## Process and timeline (team size, weeks, steps)
- About three and a half months of development.
- Team of roughly ten covering creative direction, interaction design, WebGL, technical direction, 3D, rendering, shaders, motion and sound integration.
- Steps: podcast-interface concepts, pivot to one timeline, in-browser motion authoring with Theater.js, performance tuning for older devices.

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: a coherent dark, reflective world that matches a precision-watch brand.
- Usability: one interaction model (scroll or drag) for everything, with audio that stays coherent.
- Creativity: a conversation turned into a spatial film you scrub, not a player widget.
- Content: a real editorial asset (the interview) is the backbone, so the tech serves substance.
- Jury scores for this site were not retrieved (unverified).

## Steal this
- Put the whole story on one master timeline so scroll, audio, camera and copy cannot drift apart.
- Author motion in-engine with a tool such as Theater.js so designers tweak live rather than via tickets.
- Cheap depth tricks (planar reflections, parallax mapping) beat full real-time realism on mobile.
- Make audio scrub-safe: fade and re-sync instead of pitch-shifting when users drag.
- Set a device floor (here, iPhone 11/12 at 60 FPS) at the start and test against it.
- Place speakers or subjects as projected silhouettes to add presence without costly character rigs.
