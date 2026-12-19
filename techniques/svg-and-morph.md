# SVG animation and morphing

What: line-draw logos, shape morphs, motion along a path and gooey blob effects. As of GSAP 3.13+ DrawSVGPlugin, MorphSVGPlugin and MotionPathPlugin are free (all in `gsap@3.15.1`, checked 2026-12-19) and import from `gsap/DrawSVGPlugin`, `gsap/MorphSVGPlugin`, `gsap/MotionPathPlugin`.

Seen on: Immersive Garden, Cuberto, Resn (logo draws, blob and shape transitions, path-driven motion).

## Line-draw logo (vanilla, tested)
```html test=svg-draw
<svg viewBox="0 0 200 100" width="400"><path class="ln" d="M10 80 L50 20 L90 80 L130 20 L170 80" fill="none" stroke="#e33" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
```
```js test=svg-draw
import gsap from 'gsap'
import { DrawSVGPlugin } from 'gsap/DrawSVGPlugin'
gsap.registerPlugin(DrawSVGPlugin)
const tw = gsap.fromTo('.ln', { drawSVG: '0%' }, { drawSVG: '100%', duration: 1, ease: 'power2.inOut' })
window.__tw = tw
```
<!-- check test=svg-draw: window.__tw.progress() === 1 && document.querySelector('.ln').style.strokeDasharray !== '' -->

`drawSVG: '20% 80%'` draws a segment; tween both ends for a travelling dash. Strokes only: convert filled glyphs to outlines or draw the stroke first, then fade the fill in.

## Shape morph (tested)
```html test=svg-morph
<svg viewBox="0 0 200 200" width="300"><path id="a" d="M100 20 L180 180 L20 180 Z" fill="#36c"/><path id="b" d="M100 20 C160 20 180 80 180 100 C180 160 140 180 100 180 C50 180 20 150 20 100 C20 50 50 20 100 20 Z" fill="none" visibility="hidden"/></svg>
```
```js test=svg-morph
import gsap from 'gsap'
import { MorphSVGPlugin } from 'gsap/MorphSVGPlugin'
gsap.registerPlugin(MorphSVGPlugin)
const from = document.querySelector('#a').getAttribute('d')
const tw = gsap.to('#a', { morphSVG: { shape: '#b', shapeIndex: 'auto' }, duration: 1, ease: 'expo.inOut' })
window.__tw = tw; window.__from = from
```
<!-- check test=svg-morph: window.__tw.progress() === 1 && document.querySelector('#a').getAttribute('d') !== window.__from -->

Both paths need similar point counts or `shapeIndex` tuning; `shapeIndex: 'auto'` finds the least twisty match (slower to compute: run it once, not per frame). Use `type: 'rotational'` for rotation-like morphs.

## Follow a path (tested)
```html test=svg-motionpath
<svg viewBox="0 0 400 200" width="600"><path id="track" d="M20 150 C120 0 280 300 380 50" fill="none" stroke="#999"/><circle class="dot" r="8" fill="#e33"/></svg>
```
```js test=svg-motionpath
import gsap from 'gsap'
import { MotionPathPlugin } from 'gsap/MotionPathPlugin'
gsap.registerPlugin(MotionPathPlugin)
const tw = gsap.to('.dot', { motionPath: { path: '#track', align: '#track', alignOrigin: [0.5, 0.5], autoRotate: true }, duration: 1, ease: 'none' })
window.__tw = tw; window.gsap = gsap
```
<!-- check test=svg-motionpath: window.__tw.progress() === 1 && Math.abs(gsap.getProperty('.dot', 'x')) > 100 -->

For scroll-driven travel, replace `duration` with `scrollTrigger: { trigger, scrub: true }` and keep `ease: 'none'`.

## Gooey effect (CSS + SVG filter, tested)
```html test=svg-goo
<svg width="0" height="0" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="12" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -9"/></filter></svg>
<div class="goo" style="position:relative;width:300px;height:200px;filter:url(#goo)"><i class="b1" style="position:absolute;left:40px;top:70px;width:60px;height:60px;border-radius:50%;background:#e33"></i><i class="b2" style="position:absolute;left:40px;top:70px;width:60px;height:60px;border-radius:50%;background:#e33"></i></div>
```
```js test=svg-goo
import gsap from 'gsap'
const tw = gsap.to('.b2', { x: 140, duration: 1, ease: 'expo.inOut', yoyo: true, repeat: 1 })
window.__tw = tw
```
<!-- check test=svg-goo: window.__tw.isActive() || window.__tw.progress() > 0 -->

The matrix alpha row (`20 -9`) is the threshold: higher first number = sharper edges. Blobs must share one colour.

## Lottie or Rive vs SVG (comparison only, untested)
- Hand-made SVG + GSAP: logos, icons, line art, morphs. Smallest weight, full code control, accessible text.
- Lottie (`lottie-web`/dotLottie): designer exports from After Effects; good for illustrated micro-scenes. 50-250 KB runtime, JSON per animation, weaker for interaction.
- Rive: state-machine, pointer-reactive characters and UI. WASM runtime, best interactivity, needs the Rive editor.
Default to SVG; reach for Lottie when a motion designer hands over AE files, Rive when the animation reacts to input.

## Premium settings
1. Draw: `power2.inOut`, 1.0-1.6 s; stagger multi-path logos `0.12-0.2`.
2. Morph: `expo.inOut`, 0.9-1.3 s; `shapeIndex: 'auto'`.
3. Path travel: `ease: 'none'` for scrub, `power1.inOut` for timed runs; `autoRotate: true`.
4. Gooey: `stdDeviation` 8-14, alpha matrix `18 -7` to `22 -10`, move blobs with `expo.inOut`.
5. Set `stroke-linecap: round`, `vector-effect: non-scaling-stroke` for consistent line weight.

## Perf budget
SVG paths under about 200 points each, under 20 animated paths at once. A gooey or blur filter re-rasterises per frame: limit to a region under roughly 400x400 on mobile, never full-screen. Inline the SVG; do not animate `<img src=*.svg>`.

## prefers-reduced-motion
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce) gsap.set('.ln', { drawSVG: '100%' })   // show finished drawing
else gsap.fromTo('.ln', { drawSVG: '0%' }, { drawSVG: '100%', duration: 1 })
```
For morphs, set the end shape; for gooey, drop the filter (`filter: none`).

## Mobile
Lower filter areas, skip gooey on low-end (`navigator.hardwareConcurrency <= 4`), prefer drawn lines over full-screen morphs. Test Safari: `filter: url()` on HTML elements is slow there; apply filters to SVG groups when you can.

## Common mistakes
- DrawSVG on a filled shape with no stroke: nothing shows.
- Morphing between paths with very different point counts: tangled midpoints.
- Not registering the plugin: tween silently animates nothing.
- Gooey filter on an element with text: text blobs too. Filter only a shape layer.
- Missing `viewBox` makes SVG scale unpredictably.

Related: [micro-interactions.md](micro-interactions.md), [loaders-and-intros.md](loaders-and-intros.md), [image-and-gallery.md](image-and-gallery.md), [accessibility-with-motion.md](accessibility-with-motion.md). Sources: https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/, https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/, https://gsap.com/docs/v3/Plugins/MotionPathPlugin/, https://lottiefiles.com, https://rive.app (2026-12-19).
