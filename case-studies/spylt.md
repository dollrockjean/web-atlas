---
site: SPYLT
url: https://www.spylt.com
studio: Tubik Studio (UI/UX Diana Krupa, Vlad Taran, Anton Morozov; illustration Arthur Avakyan; motion Andriy Drobovych; front-end Ivan Shvindin; PM Nick Zhuravlov)
award: Awwwards Site of the Day and E-Commerce Honors (dates not given in the source; Awwwards SOTM claim not found); Good Design Award recognition (date unverified)
sources: [https://tubikstudio.com/blog/spylt-case-study/ (accessed 2026-12-19)]
tags: [brand, product, ecommerce, webflow, gsap, scroll, colorful, microinteraction]
---
# SPYLT

**One big idea:** A scroll that behaves like pouring a drink: each section is a short story, and the page background changes like flavors.

## Concept and story
- E-commerce site for SPYLT, a high-protein milk drink with caffeine. It sells the product and the personality at once.
- Existing brand identity was reused as is; the project added no rebrand, only a way to bring existing assets alive.
- Sections run intro, flavors, benefits, video, reviews, store locator, each with its own mini arc.
- Community programs (Chug Club, Dairy Dealers, Student Marketing, SPYLT Academy) each have a sign-up flow.
- Research began with a Pinterest board of posters and a set of reference sites.

## Art direction (type, color, imagery, layout)
- Flavor colours are the navigation: chocolate brown, strawberry pink, vanilla beige. Backgrounds change on scroll like a palate cleanser.
- Headline treatment is oversized and saturated, shown at full width rather than trimmed.
- Imagery: product gallery, promo-style video, friendly custom icons in a warm illustration style.
- Layout: a tasting-menu carousel for flavors with layered content; the grid was adjusted, not replaced.
- 404 page shows a crushed can.

## Motion and interaction language
- GSAP ties headline scaling, section transitions and pacing to scroll position.
- A circular video reveal (scaling over a radial mask, tied to scroll speed) was the hardest effect.
- Reviews appear as flashcards with controlled inertia.
- The "Chug a SPYLT" button drips chocolate on hover (Lottie).
- 3D milk-splash moments are pre-rendered for key beats.
- On mobile, JS-heavy transitions are reduced and some effects move to CSS.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Webflow with built-in form routing; Zapier added later for more control across flows.
- Buy with Prime (Amazon) adapted to the design system; its default banner clashed with the layout, so the product page was reworked around the Prime elements after negotiation.
- GSAP, Lottie, CSS. Video: WebM for Chrome and HEVC for Safari to keep transparency. Images: WebP, with media preloaded by scroll depth.
- Performance work: framerate benchmarking, asset preloading, byte trimming.

## Process and timeline (team size, weeks, steps)
- Team of seven named roles (listed in the front matter). Timeline is not stated in the article (unverified).
- Testing covered cart states, mid-checkout navigation, form edge cases, and performance on varied devices and connections.

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: strong saturated colour system and type that match a loud brand.
- Usability: a conventional commerce flow (Prime checkout, store locator) kept intact under the show.
- Creativity: pour-like scroll narrative and small tactile moments (drip, can crush).
- Content: flavor, benefits, reviews and programs each get a deliberate beat.
- The honors earned are Site of the Day and E-Commerce, a lower tier than Month or Year; note that when comparing.

## Steal this
- Make product colours the site's navigation and background system.
- Add one memorable hover on the primary CTA (a drip, a splash) and nothing else loud.
- Use a Lottie or short video for micro-moments instead of live 3D, then check the load cost.
- Ship dual video formats (WebM and HEVC) for transparent clips.
- Preload media by scroll depth rather than all at once.
- Reserve complex JS motion for desktop and degrade to CSS on mobile.
