---
site: Siena Film Foundation
url: https://siena.film
studio: G-NS Studio (Design and Technical Director Niccolo Miranda; development Federico Valla; UI Carolina Hernando; creative direction Shawn Dhillon)
award: Awwwards Site of the Day, 18 Mar 2025 (score 7.9); Developer Award score 7.51. A Site of the Month claim appeared in one secondary summary (unverified)
sources: [https://www.awwwards.com/siena-film-foundation-case-study.html (accessed 2026-12-19), https://www.awwwards.com/sites/siena-film-foundation (accessed 2026-12-19)]
tags: [brand, film, entertainment, webgl, three.js, webflow, black-and-white, typography, atmospheric]
---
# Siena Film Foundation

**One big idea:** A boutique film house's site built from cinema's own artifacts (filmstrip, ticket stub, marquee lettering) in a near black-and-off-white palette.

## Concept and story
- Client is a boutique production house focused on cinematic storytelling. The brief: express the essence of cinema in digital form.
- The creative anchor is Tuscan neo-romanesque architecture; architecture was treated as a planned part of the visual direction (striped Tuscan marble patterns, for example).
- The film work is the content: the slider and work pages exist to let footage and posters lead.
- Case study published 28 May 2025.

## Art direction (type, color, imagery, layout)
- Palette from Awwwards: pure black (#000000) and warm off-white (#FAF7EF). Two colours leave the film frames as the only colour on screen.
- Type: a grotesque for structure, vintage poster lettering on the homepage slider, and theater-signage lettering in the contact rollover.
- Imagery: a filmstrip-style slider; navigation inspired by classic cinema tickets; two work modes, live film frames (Footage Mode) and static posters (Poster Mode).
- Preloader uses animated stripes taken from Tuscan graphic motifs and transitions straight into the content.

## Motion and interaction language
- Homepage slider is a WebGL filmstrip with subtle parallax.
- Directional blur: horizontal on work pages, vertical on the homepage. Blur and saturation scale with how fast the user moves the slider, so speed feels physical.
- Looping theater-marquee animation on the contact area and homepage rollover.
- Dual-function menu: the left panel changes per page, the right panel stays global. Prototyped extensively to balance it with the visuals.
- Motion guidelines were set early to keep animation consistent.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Webflow with custom WebGL integration and Webflow CMS for content.
- Three.js for WebGL, GSAP for animation, Lenis for smooth scroll.
- Performance: GPU texture compression, server-side optimization and channel packing for heavy WebGL assets.
- After Effects for motion sequences and preloader assets (per Communication Arts snippet, secondary).
- Exact bundle sizes and load metrics are not published (unverified).

## Process and timeline (team size, weeks, steps)
- Four named creatives plus the studio; duration not stated (unverified).
- Steps visible in the write-up: concept from architecture references, early motion guidelines, extensive menu prototyping, then GPU-friendly asset packaging.

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Jury scores for the day: Design 7.99, Usability 7.61, Creativity 8.13, Content 8.0.
- Design and Creativity lead: a restrained two-colour system and cinema metaphors executed consistently.
- Usability is the weaker score, likely from the unusual dual menu and slider navigation (inference).
- Developer Award scores: animations 8.6 and responsive 8.0 were high; accessibility 6.6 was lowest, a reminder that visual-first sites lose points there.

## Steal this
- Limit the palette to two colours and let the client's footage supply all colour.
- Turn the industry's own artifacts (ticket, filmstrip, marquee) into UI components.
- Tie blur or saturation to pointer velocity so fast scrolling feels like moving film.
- Offer two viewing modes for the same work (footage vs posters) to serve browsers and skimmers.
- Pack textures into channels and use GPU compression before adding more WebGL.
- Fix motion rules (durations, easing) before building screens.
