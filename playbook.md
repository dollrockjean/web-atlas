# Web Atlas playbook: one-line direction to award-level launch

Read `ATLAS.md` first; this is the long form. Paths are relative to the repo root. The impeccable plugin (`impeccable:impeccable`) is the build and critique engine; Atlas supplies the direction, the references and the bar. Every step below says who owns it.

Time budget for a one-page site built by Claude: concept and art direction 15%, design system and comp 20%, build 40%, craft pass 15%, jury pass and launch kit 10%. Juries reward the first 35% most; do not rush it to start coding.

## 0. Setup (Atlas)
- New folder, `git init`, `npm create vite@latest` or the starter named in `techniques/README.md`.
- Load `impeccable:impeccable` and run its `context` once from the project folder.
- Read `rubric.md` now, so the bar is known before the first decision.

## 1. Concept: one big idea (Atlas -> impeccable `init`)
Write these four lines into `PRODUCT.md` (impeccable `init` owns the file; answer its interview yourself in go mode from the direction):
1. **Who and why:** the visitor, what they came for, what they should feel or do after 60 seconds.
2. **The one big idea, as one sentence** that names a mechanism, not a mood. Good: "The site is a lighthouse: scrolling sweeps its beam across the studio's games, one lit at a time." Bad: "Dark, moody and immersive."
3. **The category default it refuses** (the page every competitor ships).
4. **Proof:** the real content, assets or numbers the site will show. Invent only demonstrations, labelled; never invent claims.

Test: if a stranger heard only the sentence, could they sketch the first screen? If not, rewrite it. Every case study in `case-studies/` has one such sentence at the top; read two that match the direction's type before writing yours (`grep -l "tags:.*<tag>" case-studies/*.md`).

## 2. Art direction (Atlas references -> impeccable new-work-world)
- Build a moodboard: `python tools/inspo.py moodboard "<direction words>"` (see `inspiration/` for tags, galleries and section patterns). Open the 8-12 sites it returns; note per site the one move worth stealing (type, layout, motion, transition, sound).
- Feed those moves into impeccable new-work-world steps 1-3 as the seven candidates (they must span three material families, so add non-web sources: film stills, print, objects, places from the subject's world).
- Run impeccable `concept-seed --scope direction --mode experience|persuade` (never skip; it stops convergence on the category default). Its decision page is the "2-3 directions".
- **Pick with reasons.** In go mode answer the decision page yourself: score each card 1-10 on concept strength, fit to the visitor, buildability in budget, and distance from the AI-look clusters (impeccable new-work step 4 calibration). Write the winner and the two reasons it beat the others into the surface brief. Show the user the cards in the final report, not before.

## 3. Design system (impeccable new-work steps 4-5 + Atlas motion tokens)
impeccable owns color strategy, faces and the six-block direction contract. Atlas adds:
- **Type:** one display face with a point of view (not on impeccable's banned-default list) plus one text face; a fluid scale with `clamp()`, 5-7 steps; display sizes big enough to be layout, not labels (hero 8-18vw on desktop is normal for winners). Self-host, subset, `font-display: swap`, preload the hero face only.
- **Color:** tokens as CSS custom properties; check every text pair for 4.5:1 (3:1 for 24px+) before building.
- **Grid:** a named column grid (12 desktop, 4-6 mobile) with one deliberate break per section. Spacing scale from one base unit.
- **Motion language tokens** (write them in `:root` and in the brief): 2-3 durations (e.g. `--dur-fast: 180ms; --dur-base: 420ms; --dur-slow: 1100ms`), 2 eases (one out-expo for entrances, one in-out for transitions), one signature interaction named in a sentence ("text is revealed line by line as if developed in a darkroom tray"), and a reduced-motion rule for each. Timings and easing defaults: `techniques/micro-interactions.md`.
- **Sound** (optional, Experience mode): off by default, a visible toggle, one ambient loop plus 2-3 UI cues under 30 KB each.

## 4. Comp before build (impeccable comp-led or code-led)
- With image generation available: impeccable comp-led path (`visualize.md`, then `new-work-comp.md`); the comp is the contract.
- Without: code-led. Build only the first viewport and one section below it as a static sketch, screenshot desktop (1440x900) and mobile (390x844), and look at them. Judge against the rubric's Design anchors before writing any more code. Rebuild the sketch until the first viewport passes the memory test: what would someone describe an hour later?
- Key frames to capture: hero, the signature interaction mid-motion, one content section, the mobile hero.

## 5. Build (impeccable new-work step 6, stack from `techniques/`)
- Stack and recipes: `techniques/README.md` (smooth scroll, text splitting, page transitions, WebGL scenes, shaders, loaders). Copy the tested recipe; do not improvise a library choice.
- Ship the real technique the direction names (WebGL, canvas, view transitions), not a static imitation.
- Performance from line one: hero image AVIF/WebP with width/height set, one LCP element that is text or a preloaded image, WebGL lazy-started after first paint, no layout shift from fonts (size-adjust fallback), JS under ~150 KB gzip for the landing unless the WebGL scene is the point.
- Content visible without JS and before animations run; motion enhances, never gates.
- Mobile is designed, not shrunk: rebuild the hero composition for 390 px, replace hover-only reveals with tap or scroll equivalents, cap WebGL pixel ratio at 1.5.

## 6. Craft pass (impeccable `polish`, `animate`, `typeset`, `layout` + Atlas checklists)
Run impeccable `polish` on the whole page, then go through:
- `techniques/interface-checklist.md`: radii, borders, shadows, hit areas, every state (hover, active, focus-visible, disabled, loading, empty).
- `techniques/micro-interactions.md`: one orchestrated entrance, stagger 40-80 ms, nothing over ~1.2 s except the hero reveal, exits faster than entrances.
- Cursor and hover: if a custom cursor exists it must add meaning (labels "view", "drag") and fall back to the system cursor on touch.
- Details juries screenshot: page transition, loader (under 2 s, shows real progress or none), 404 page, menu open state, footer, selection color, scrollbar, focus rings in the brand, favicon.
- Copy: every line written for this subject; no lorem, no "Elevate your", no generic CTAs. `writing` skill for voice.

## 7. Jury pass (impeccable critique/audit/finish review + `rubric.md`)
1. Run the hard gates in `rubric.md` (Lighthouse mobile, LCP, CLS, console, reduced motion, keyboard, contrast). Any fail is fixed before scoring.
2. impeccable `audit` (a11y, perf, responsive) and the finish reviewer from new-work step 7.
3. Score with `rubric.md` from fresh screenshots, as a jury would: desktop first, then phone. Write the score table into the project's `JURY.md`.
4. Anything under 8: name the specific anchor it misses, fix that, recapture, re-score. Two rounds without movement on a category means the concept or art direction is the cause; go back to step 2 for that section, not more polish.
5. Optional cold read: a `fresh-eyes` or `review` design-critique helper scores the screenshots blind; average with yours, and trust the lower number.

## 8. Launch kit (Atlas)
- Meta: title, description, canonical, `lang`, theme-color, Open Graph and Twitter tags, a 1200x630 OG image designed in the site's world (not a screenshot), JSON-LD where it fits.
- Favicon set: SVG favicon, 180 px apple-touch-icon, 192/512 PNG in a web manifest.
- 404 page in the site's world, loader, credits page (studio, team, fonts, libraries, music, photo sources), `robots.txt`, `sitemap.xml`.
- Awwwards submission text (`SUBMISSION.md`): title, one-paragraph concept (the big idea sentence plus how the interaction expresses it), credits, tech list, 3 tags, 1600x1200 cover and 3-5 screenshots. Submitting costs money and posts publicly: only with the owner's OK.
- impeccable documenter writes `DESIGN.md` at the end.

## Gotchas
Real lessons from running this playbook, newest first (pilot: `examples/atlas-pilot`, 2026-12-19).
- The biggest bug of the pilot was invisible in stills by eye: `querySelector('.needle')` matched a path inside the inlined chart SVG, so the signature dial never moved. Scope every selector to its component (`.dial .needle`) when SVG art is inlined, and read a numeric state (transform, readout) from the page in the capture script.
- My own score after the first build was about 8; a blind juror helper given only `rubric.md` and the captures said 6.96. Keep the same juror across rounds (SendMessage) so its scale stays fixed, tell it to verify each claimed fix, and trust its lower number. Four rounds took the pilot from 6.96 to the final score in JURY.md.
- Generated plates must share one style line and one exposure: check mean luminance (above ~50/255) before shipping. A near-black plate reads as a black rectangle and costs Design and Content.
- Decorative fixed layers (chart labels, light symbols, cursor trails) must keep out of reading text: fade them while content sits on screen, and drop them on phones.
- Content 8 needs a contact route even on a fictional site; it is easy to forget when every claim is invented.
- Rename placeholder CTAs ("Wishlist demo") into honest working actions ("Hear it first" -> the newsletter) instead of labelling them as fake.
- impeccable `concept-seed` blocks on a first-run telemetry question. In go mode answer it with `impeccable telemetry off` (the privacy-safe choice) and rerun; say so in the report.
- impeccable's decision page waits for a human. In go mode skip serving it: write your seven ranked candidates, the assigned index, each challenger's verdict and its raise into the surface brief, and build the assigned one. The roll landed on candidate 6 (a night nautical chart) over the obvious radio dial, and it was the better site: trust the roll.
- A huge single-line display word in a grid makes the whole grid as wide as the word: give every grid `minmax(0, 1fr)` columns and fit the word with JS (measure at `width: max-content`, never `scrollWidth` of a block).
- Fixed UI (a log, a dial, a cursor label) collides with sticky content at some scroll position: put persistent navigation in the header row or the bottom bar, never floating over the content area.
- Animating `font-stretch` or any variable axis every frame forces layout of the whole headline: animate `transform` instead, or only on hover.
- A WebGL effect started at load costs 500+ ms of blocking time on Lighthouse mobile (software GL under 4x CPU throttle). Start effects on first input or after ~3.5 s of quiet; content is already painted. That one change took mobile perf from 83 to 95.
- `::before` backdrops with negative insets cause horizontal scroll on phones: `html, body { overflow-x: clip; }` and hide them under 900 px.
- Lighthouse on Windows without Chrome: start headless Edge yourself with `--remote-debugging-port=9334 --disable-extensions --user-data-dir=<temp>` and run `lighthouse --port=9334`; policy-installed Edge extensions otherwise pollute the numbers. Script: pilot `scripts/lh.sh`.
- `vite preview` binds to `localhost` (IPv6) on this PC: use `http://localhost:4173`, not 127.0.0.1.
- Inline a small stylesheet into the HTML at build (pilot `vite.config.js` plugin) to remove the render-blocking request.
- impeccable `detect` flags any zero-offset colored glow (needle highlight, focus halo): use solid shapes instead.

## Added references and delivery checklist
Outside sources and what was taken from them are in `resources.md`. Three additions to the flow:
- **Step 1 and 3, plan then critique.** Before building, write a compact token plan (named colours, type roles, one layout idea, one signature interaction), then attack it: which parts would you produce for any similar page? Replace those with things from the subject's own world. Defaults to avoid are in `techniques/anti-slop.md`.
- **Step 2, style anchors.** `python tools/inspo.py designmd <site-id>` prints a short DESIGN.md-shaped brief for one database site (palette, type, techniques, why it works) to use as an anchor, never to clone.
- **Step 6 and 7, checks.** Run `python tools/inspo.py lint <folder>` for the deterministic slop checks, then walk `techniques/interface-checklist.md`. Tag every finding P0-P3 and fix in that order.
- **Keep two files.** PRODUCT.md (who, why, the big idea) and DESIGN.md (tokens, rules, rationale). Every later step reads both.
- **Pre-delivery checklist.** Real content in place of placeholders; every state designed (empty, loading, error); focus visible; reduced motion tested; 404 and social card done; one last look at mobile.
