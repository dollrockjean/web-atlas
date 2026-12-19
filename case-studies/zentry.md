---
site: Zentry
url: https://zentry.com
studio: Resn
award: Awwwards Site of the Month, September 2024 (per search of the Awwwards SOTM list; exact day unverified)
sources: [https://www.commarts.com/webpicks/zentry (accessed 2026-12-19), https://www.awwwards.com/zentry-case-study.html (case study published 13 Nov 2024; page could not be fetched, only a search snippet was seen, accessed 2026-12-19)]
tags: [brand, game, entertainment, web3, nuxt, vue, dom-only, 3d-masks, typography]
---
# Zentry

**One big idea:** A web3 gaming universe's hub site that gets its depth from DOM-only "portal mask" tricks instead of WebGL.

## Concept and story
- Zentry is a Web3 ecosystem described as a "Metagame Layer", a real-life MMORPG-like network joining games, social platforms, brands, assets and a "Play Economy".
- Audience: gamers, tech-savvy users and crypto-curious visitors.
- The site is a content-heavy entry point to the universe rather than a single story, so each page is an access point.
- A design-director comment on the Awwwards case study stresses an identity that is dynamic and bold with motion built in (snippet only, unverified in full).

## Art direction (type, color, imagery, layout)
- Custom typeface and distinct branding moments carry identity.
- 3D-looking portal masks create depth and are the signature visual.
- Layout balances information with striking visuals so visitors keep exploring.
- Specific palette and grid values are not documented in the sources I could read (unverified).

## Motion and interaction language
- Lively animations and interactive UI components that act as doorways into the universe.
- Transitions between layouts were a priority and had to stay smooth across devices.
- Motion is part of the brand voice, not decoration (per the design director snippet).

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Nuxt and Vue.js with Vite for tooling.
- Built on Resn's proprietary in-house framework, reusing utilities from earlier projects to move faster.
- No WebGL. Effects, including the 3D portal masks, use custom DOM-based techniques.
- Main risk was memory: many pages and CMS-driven components needed careful lifecycle and cleanup to avoid leaks.
- Commonly cited public clones list GSAP, React and Tailwind, but those are unofficial re-creations and do not describe the production build.

## Process and timeline (team size, weeks, steps)
- Only one Resn contact (marketing manager) is named in the sources; team size and schedule are not stated (unverified).
- Approach: reuse framework utilities, build custom masks, then focus on memory and transition stability.

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: a strong identity (type, masks) that makes a crowded web3 category feel distinctive.
- Usability: DOM-based and CMS-driven structure keeps the site navigable and fast on many devices.
- Creativity: depth illusions without a 3D engine are a clever constraint.
- Content: lots of ecosystem content organized as explorable entries.
- Developer point: avoiding WebGL entirely while still looking 3D is the kind of choice Developer juries notice. Score breakdown not retrieved (unverified).

## Steal this
- Fake depth with layered DOM and clip or mask tricks when WebGL is too heavy for a content-rich site.
- Build one reusable internal framework or utility set and carry it across projects.
- Treat memory cleanup as a design requirement on long, CMS-driven sites.
- Give the brand a signature visual device (here the portal mask) and repeat it everywhere.
- Use a custom typeface as the first identity layer before adding effects.
- Make complex ecosystems feel approachable by presenting each area as a doorway.
