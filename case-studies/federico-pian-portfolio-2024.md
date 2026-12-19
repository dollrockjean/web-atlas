---
site: Federico Pian Portfolio 2024
url: https://www.federicopian.com
studio: Federico Pian / Overpx Studio (solo)
award: Awwwards Site of the Day, Sep 28, 2024 (7.31)
sources: [https://tympanus.net/codrops/2024/10/02/case-study-federico-pian-portfolio-2024/ (accessed 2026-12-19), https://www.awwwards.com/sites/federico-pian-portfolio-2024 (accessed 2026-12-19)]
tags: [portfolio, personal, nuxt, gsap, flip, splitText, tresjs, shader, keyboard]
---
# Federico Pian Portfolio 2024
**One big idea:** A one-person, geometry-first portfolio where diagonal clip reveals and Flip-based route transitions make every page change feel like one continuous move.

## Concept and story
- A personal home after years without one (he blogged 2008-2014); a solo challenge covering moodboard, design and code.
- He took the Obys course on Awwwards before designing to sharpen his approach.
- Emphasis on smooth, uninterrupted navigation with no dead pauses between pages.

## Art direction (type, color, imagery, layout)
- Geometry, especially circles, plus precision and cleanliness; two reference images from a mood source shaped it.
- The diagonal is a recurring motif that leaks into the text animation.
- Colors live in a JSON file (RGB) and switch via a theme toggle; the Awwwards page lists a theme switch among its highlights.

## Motion and interaction language
- Transitions differ by source and destination route; GSAP Flip handles project-to-project moves, with border radius tweened from 20rem to 2rem on desktop.
- clipTitle: a custom SplitText effect animating clip-path per character with diagonal movement (horizontal only on the homepage); defaults around 0.8s, power3.out, 0.05 stagger.
- Mouse trail adapted from a Codrops playground; project-list scroll effect adapted from a GSAP pen.
- A Newton's-cradle 404 with randomly colored shader; sine-style UI sounds.
- Fully keyboard-navigable: digits open projects, right arrow advances.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Nuxt 3 static generation, GSAP with Flip and SplitText, TresJs (declarative Three.js in Vue), Tailwind, Pinia. No CMS; content in one JSON file.
- Background shader: 3D simplex noise drives alpha, a mouse-reactive circular mask shapes it.
- Flip state stored in a Nuxt composable so the incoming page can reuse it.
- Split-text guarded by a class marker to avoid double splitting; will-change: transform only during animation.
- No benchmark numbers published.

## Process and timeline (team size, weeks, steps)
- Solo: ideation, moodboard, design, development. Duration not stated (unverified).

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: a consistent geometric and diagonal grammar.
- Usability: persistent, direction-aware transitions and keyboard shortcuts.
- Creativity: detail features (404, theme switch, loader) listed as highlights by Awwwards.
- Content: lean project set, easy to scan.

## Steal this (3-6 concrete, reusable moves a builder can apply)
- Store the Flip state in a shared composable/store so the next route picks up where the last left off.
- Define one signature reveal (diagonal clip) and reuse it across all headings.
- Skip a CMS for a small portfolio: one JSON file is faster and simpler.
- Add keyboard shortcuts for project navigation.
- Animate will-change only while animating.
- Make the 404 a showpiece.
