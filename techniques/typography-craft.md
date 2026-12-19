# Typography craft

What: how award sites make type the main visual: fluid scales, balanced wraps, variable-font motion, fast font loading with no layout shift, and giant display headlines. Base rules (two families, 16 px body, 65ch) are in [../../color-type.md](../../color-type.md) and [../../ui-rules.md](../../ui-rules.md); not repeated here.

Seen on: Locomotive, Studio Freight (now darkroom.engineering), Dogstudio. Names only; verify before quoting.

## Fluid scale (tested)
Generator: `size = clamp(min, intercept + slope * 100vw, max)` with `slope = (max - min) / (maxVw - minVw)` and `intercept = min - slope * minVw` (all px, then /16 for rem). Example 16 px at 320 to 20 px at 1440: slope 0.003571, intercept 14.857 px = 0.929rem, so `clamp(1rem, 0.929rem + 0.357vw, 1.25rem)`. Use a ratio of 1.25 for body steps, 1.5 or more for display.
```css test=ty-fluid
:root {
  --step-0: clamp(1rem, 0.929rem + 0.357vw, 1.25rem);
  --step-3: clamp(2rem, 1.2rem + 4vw, 4.5rem);
  --step-hero: clamp(3.5rem, 0.5rem + 14vw, 16rem);
}
h1 { font-size: var(--step-hero); line-height: .9; letter-spacing: -0.04em; text-wrap: balance; }
p  { font-size: var(--step-0); line-height: 1.5; max-width: 65ch; text-wrap: pretty; }
.outline { color: transparent; -webkit-text-stroke: 1.5px currentColor; }
```
```html test=ty-fluid
<h1>Make it unmistakable</h1><p>Body copy that wraps nicely and avoids a single orphan word on the last line of a paragraph.</p><h2 class="outline" style="font-size:8rem">Outline</h2>
```
<!-- check test=ty-fluid: (() => { const h = parseFloat(getComputedStyle(document.querySelector('h1')).fontSize); return h >= 56 && h <= 256 && CSS.supports('text-wrap','balance') && getComputedStyle(document.querySelector('.outline')).webkitTextStrokeWidth === '1.5px' })() -->

`text-wrap: balance` is Baseline 2024 (MDN, 2026-12-19); it only works on short blocks (about 6 lines in Chromium, 10 in Firefox), so use it on headings and captions. `text-wrap: pretty` avoids orphans in body text.

## Variable axes animated on hover (tested)
Axes: `wght` (weight), `wdth` (width), `opsz` (optical size, auto via `font-optical-sizing: auto`), `slnt` (slant). Transition `font-variation-settings` or the high-level properties. The harness has no web font, so the check only reads the declared values; verify the motion in a browser with the font loaded (Inter, Fraunces and Bricolage Grotesque are variable).
```css test=ty-var
.vf { font-family: 'Inter', system-ui, sans-serif; font-variation-settings: 'wght' 300, 'opsz' 32; font-stretch: 100%;
      transition: font-variation-settings .5s cubic-bezier(.2,.7,.2,1); }
.vf:hover { font-variation-settings: 'wght' 800, 'opsz' 32; }
```
```html test=ty-var
<p class="vf" style="font-size:3rem">Hover me</p>
```
<!-- check test=ty-var: getComputedStyle(document.querySelector('.vf')).fontVariationSettings.includes('wght') -->

## Loading with no layout shift (tested)
Preload the one critical file, `font-display: swap`, and tune a local fallback with `size-adjust`, `ascent-override`, `descent-override`, `line-gap-override` so the swap does not move text. Take values from a tool (Fontaine, Capsize, or next/font) rather than guessing; the numbers below are for Inter over Arial and are illustrative.
```css test=ty-fallback
@font-face { font-family: 'Inter Fallback'; src: local('Arial'); size-adjust: 107.4%; ascent-override: 90.2%; descent-override: 22.5%; line-gap-override: 0%; }
:root { --font-body: 'Inter', 'Inter Fallback', system-ui, sans-serif; }
body { font-family: var(--font-body); }
```
```html test=ty-fallback
<!-- in your real head: <link rel="preload" href="/fonts/inter-var.woff2" as="font" type="font/woff2" crossorigin> -->
<p>Fallback metrics</p>
```
<!-- check test=ty-fallback: getComputedStyle(document.body).fontFamily.includes('Inter Fallback') -->

## Pairings (free only)
| Display | Body | License | Mood |
|---|---|---|---|
| Instrument Serif | Inter | OFL, Google Fonts | editorial, fashion |
| Fraunces | Inter Tight | OFL, Google Fonts | warm, soft-serif |
| Space Grotesk | Inter | OFL, Google Fonts | tech, studio |
| Clash Display | Satoshi | ITF Free Font License, Fontshare | bold agency |
| Cabinet Grotesk | General Sans | ITF Free Font License, Fontshare | friendly modern |
| Bricolage Grotesque | Geist | OFL, Google Fonts | quirky product |
| DM Serif Display | DM Sans | OFL, Google Fonts | luxury, hospitality |
| Geist | Geist Mono | OFL, Vercel / Google Fonts | developer, minimal |
| Syne | Inter | OFL, Google Fonts | art, culture |

Fontshare files are free for commercial use under the ITF license (check the license page before redistributing the files); OFL fonts can be self-hosted. Self-host all of them (no third-party request, faster, GDPR-safe).

## Premium settings
1. Display tracking `-0.03em` to `-0.05em`, line-height `0.88-1.0`; body tracking `0` to `0.005em`, line-height `1.5`; all-caps labels `+0.08em` to `+0.12em`, 12-13 px.
2. Hero headline `clamp(3.5rem, 0.5rem + 14vw, 16rem)`, 2-4 words per line, set with `text-wrap: balance`.
3. Weight contrast: display 300 or 800, body 400; avoid 500-600 everywhere (looks undecided).
4. Outline text only at 96 px or larger, stroke `1-2px`; fill on hover.
5. Optical size on: `font-optical-sizing: auto`, so large sizes get finer details.

## Perf budget
At most 2 families, 3 files, under 100 KB total woff2 (subset to Latin). One variable file replaces 4-6 static weights. Preload only the above-the-fold file. Aim for CLS under 0.05 from font swap.

## prefers-reduced-motion and contrast
Disable axis animation: `@media (prefers-reduced-motion: reduce) { .vf { transition: none; } }`. Outline text fails contrast; keep it decorative, `aria-hidden`, with the real heading beside it. Body text 4.5:1.

## Mobile
Floor the hero at 3.5rem (56 px) so a 9-letter word fits at 360 px: check the longest word, not the average. Prefer `overflow-wrap: anywhere` as a safety net. Keep body at 16 px minimum to stop iOS zoom on inputs.

## Common mistakes
- Fluid sizes in `vw` alone: zoom and user font settings break. Always mix with `rem`.
- Preloading every weight; preload one.
- `font-display: block` on the hero (invisible text); use swap or optional.
- Letter-spacing in px on fluid type; use `em`.
- Animating `font-size` per frame (layout); animate `transform: scale` or axes on short text only.

Related: [text-reveal.md](text-reveal.md), [layout-and-grids.md](layout-and-grids.md), [color-and-texture.md](color-and-texture.md), [../../color-type.md](../../color-type.md), [../../ui-rules.md](../../ui-rules.md).
Sources (2026-12-19): https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap-style, https://developer.mozilla.org/en-US/docs/Web/CSS/size-adjust, https://fonts.google.com, https://www.fontshare.com.
