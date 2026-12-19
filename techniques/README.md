# Web Atlas: techniques (2026-12-19)

Copy-ready recipes for award-level effects. Every code block marked `test=` is re-run by `_test/test-recipes.py LAB_DIR` (headless Firefox, WebGL2, zero console errors, 54 blocks passed 2026-12-19). Anything else says "untested". Looks and tokens: [../../ui-rules.md](../../ui-rules.md), [../../color-type.md](../../color-type.md), [../../motion-timing.md](../../motion-timing.md). Web code quality, a11y, SEO: skill `web-guides`.

| Technique | File | Use when | Cost (perf / a11y) | Stack |
|---|---|---|---|---|
| Smooth scroll (Lenis) | [smooth-scroll.md](smooth-scroll.md) | any long-scroll story site | tiny / skip on reduced motion | vanilla, React, Astro |
| Scroll animation (ScrollTrigger, CSS scroll-driven) | [scroll-animation.md](scroll-animation.md) | pin, scrub, horizontal sections | low-med / reduce motion | vanilla, React |
| Text reveal, kinetic type | [text-reveal.md](text-reveal.md) | hero headlines, statements | low / keep real text for screen readers | vanilla, React |
| Page transitions | [page-transitions.md](page-transitions.md) | multi-page flow, shared-element morph | low / focus and reduced motion | vanilla, Astro, Barba |
| Cursor, magnetic | [cursor-and-magnetic.md](cursor-and-magnetic.md) | desktop polish | low / pointer-fine only | vanilla, React |
| Image and gallery | [image-and-gallery.md](image-and-gallery.md) | portfolios, case studies | med (images) / alt text | vanilla |
| WebGL hero | [webgl-hero.md](webgl-hero.md) | one signature hero | high / static fallback | Three, OGL, R3F |
| Shaders cookbook | [shaders-cookbook.md](shaders-cookbook.md) | noise, grain, displacement, gradients | med-high / reduce time | GLSL |
| 3D product | [3d-product.md](3d-product.md) | product pages, scroll camera | high / text alternative | Three, R3F |
| SVG and morph | [svg-and-morph.md](svg-and-morph.md) | logos, line draw, icons | low | vanilla |
| Loaders, intros | [loaders-and-intros.md](loaders-and-intros.md) | brand moment | med LCP risk / never block content | vanilla |
| Layout and grids | [layout-and-grids.md](layout-and-grids.md) | editorial, bento, asymmetric | none | CSS |
| Typography | [typography-craft.md](typography-craft.md) | pairings, fluid scale, variable axes | font bytes | CSS |
| Color and texture | [color-and-texture.md](color-and-texture.md) | oklch, grain, dark luxury | low (blur costs) / contrast | CSS |
| Micro-interactions | [micro-interactions.md](micro-interactions.md) | buttons, menus, forms | low / ARIA | vanilla, Motion |
| Sound (optional) | [sound-design.md](sound-design.md) | immersive pieces, default off | tiny / mute control | Web Audio |
| Performance for wow | [performance-for-wow.md](performance-for-wow.md) | any heavy site; read before shipping | the budget | all |
| Accessibility with motion | [accessibility-with-motion.md](accessibility-with-motion.md) | always | the rules | all |

## Default stack for award sites in 2026
Astro (or Next if the app needs it) + GSAP + Lenis, plus an optional R3F/Three island that loads on visibility.
- Astro ships zero JS by default and hydrates only islands, so LCP stays under 2.5 s while the hero still gets a WebGL layer.
- GSAP is free (Standard no-charge license, Webflow 2025) including SplitText, MorphSVG, DrawSVG, ScrollTrigger; it is what most winners use, so every tutorial (Codrops) maps to it.
- Lenis is MIT, 3 KB, keeps native scroll, pairs with ScrollTrigger on one ticker.
- Three/R3F only where the idea needs it; OGL (about 29 KB) for a single shader plane.
- CSS first: scroll-driven animations (Baseline since Firefox 159, Oct 2026), same-document View Transitions, container queries, `:has()`, oklch.

Pinned (npm, checked 2026-12-19): gsap 3.15.1, lenis 1.3.32, three 0.187.0, @react-three/fiber 9.8.2 (needs react below 19.4), @react-three/drei 10.7.9, react 19.3.1, ogl 1.0.11, motion 15.0.3, astro 7.5.2, vite 8.4.4, @barba/core 2.10.3, postprocessing 6.39.6.

Starters (both build, zero console errors in headless check): [starters/vite-gsap-lenis](starters/vite-gsap-lenis/README.md) (54 KB JS gz), [starters/astro-gsap-r3f](starters/astro-gsap-r3f/README.md) (54 KB up front, 3D island 262 KB gz only on visible).

Licenses: GSAP no-charge (not for building a competing no-code animation tool), Three/Lenis/Motion/drei MIT, OGL Unlicense, postprocessing Zlib. lygia is Prosperity (non-commercial): reference only, not copied.

Gaps: no tested R3F inside the harness (starter builds cover it), Draco/KTX2 on a real GLB, cross-document view transitions, real reduced-motion emulation. Award site names in files are from memory; verify before quoting.

## More
- `anti-slop.md`: defaults to avoid, plan-then-critique, P0-P3 triage.
- `interface-checklist.md`: MUST/SHOULD/NEVER pass for targets, forms, state, motion and layout.
- Further animation reading (FLIP, springs, Lottie, scroll-driven CSS): see the index in `resources.md` (awesome-web-animation, MDN, web.dev).
