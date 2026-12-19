---
name: Longwave
description: A night navigator's chart table; quiet games found by tuning a dial under a red lamp.
colors:
  ground: "#140708"
  land: "#200c0d"
  chart-ink: "#6d3335"
  chart-faint: "#4a2224"
  text: "#f2dcd4"
  muted: "#cfa79e"
  signal: "#ff5c7a"
  signal-deep: "#c22e4c"
  signal-hover: "#ff7d94"
  lamp-red: "#b0162e"
typography:
  display:
    fontFamily: "Anybody, Anybody Fallback, Arial Narrow, sans-serif"
    fontSize: "clamp(2.6rem, 1.8rem + 4vw, 6rem)"
    fontWeight: 800
    lineHeight: 0.9
    letterSpacing: "-0.01em"
  frequency:
    fontFamily: "Anybody, Anybody Fallback, Arial Narrow, sans-serif"
    fontSize: "clamp(5.5rem, 2rem + 15vw, 17rem)"
    fontWeight: 800
    lineHeight: 0.8
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Anybody, Anybody Fallback, Arial Narrow, sans-serif"
    fontSize: "clamp(1.8rem, 1.5rem + 1.6vw, 3rem)"
    fontWeight: 600
    lineHeight: 1.08
  title:
    fontFamily: "Anybody, Anybody Fallback, Arial Narrow, sans-serif"
    fontSize: "clamp(1.25rem, 1.15rem + 0.5vw, 1.6rem)"
    fontWeight: 600
    lineHeight: 1.3
  body:
    fontFamily: "Atkinson, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1rem, 0.96rem + 0.2vw, 1.125rem)"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Atkinson, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(0.82rem, 0.79rem + 0.15vw, 0.9rem)"
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: "0.02em"
rounded:
  chip: "4px"
  pill: "999px"
spacing:
  unit: "8px"
  gutter: "clamp(20px, 4vw, 64px)"
  dial-h: "96px"
components:
  button-primary:
    backgroundColor: "{colors.signal}"
    textColor: "{colors.ground}"
    rounded: "{rounded.pill}"
    padding: "0 22px"
    height: "48px"
    typography: "{typography.title}"
  button-primary-hover:
    backgroundColor: "{colors.signal-hover}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.text}"
    rounded: "{rounded.pill}"
    padding: "0 22px"
    height: "48px"
  sound-toggle:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.text}"
    rounded: "{rounded.pill}"
    padding: "0 16px"
    height: "44px"
    typography: "{typography.label}"
  signup-input:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.text}"
    rounded: "{rounded.pill}"
    padding: "0 18px"
    height: "52px"
  demo-chip:
    textColor: "{colors.muted}"
    rounded: "{rounded.chip}"
    padding: "2px 6px"
---

# Design System: Longwave

## Overview

**Creative North Star: "The Night Chart"**

An Admiralty coastal chart read under a red night-bridge lamp. The page is oxblood-black paper (#140708) printed with dim rose linework; games are charted lights, each with a radio frequency, and scrolling tunes a dial through them. Everything is annotation on the chart: soundings, leader lines, ruled scales, hairline rules. Only a locked station resolves into true colour, as its plate, so colour is an event rather than a baseline.

The voice is quiet, literal and a little uncanny. Motion exists to tune: a static field and rear fog drift while the reading plane holds still, and one fast element, the bearing line, shows signal strength. The category default (black hero with trailer, neon, card grid of games) is refused.

**Key Characteristics:**
- Single-hue world: oxblood ground, rose ink, one hot signal rose.
- No cards or boxes; hairline rules (1px) and ruled scales do the structuring.
- Anybody variable width is the expressive axis: stretched at rest, normal width when a station locks.
- Frequency numerals are the largest type and carry wayfinding.
- Everything readable with motion, sound and WebGL off.

## Colors

One dim rose family for the chart, one hot rose for anything live.

### Primary
- **Signal Rose** (#ff5c7a): charted lights that are on, frequency numerals, the dial needle, readout, primary button, focus ring, selection, logged-station marks.
- **Deep Signal** (#c22e4c): unlit lights and sectors, the diamond markers on the dial scale.
- **Signal Hover** (#ff7d94): primary button hover only.

### Neutral
- **Oxblood Ground** (#140708): page ground and the fill of every translucent chrome gradient; also the text colour on signal-filled controls.
- **Chart Land** (#200c0d): landmass fill on the chart.
- **Chart Ink** (#6d3335): linework, borders of pills, dial ticks, soundings.
- **Chart Faint** (#4a2224): contour lines and list/definition rules.
- **Rose Bone** (#f2dcd4): body and headline text.
- **Muted Rose** (#cfa79e): secondary text, nav, captions, inactive dial labels.
- **Lamp Red** (#b0162e): multiply overlay on a plate while a station is not locked; the only lamp tint.

### Named Rules
**The One Live Colour Rule.** Signal Rose marks only what is live or tuned (lit light, readout, needle, logged station, primary action). Anything inert uses Chart Ink or Muted Rose.

**The Lamp Rule.** Plates are red-lamped (multiply #b0162e) until locked; true colour appears only at lock.

## Typography

**Display Font:** Anybody (variable weight 100-900, width 50-150%), fallback metrics-matched Arial Narrow.
**Body Font:** Atkinson 400 and 500, ui-sans-serif fallback.

Anybody is a width instrument: wordmark at 122%, section titles at 132%, station titles from 150% (unlocked) to 100% (locked, driven by `--sig`). Atkinson stays plain and legible for reading and chart annotation.

### Hierarchy
- **Frequency** (800, clamp 5.5rem to 17rem, line-height .8, tracking -.04em, tabular numerals): station numerals drawn as outline only (transparent fill, 1.5px signal stroke); the largest type.
- **Wordmark / Display** (800, ~11.2vw hero or clamp 2.2-6rem section titles, line-height .82-.9, uppercase, widths 122-132%): LONGWAVE and section titles.
- **Station title** (800, clamp 2.4rem to 5.4rem, line-height .92, uppercase, width and tracking animate with signal).
- **Headline / lede** (600, clamp 1.8rem to 3rem, line-height 1.08, balanced): hero lede.
- **Title** (600, clamp 1.25rem to 1.6rem, line-height 1.3): boathouse and letter ledes; crew names at 700.
- **Body** (400, 1rem to 1.125rem, line-height 1.6, max 38-56ch).
- **Label** (500, 0.82rem to 0.9rem): nav, meta, captions (italic), signup copy, readout status.

## Layout

12-column grid with a fluid gutter (20px to 64px, 4vw); spacing unit 8px, most gaps are multiples (8, 12, 16, 24, 32, 48). Stations are 240vh of scroll (190vh under 900px) with a sticky 100svh stage; each station recomposes the grid (text left/plate right, mirrored, then full-width numerals with a plate behind). Chrome is fixed: header top, ruled dial 96px at the bottom (72px on mobile), station log centered at top (bottom-right on mobile). Breakpoint at 899px recomposes rather than scales (nav hidden, meta hidden, stage becomes a flex column); 900-1239px drops station names from the log; height queries (<=1000px, <=800px) drop meta lines. Content sections use 18vh vertical padding.

## Elevation & Depth

No shadows. Depth is tonal and layered: a fixed chart plane with parallax, drifting fog, a screen-blended WebGL static field and lamp glow, then flat content. Text over the chart sits on a radial oxblood scrim (rgb(20 7 8 / .96) fading out) or a 0.82 oxblood section band. The one inset ring is the ghost button's `inset 0 0 0 1px` border.

### Named Rules
**The Still Plane Rule.** Only rear layers (fog, static, chart parallax) drift; the reading plane holds still. The bearing line is the one fast edge.

## Shapes

Two corners only: full pill (999px) for every interactive control and the log buttons on mobile, and 4px for the demo chip. Everything else is square: plates have no radius, only a 1px low-alpha inset outline. Rules are 1px hairlines; chart strokes 1 to 1.4px, sector marks 3px.

## Components

### Buttons
Pill, 48px tall, 22px horizontal padding, Anybody 700 at width 112%. **Primary:** Signal Rose fill with Ground text; hover to #ff7d94; active scales to .97. **Ghost:** transparent, Rose Bone text, 1px Muted inset ring that brightens to Rose Bone with a 6% tint on hover. Focus: 2px Signal outline, 4px offset.

### Sound toggle
Pill 44px tall, 1px Chart Ink border, 60% ground fill, 8px dot (hollow Muted; filled Signal when pressed). Hover brightens border to Muted.

### Signup input
Pill, 52px tall, 18px padding, 70% ground fill, 1px Muted border (Rose Bone on hover, Signal when invalid), placeholder #a9867e.

### Dial
Fixed bottom band: 1px Chart Ink top rule, ruled tick scale (8px minor, 14px major in Muted), diamond station markers (Deep Signal, Signal when on), a 2px Signal needle, and a 2.7rem Anybody 800 Signal readout.

### Station log
Hairline-separated list of frequency buttons (Signal numerals, Muted names); a 14px rule beside each grows to 22px and turns Signal once heard.

### Chart annotations
Soundings in italic Atkinson; lights drawn as circle, ring, flare and sector in Deep Signal, becoming Signal and flashing with their own characteristic when tuned.

### Demo chip
4px radius, 1px Chart Ink border, small uppercase Muted label marking placeholder wishlist links as a demo.

## Do's and Don'ts

### Do:
- **Do** keep the palette to the ten hexes in the frontmatter; reach for Chart Ink and Muted Rose before adding a new tone.
- **Do** reserve Signal Rose (#ff5c7a) for live or tuned states.
- **Do** use 999px pills for interactive controls and 1px hairlines (Chart Faint or Chart Ink) for structure.
- **Do** set frequency numerals as the largest type, outlined, in tabular figures.
- **Do** keep all content readable under `prefers-reduced-motion`: stations shown locked and in sequence, no static, no smooth scroll.
- **Do** keep touch targets at 44px minimum.

### Don't:
- **Don't** put content in cards or boxed panels; annotate the chart instead.
- **Don't** add drop shadows or glows to the reading plane.
- **Don't** introduce a second accent hue; colour beyond the rose family appears only inside plates at lock.
- **Don't** move the reading plane; only fog, static and chart parallax drift.

<!-- Not canonized (defects the build carries): `.log-h` ("Log") is a tiny uppercase letter-spaced label of the eyebrow kind; `.demo` shares that treatment. Recorded here only as a component for a required demo disclosure, not as a pattern for section labels. Off-token literals (#a9867e placeholder, rgb(120 50 54) fog, 10px/11px chart text) are one-offs, not system values. The contract's quoted #7a3a3c and #f0d9d2 diverge from the build (#6d3335, #f2dcd4); the build wins. -->
