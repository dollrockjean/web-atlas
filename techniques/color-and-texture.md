# Color and texture

What: the finish layer: OKLCH palettes, animated gradients, grain, glass and meshes that make flat CSS feel physical. Palette theory, 60-30-10 and WCAG ratios already live in [../../color-type.md](../../color-type.md); surface and gradient limits in [../../ui-rules.md](../../ui-rules.md). Not repeated here, only the recipes and numbers.

Seen on: Active Theory, Locomotive, Resn (grain, dark luxury palettes, soft mesh gradients). Names only.

## OKLCH palette with color-mix (tested)
Fix hue, step lightness, lower chroma at the ends. Derive hover and tint states with `color-mix(in oklch, ...)` instead of hand-picking hex.
```css test=ct-palette
:root {
  --bg: oklch(14% 0.012 270);
  --surface: oklch(18% 0.014 270);
  --text: oklch(94% 0.01 85);
  --muted: oklch(66% 0.012 270);
  --accent: oklch(78% 0.12 85);
  --accent-hover: color-mix(in oklch, var(--accent), white 18%);
  --accent-wash: color-mix(in oklch, var(--accent) 12%, var(--bg));
}
body { background: var(--bg); color: var(--text); }
.btn { background: var(--accent); color: var(--bg); } .btn:hover { background: var(--accent-hover); }
```
```html test=ct-palette
<button class="btn">Enter</button>
```
<!-- check test=ct-palette: CSS.supports('color','oklch(50% .1 200)') && CSS.supports('color','color-mix(in oklch, red, blue)') && getComputedStyle(document.querySelector('.btn')).backgroundColor !== 'rgba(0, 0, 0, 0)' -->

Dark luxury recipe: bg `oklch(14% 0.012 270)`, surface `oklch(18% 0.014 270)`, hairline `oklch(30% 0.01 270)`, text `oklch(94% 0.01 85)`, one warm accent `oklch(78% 0.12 85)` (gold) used on under 10% of the area, plus grain at 6-8% (below). Light editorial recipe: paper `oklch(97% 0.012 85)`, ink `oklch(20% 0.01 60)`, rule `oklch(85% 0.01 85)`, accent `oklch(58% 0.19 30)` (vermilion) for one word or link per view. Never pure `#000` or `#fff`.

## Animated gradient with @property (tested)
`@property` makes the angle animatable (Baseline 2024, MDN 2026-12-19). Without it the gradient jumps instead of rotating.
```css test=ct-prop
@property --angle { syntax: '<angle>'; inherits: false; initial-value: 0deg; }
.spin { height: 160px; background: conic-gradient(from var(--angle), oklch(70% .15 30), oklch(70% .15 250), oklch(70% .15 30)); animation: turn 12s linear infinite; }
@keyframes turn { to { --angle: 360deg; } }
@media (prefers-reduced-motion: reduce) { .spin { animation: none; } }
```
```html test=ct-prop
<div class="spin"></div>
```
<!-- check test=ct-prop: (() => { const a = getComputedStyle(document.querySelector('.spin')).getPropertyValue('--angle'); return a.trim().endsWith('deg') })() -->

## Grain overlay (tested)
Fixed pseudo-element, SVG `feTurbulence` as data URI (no image request), `pointer-events: none`.
```css test=ct-grain
body::after { content: ''; position: fixed; inset: 0; pointer-events: none; z-index: 100; opacity: .07; mix-blend-mode: overlay;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }
```
```html test=ct-grain
<p>Grain on</p>
```
<!-- check test=ct-grain: getComputedStyle(document.body, '::after').backgroundImage.startsWith('url(') && getComputedStyle(document.body, '::after').pointerEvents === 'none' -->

## Glass, mesh, blend (tested)
```css test=ct-glass
.glass { background: oklch(100% 0 0 / .08); backdrop-filter: blur(16px) saturate(140%); -webkit-backdrop-filter: blur(16px) saturate(140%); border: 1px solid oklch(100% 0 0 / .14); border-radius: 20px; }
.mesh { background: radial-gradient(60% 50% at 20% 20%, oklch(70% .16 300 / .8), transparent 60%), radial-gradient(50% 60% at 80% 30%, oklch(75% .14 200 / .7), transparent 60%), radial-gradient(70% 60% at 50% 100%, oklch(65% .18 20 / .6), transparent 65%), oklch(16% .02 270); }
.blend { mix-blend-mode: difference; color: white; }
```
```html test=ct-glass
<div class="mesh" style="height:200px;padding:40px"><div class="glass" style="padding:24px">Glass</div><h2 class="blend">Blend</h2></div>
```
<!-- check test=ct-glass: getComputedStyle(document.querySelector('.glass')).backdropFilter.includes('blur') && getComputedStyle(document.querySelector('.blend')).mixBlendMode === 'difference' -->

Glass cost: each `backdrop-filter` re-blurs everything behind it every frame it moves. Use on 1-3 small surfaces, not full-screen panels over video.

## Contrast helper (tested)
```js test=ct-contrast
const lin = c => (c /= 255) <= .03928 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4
const L = ([r, g, b]) => .2126 * lin(r) + .7152 * lin(g) + .0722 * lin(b)
export const ratio = (a, b) => { const [x, y] = [L(a), L(b)].sort((p, q) => q - p); return (x + .05) / (y + .05) }
window.__r = ratio([255, 255, 255], [0, 0, 0])
```
<!-- check test=ct-contrast: Math.round(window.__r) === 21 -->

## Premium settings
1. Dark background lightness 12-16%, chroma 0.01-0.02; text 92-95% lightness, never 100%.
2. One accent, chroma 0.10-0.15 on dark, 0.17-0.20 on light; accent under 10% of area.
3. Grain `opacity: .05-.08`, tile 200 px, `baseFrequency: .7-.9`; stronger than .1 reads as dirt.
4. Glass: `blur(12-20px)`, fill alpha `.06-.12`, 1 px border alpha `.12-.18`.
5. Mesh: 3-4 radial layers, each 50-70% size, alpha .6-.8, hues within 80-120 degrees; animate position with `transform` on a pseudo-element, not the gradient stops.

## Perf budget
Grain: one fixed layer, no animation (animated grain forces repaints; if wanted, `steps(6)` transform at 8 fps). Blur on at most 3 elements; total blurred area under about 30% of the viewport. Gradient layers: 4 max; animate `transform`/`opacity` of a pre-painted layer.

## prefers-reduced-motion and contrast
Stop `@property` and mesh animation under `reduce`. Glass text needs 4.5:1 against the worst pixel behind it: add a darker fill (alpha .3) or test with the helper. `@media (prefers-contrast: more)` removes grain and glass blur and sets solid surfaces. Fallback: `@supports not (backdrop-filter: blur(1px))` uses `oklch(18% .014 270 / .92)`.

## Mobile
Drop blur radius to 8-10 px and remove mix-blend-mode on full-screen layers (Safari repaint cost). Grain stays (cheap if static). Check OLED black: `oklch(14%)` avoids smear that pure black causes on scroll.

## Common mistakes
- Grain above the page without `pointer-events: none`: kills clicks.
- Gradients in sRGB: gray dead zone in the middle; add `in oklch` interpolation: `linear-gradient(in oklch, a, b)`.
- Animating `background-position` on huge gradients (repaint each frame).
- Glass over a flat color: nothing to blur, looks like a gray box. Needs detail behind.
- Gradient text and heavy glow breaks the "one gradient, one glow" rule in ui-rules.

Related: [typography-craft.md](typography-craft.md), [layout-and-grids.md](layout-and-grids.md), [image-and-gallery.md](image-and-gallery.md), [../../color-type.md](../../color-type.md), [../../ui-rules.md](../../ui-rules.md).
Sources (2026-12-19): https://developer.mozilla.org/en-US/docs/Web/CSS/@property, https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch, https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix, https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter.
