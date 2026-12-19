---
site: Studiogusto (2023 redesign)
url: https://www.studiogusto.com
studio: Studiogusto
award: Awwwards Site of the Day with Developer Award, May 3, 2023
sources: [https://tympanus.net/codrops/2023/04/25/case-study-studiogusto/ (accessed 2026-12-19), https://www.awwwards.com/studiogusto/ (accessed 2026-12-19)]
tags: [studio, agency, webgl, react-three-fiber, nextjs, gooey, page-transition, strapi]
---
# Studiogusto (2023)
**One big idea:** One shader language, a gooey, liquid blend of cursor, logo and video, reused from hero to page transition to footer so a culture-first agency feels alive.

## Concept and story
- Redesign aimed to better reflect the agency's values and show its expertise.
- The agency presents itself as culture-first, building products, brands and experiences, so personality in the interface is the message.
- A tiny detail sells it: the favicon "falls asleep" after a few seconds of inactivity.

## Art direction (type, color, imagery, layout)
- The Codrops write-up focuses on interaction, not type or color (art direction details unverified).
- Visual identity is carried by the logo, video showreel and color-coded pages; each page has a default color used in transitions.

## Motion and interaction language
- Hero: a react-three-fiber shader blends cursor, logo and showreel; the logo is split across color channels to drive a blurred "sticky" hover.
- Page transition: a WebGL circle in the next page's color expands, then a hole grows from the mouse position to reveal the new page.
- Awards carousel: blurred balls follow a path with GSAP; a contrast cut turns them gooey.
- Team grid: WebGL cards stretch their UVs by distance on hover with chromatic aberration.
- Footer logo distorts with mouse speed; links get an SVG stroke that orbits on hover.
- Lots of small scroll animations via GSAP and Lenis.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Next.js, React, react-three-fiber, GSAP, Lenis.
- Strapi headless CMS (moved off WordPress); media in S3 behind CloudFront.
- Next.js exported statically for speed; media offloaded to a CDN for scalability.
- The gooey look is a blur plus threshold contrast technique, prototyped from a Shadertoy-style demo.

## Process and timeline (team size, weeks, steps)
- Started in autumn 2022; client delays pushed launch; live a few weeks before the April 2023 article.
- Team members and roles are not named in the write-up; revisions were numerous.

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Creativity and Design: a consistent shader vocabulary rather than one-off effects.
- Usability: the transition reveals from the click point, keeping spatial continuity.
- Developer award: sophisticated WebGL integrated into a conventional, CMS-driven site.
- Content: showreel, team and awards are all treated as interactive objects.

## Steal this (3-6 concrete, reusable moves a builder can apply)
- Reveal page transitions from the pointer position so the click feels causal.
- Reuse a single blur-then-threshold shader trick across hero, carousel and footer.
- Distort UVs by mouse distance or speed for cheap, readable hover feedback on image grids.
- Statically export Next.js and push media to S3 plus a CDN to keep WebGL pages quick.
- Add one hidden delight (the sleeping favicon) per site; it gets shared.
