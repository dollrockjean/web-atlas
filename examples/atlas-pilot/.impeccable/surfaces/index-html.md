---
version: 1
slug: "index-html"
primary_target: "index.html"
related_targets: []
---

# Surface brief: index.html (Longwave studio site)

Scope: one-page studio site plus credits and 404. Mode: experience. Audience: players of quiet atmospheric games, press, juries; often on a phone at night. Job: feel the studio's tone, meet three games by tuning to them, then wishlist or join the radio letter. Proof: three authored game plates (synthetic, labelled), studio text. Constraints: Lighthouse mobile >= 90, sound opt-in, content readable without motion or WebGL.

Decision round (go mode, answered by Claude, recorded for the owner): seven grounded directions ordered by resonance: 1 backlit shortwave dial face, 2 QSL reception cards, 3 shipping forecast transcript, 4 SDR waterfall spectrogram, 5 fog-photo record sleeves, 6 Admiralty chart under a night-bridge red lamp, 7 lighthouse keeper's logbook. Roll assigned 6. Challengers all declined (lose on audience identification and product clarity), each donating one discipline, listed as raises below.

## Direction contract

- **THESIS:** The site is a night navigator's chart table: a coastal Admiralty chart lit by a red night lamp, where each game is a charted light with its radio frequency, and tuning to it switches the lamp from red to full colour. It refuses the category default of a black hero with a trailer, neon accents and a card grid of games.
- **OWN-WORLD:** Ground is chart paper seen under red light: oxblood-black (#140708) with chart linework, depth soundings and contour hatching in dim rose (#7a3a3c); text in pale rose-bone (#f0d9d2); charted lights and frequencies in the chart's own magenta, rendered as a hot signal rose (#ff5c7a) under the lamp. Only a locked station shows true colour (its plate). Display face Anybody (variable width: signal distortion stretches it), text face Atkinson Hyperlegible Next. No cards, no boxes: everything sits on the chart as printed annotation, leader lines and soundings.
- **STORY:** The visitor sees the chart and a needle at 76.0 MHz in static; scrolling tunes upward through three charted lights; at each the static clears, the lamp turns to colour and the game plate resolves with its premise; they log a station, then reach the boathouse (who we are) and sign the radio letter.
- **FIRST VIEWPORT:** Full-bleed chart in red. "LONGWAVE" set huge across the top third in Anybody, width-stretched and breathing with the static; one line under it: "Quiet games you find by listening." The frequency dial runs along the bottom edge as a ruled scale with the needle and the readout "76.0" in huge numerals; primary action "Tune in" sits beside the lede, above the dial, and the sound toggle sits in the header (changed after finish review: a CTA inside the fixed dial competed with the readout, and the header is where visitors look for sound). The 76.0 readout is the largest numeral in the chrome.
- **FORM:** Admiralty chart under a night-bridge red lamp, position 6 of 7, seed:1d5a779fea9d6467. Raises: from cracktro (depth discipline): only rear fog layers drift, the reading plane holds dead still. From collider display: signal strength is written as line weight of the bearing line to each light. From brick instructions: frequency numerals are the largest type on the page and carry most of the wayfinding. From cloud quarry: one active edge, the bearing line, is the only element that moves fast. From generative identity: each station's frequency seeds its own static grain and plate tint. From torn flyers: stations you have tuned stay logged in the margin as a persistent record.
- **FINISH:** "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"

Signature interaction: scroll (or arrow keys, or the station list) tunes the dial; between stations a WebGL static field and drifting fog cover the chart; within 0.6 MHz of a station the static clears with signal strength, the bearing line thickens, the title un-stretches to normal width, and the lamp crossfades to the plate's true colour. Motion grammar: --dur-fast 180ms, --dur-base 420ms, --dur-slow 1100ms; ease-out-expo for arrivals, ease-in-out for tuning. Reduced motion: no static animation, no smooth scroll; stations shown locked in sequence.
