# Case studies: award winners, what they did, what to steal

One file per site, in our own words, from the studios' write-ups (Codrops, Awwwards case studies, studio blogs), researched 2026-12-19. Each file: the big idea in one sentence, art direction, motion, tech, process, why it won, moves to steal. Awards marked "unverified" in a file rest on search snippets (Awwwards rate-limited the research).

Find matches: `grep -l "tags:.*webgl" *.md`, `grep -l "tags:.*atmospheric" *.md`.

| File | Type | Award | Big idea in short |
|---|---|---|---|
| `igloo-inc.md` | brand, WebGL | Awwwards SOTY + Dev SOTY 2024 | corporate landing as a crystalline ice world; each project a grown ice block |
| `messenger-abeto.md` | game | Awwwards Dev SOTY 2025 | a calm browser game on a tiny planet about delivering messages |
| `gq-ap-extraordinary-lab.md` | campaign, dark | Awwwards SOTM Apr 2026 | a podcast turned into one scrubbable cinematic WebGL timeline |
| `zentry.md` | game brand | Awwwards SOTM Sep 2024 | depth from DOM-only portal masks, no WebGL |
| `exo-ape.md` | studio | Awwwards SOTM May 2022 | client work as hero, a CGI origin story for personality |
| `immersive-garden.md` | studio, WebGL | Awwwards SOTD Jan 2025 (8.0) | a near-monochrome showroom of tactile 3D bas-relief |
| `siena-film-foundation.md` | film brand, dark | Awwwards SOTD Mar 2025 (7.9) | a film house built from cinema artifacts: filmstrip, ticket, marquee |
| `studiogusto.md` | agency | Awwwards SOTD + Dev Mar 2023 | one gooey shader language from hero to transition to footer |
| `spylt.md` | product, e-commerce | Awwwards SOTD + E-Com Honors | the scroll pours like a drink; backgrounds change like flavors |
| `stas-bondar-portfolio-2025.md` | personal | Awwwards SOTD Feb 2025 | a catalogue of animation techniques unified by ordered dithering |
| `federico-pian-portfolio-2024.md` | personal | Awwwards SOTD Sep 2024 | diagonal clip reveals and Flip transitions make pages one move |
| `gianluca-gradogna-portfolio-2025.md` | personal | Awwwards SOTD + Dev, FWA SOTD | two disciplines, two typefaces, two scroll behaviors, one plain system |

## What the winners share (read before step 1 of the playbook)
1. **One idea, one material, everywhere.** Igloo is ice, Studiogusto is goo, Siena is film stock, Spylt is a pour. The idea reaches the transitions, loader, cursor and footer, not only the hero.
2. **The mechanism is the message.** The signature interaction acts out the concept (scrubbing a timeline, pouring, growing ice). Effects with no tie to the idea are what juries call decoration.
3. **Restraint carries atmosphere.** The dark winners (Immersive Garden, Siena, GQ x AP) are near-monochrome with one material doing the work; mood comes from light, grain and pacing, not from many colors.
4. **Type is layout.** Huge display type with real scale contrast, often one expressive face plus one quiet one (Gradogna, Siena, Zentry).
5. **Craft where the jury looks:** page transitions, menu open, loader, hover states and 404 are designed as carefully as the hero.
6. **Performance is engineered, not hoped for:** compressed textures (KTX2), baked lighting, LODs, spreading work across frames, DOM tricks instead of WebGL when depth is all that is needed (Zentry).
7. **Small teams, long time, lots thrown away:** 2-10 people over months (Igloo about 3.5 months with ~10; Messenger two people over several months; one studio portfolio took years). Teams report spending more time removing elements than adding them, and building the hero concept before anything else.
