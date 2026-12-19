# Web Atlas jury rubric

Score a site the way the juries do, from fresh screenshots and a real visit on desktop and phone. Hard gates first: a site that fails one is not scored. Sources at the bottom (all accessed 2026-12-19).

## How the real juries judge (short)
- **Awwwards:** Design 40%, Usability 30%, Creativity 20%, Content 10%. At least 18 jurors; the 3 scores furthest from the average are dropped. Honorable Mention needs 6.5+ from jury and users. Site of the Day has no published cutoff; real SOTD scores run about 7.2-8.4 (Lando Norris, SOTY 2025, scored 8.18: Design 8.12, Usability 7.9, Creativity 8.71, Content 8.18). Developer Award: SOTD winners scored above 7 by a small developer jury on Semantics/SEO, Animations, Accessibility, WPO, Responsive, Markup/Meta. SOTM: the month's top 8 re-judged, user votes weigh in. SOTY: from SOTM winners. Templates are refused at intake. Submission $65.
- **CSSDA:** judges score UI, UX, Innovation; Website of the Day needs an average above 8.10, Special Kudos above 6.
- **FWA:** no published rubric; a jury of past winners votes "would you give it an FWA?" (process details unverified). Favors experimental work that breaks from trends.
- **Webbys:** Content, Structure and Navigation, Visual Design, Functionality, Interactivity, Innovation, Overall Experience; two-tier academy vote, no published scale.
- **Pattern in real scores:** Creativity usually scores highest and Usability lowest; Accessibility and Markup are the usual weak Developer sub-scores. That is where the easy points are.

**Calibration:** a self-score of 8 here means "a juror would put it next to recent SOTD winners without blinking". Be harsh; juries are. Self-scores run 0.5-1 point high, so when a cold-read helper scores lower, use the lower number.

## Hard gates (all must pass before scoring)
| Gate | Bar | How to check |
|---|---|---|
| Lighthouse performance, mobile, landing page | >= 90 | `npx lighthouse <url> --form-factor=mobile --screenEmulation.mobile --only-categories=performance,accessibility,best-practices,seo --output=json --output-path=lh.json --chrome-flags="--headless=new"`, read `categories.*.score` |
| LCP | < 2.5 s (mobile, Lighthouse) | `audits.largest-contentful-paint` |
| CLS | < 0.1 | `audits.cumulative-layout-shift` |
| Console | no errors, no failed requests | Playwright `page.on('console')` / `pageerror` / `requestfailed`, or impeccable `shot` + browser console |
| Reduced motion | `prefers-reduced-motion: reduce` removes parallax, smooth scroll, autoplay and large movement; content still all reachable | Playwright `reducedMotion: 'reduce'` screenshot |
| Keyboard | every link and control reachable with Tab in order, visible focus ring, Esc closes overlays, no trap | press Tab through the page in Playwright, screenshot focus states |
| Contrast | body text 4.5:1, large text (24px+ or 19px bold) and UI 3:1 | Lighthouse a11y + axe (`npx @axe-core/cli <url>`) |
| Lighthouse accessibility | >= 95 | same run |
| Mobile | no horizontal scroll at 360 px, tap targets >= 44 px, hero recomposed (not shrunk) | screenshots 390x844 and 360x640 |
| Content | no lorem, no placeholder images, no "coming soon", no broken links | read the page |

## The four scores (1-10, anchors)

### Design (40%): art direction, typography, color, layout, imagery, consistency
- **10:** a world of its own, recognizable from a crop with the content removed; type, color, grid, imagery and motion all say the one idea; every pixel deliberate down to the 404 and the focus ring; a juror screenshots three details.
- **8:** distinct art direction a stranger could name in a sentence; display type used as layout, with real scale contrast; a disciplined palette with a committed strategy; a grid with deliberate breaks; inner sections as crafted as the hero; nothing that reads as stock or template.
- **6:** clean, consistent and competent but familiar: you can guess the look from the category; type is fine but timid; sections drop in quality below the fold.
- **4:** template look: centered hero with two buttons, card grid, default spacing; stock or generic AI imagery; two or more competing styles.
- **2:** broken layout, clashing colors, unreadable type.

### Usability (30%): clarity, navigation, speed, mobile, accessibility
- **10:** a first-time visitor knows what this is and where to go within 5 seconds; navigation is novel yet instantly learnable; perceived load is instant; phone experience is designed as carefully as desktop; full keyboard and reduced-motion paths; nothing ever janks.
- **8:** clear what, why and the next action in the first viewport; menu and back behave as expected; loader under 2 s or none; 60 fps scroll on a mid phone; mobile recomposed with touch equivalents for every hover idea; all hard gates pass with margin.
- **6:** works, but something costs effort: a long intro, a hidden menu, hover-only content, a mobile layout that is the desktop squeezed.
- **4:** scroll-jacking that fights the user, text over busy imagery, slow first load, mobile broken in places.
- **2:** the visitor cannot find content or cannot use it on a phone.

### Creativity (20%): concept, novelty, signature interaction, surprise
- **10:** an idea nobody has shipped before, executed so it feels inevitable; the interaction IS the message; people share it for the experience alone.
- **8:** one big idea written as a sentence and expressed by a signature interaction or transition; at least one moment that makes a juror stop; no stock "creative dev" tropes (cursor blob, default smooth-scroll fade-ups, boilerplate WebGL plane) unless reinvented.
- **6:** good taste, known moves: nice reveals and hover effects you have seen this year.
- **4:** effects without an idea; motion that decorates rather than means.
- **2:** nothing to remember.

### Content (10%): copy, real material, storytelling, completeness
- **10:** writing with a voice, a story with an arc from first viewport to a real close; every image made for this site; content gives reasons to come back.
- **8:** copy written for this subject in a consistent voice (no "Elevate your", no filler); real or authored imagery at production quality; every section earns its place; credits, about, contact and 404 present.
- **6:** correct but generic copy; some stock material; one thin section.
- **4:** placeholder-ish text, generic CTAs, stock photos.
- **2:** lorem ipsum or missing sections.

**Weighted total** = 0.4 Design + 0.3 Usability + 0.2 Creativity + 0.1 Content. Atlas done bar: every category >= 8 and total >= 8.0.

## Developer checklist (mirrors the Awwwards Developer Award, each 1-10, need average >= 8)
- **Semantics/SEO:** landmarks (`header`, `nav`, `main`, `footer`), one `h1`, ordered headings, real links and buttons, unique title and description, Lighthouse SEO >= 95.
- **Animations/Transitions:** 60 fps (transform and opacity only, no layout thrash), consistent timing tokens, interruptible, page transitions with no flash of unstyled content.
- **Accessibility:** alt text, focus states, labels, contrast, reduced motion, sound off by default with a control, custom cursor never hides the real one on touch or for keyboard users.
- **WPO:** Lighthouse mobile perf >= 90, fonts subset and preloaded, images AVIF/WebP with sizes, WebGL lazy and capped DPR, no unused JS megabytes.
- **Responsive:** 360 to 2560 px with no breakage, landscape phone, large-screen max widths.
- **Markup/Meta:** valid HTML, OG and Twitter cards with a designed image, favicon set and manifest, canonical, `lang`, theme-color, robots and sitemap.

## What juries punish (check the site for each)
- Template look or category default (from impeccable's AI-look clusters: cream + serif + terracotta, black + neon glow, hairline editorial + tracked mono, flat saturated brutalism) when the brief did not ask for it.
- Gradient text, glassmorphism cards, emoji icons, generic icon tiles, bento grid filler.
- Purposeless scroll-jacking, a loader longer than the content takes to load, intro you cannot skip.
- WebGL or scroll motion under 60 fps; a 20 fps hero reads as broken however good the still looks.
- Text over busy imagery, light grey body text, tiny captions.
- Mobile that is the desktop shrunk, hover-only content, horizontal overflow.
- Stock or generic AI imagery, lorem, "coming soon", inner pages weaker than the home page.
- Missing focus states, no reduced-motion path, custom cursor that hides the native one.

## Scoring sheet (copy into the project's JURY.md)
```
Round N, date, URL, commit
Gates: perf __ / LCP __ s / CLS __ / console __ / reduced motion __ / keyboard __ / contrast __ / a11y __ / mobile __ / content __
Design __  (anchor missed: ...)
Usability __
Creativity __
Content __
Weighted __    Developer avg __ (Sem __ Anim __ A11y __ WPO __ Resp __ Meta __)
Fix list (each tied to an anchor):
```

## Sources (accessed 2026-12-19)
- Awwwards evaluation: https://www.awwwards.com/about-evaluation/ ; FAQ: https://www.awwwards.com/faqs/ ; submit: https://www.awwwards.com/submit/
- Score examples: https://www.awwwards.com/sites/lando-norris ; https://www.awwwards.com/sites/prometheus-fuels
- CSSDA: https://www.cssdesignawards.com/about
- Webbys: https://www.webbyawards.com/judging-criteria/ ; https://www.webbyawards.com/judging-process/
- FWA: https://www.awwwards.com/rob-ford-interview.html ; process details third-party, unverified: https://www.webdesignawards.io/awards/fwa
- Juror-style commentary (third-party opinion): https://www.hontran.dev/blog/how-to-win-an-awwwards-site-of-the-day ; https://www.utsubo.com/blog/award-winning-website-design-guide ; https://github.com/coroboros/research/blob/main/articles/award-winning-websites-2025-2030/analysis/jury-evidence.md
- Scroll-jacking: https://www.nngroup.com/articles/scrolljacking-101/
- Full research brief: Atlas side-session notes, `jury-research.md`.

## Gotchas
Real lessons from scoring sites, newest first.
- 2026-12-19 pilot: the first self-score after build looked like an 8 in thumbnails; full-size frames showed a clipped hero word, a floating log over a plate and clipped titles. Score only from full-size frames at every key scroll position (hero, each pinned state, mid-transition, footer) on desktop and phone, never from a contact sheet alone.
- Lighthouse passes say nothing about collisions between fixed and sticky layers: check the mid-transition frames by eye.

## Added gates and triage
- Target size: interactive targets 44 px on mobile (WCAG 2.2 SC 2.5.8 sets 24 px as the floor). Form fields 16 px or larger on mobile.
- Focus: every interactive element has a visible focus style (WCAG 2.2 focus appearance); no bare `outline: none`.
- Motion: continuous animation uses `transform` and `opacity`; autoplay over 5 s has a pause control.
- Triage every finding P0 (blocks use) to P3 (polish); fix in that order. Definitions: `techniques/anti-slop.md`. Full checklist: `techniques/interface-checklist.md`. Sources: `resources.md`.
