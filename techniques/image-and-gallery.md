# Image and gallery effects

What: the image layer of award sites: masked reveals, scrubbed parallax, cursor-following previews, hover distortion and drag galleries. Most of it is `clip-path` and `transform` driven by GSAP; real WebGL is only needed for shader-grade distortion.

Seen on: Cuberto, Locomotive, Aristide Benoist (reveals, hover-follow lists, drag sliders); Lusion and Resn for the WebGL end.

## Clip-path image reveal (vanilla, tested)
```html test=img-reveal
<div style="height:100vh;display:grid;place-items:center"><div class="frame" style="width:50vw;height:60vh;overflow:hidden"><img class="pic" alt="" style="width:100%;height:100%;object-fit:cover;background:linear-gradient(135deg,#e33,#36c)" src="data:image/gif;base64,R0lGODlhAQABAAAAACw="></div></div>
```
```js test=img-reveal
import gsap from 'gsap'
const tl = gsap.timeline({ defaults: { ease: 'expo.out', duration: 1.1 } })
tl.fromTo('.frame', { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)' })
  .fromTo('.pic', { scale: 1.3 }, { scale: 1 }, 0)   // counter-scale inside the mask
window.__tl = tl
```
<!-- check test=img-reveal: window.__tl.progress() === 1 && getComputedStyle(document.querySelector('.frame')).clipPath !== 'none' -->

For reveal on scroll add `scrollTrigger: { trigger: '.frame', start: 'top 85%', once: true }` to the timeline.

## Parallax image with scrub (tested)
```html test=img-parallax
<section style="height:120vh"></section>
<div class="wrap" style="height:60vh;overflow:hidden"><img class="par" alt="" style="width:100%;height:130%;object-fit:cover;background:#357" src="data:image/gif;base64,R0lGODlhAQABAAAAACw="></div>
<section style="height:120vh"></section>
```
```js test=img-parallax
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)
gsap.fromTo('.par', { yPercent: -12 }, { yPercent: 12, ease: 'none', scrollTrigger: { trigger: '.wrap', start: 'top bottom', end: 'bottom top', scrub: true } })
window.__st = ScrollTrigger
```
<!-- check test=img-parallax: window.__st.getAll().length === 1 -->

The image is taller than its mask (130%) so the travel never exposes an edge. `ease: 'none'` is required with scrub.

## Hover image-follow list (tested)
```html test=img-follow
<ul class="list" style="font:700 6vw system-ui;list-style:none;padding:10vh 5vw"><li data-c="#e33">Alpha</li><li data-c="#3a6">Beta</li><li data-c="#36c">Gamma</li></ul>
<div class="preview" style="position:fixed;left:0;top:0;width:220px;height:280px;pointer-events:none;opacity:0;scale:.6"></div>
```
```js test=img-follow
import gsap from 'gsap'
const pv = document.querySelector('.preview')
const x = gsap.quickTo(pv, 'x', { duration: 0.6, ease: 'power3.out' })
const y = gsap.quickTo(pv, 'y', { duration: 0.6, ease: 'power3.out' })
addEventListener('pointermove', e => { x(e.clientX + 24); y(e.clientY - 140) })
document.querySelectorAll('.list li').forEach(li => {
  li.addEventListener('pointerenter', () => { pv.style.background = li.dataset.c; gsap.to(pv, { opacity: 1, scale: 1, duration: 0.5, ease: 'expo.out', overwrite: true }) })
  li.addEventListener('pointerleave', () => gsap.to(pv, { opacity: 0, scale: 0.6, duration: 0.4, ease: 'power3.in', overwrite: true }))
})
window.__pv = pv
```
<!-- check test=img-follow: (li => new Promise(r => { li.dispatchEvent(new Event('pointerenter')); setTimeout(() => r(+getComputedStyle(window.__pv).opacity > 0.9), 800) }))(document.querySelector('.list li')) -->

## Hover distortion without WebGL: SVG feTurbulence + feDisplacementMap (tested)
```html test=img-displace
<svg width="0" height="0" style="position:absolute"><filter id="warp"><feTurbulence type="fractalNoise" baseFrequency="0.01 0.02" numOctaves="2" result="n"/><feDisplacementMap id="disp" in="SourceGraphic" in2="n" scale="0" xChannelSelector="R" yChannelSelector="G"/></filter></svg>
<div class="card" style="width:40vw;height:50vh;margin:10vh auto;background:repeating-linear-gradient(45deg,#e33 0 20px,#fff 20px 40px);filter:url(#warp)"></div>
```
```js test=img-displace
import gsap from 'gsap'
const disp = document.querySelector('#disp'), card = document.querySelector('.card')
card.addEventListener('pointerenter', () => gsap.to(disp, { attr: { scale: 60 }, duration: 0.6, ease: 'power3.out' }))
card.addEventListener('pointerleave', () => gsap.to(disp, { attr: { scale: 0 }, duration: 0.8, ease: 'expo.out' }))
```
<!-- check test=img-displace: (c => new Promise(r => { c.dispatchEvent(new Event('pointerenter')); setTimeout(() => r(+document.querySelector('#disp').getAttribute('scale') > 20), 700) }))(document.querySelector('.card')) -->

Only the `scale` attribute animates (cheap); keep `baseFrequency` static. Filters repaint the element every frame: use on one or two images, not a grid.

## Draggable infinite gallery (tested)
```html test=img-drag
<div class="gal" style="position:relative;height:40vh;overflow:hidden;touch-action:pan-y"><div class="c" style="position:absolute;left:0;top:0;width:220px;height:100%;background:#e33"></div><div class="c" style="position:absolute;left:0;top:0;width:220px;height:100%;background:#3a6"></div><div class="c" style="position:absolute;left:0;top:0;width:220px;height:100%;background:#36c"></div><div class="c" style="position:absolute;left:0;top:0;width:220px;height:100%;background:#fa0"></div></div>
```
```js test=img-drag
import gsap from 'gsap'
import { Draggable } from 'gsap/Draggable'
gsap.registerPlugin(Draggable)
const items = gsap.utils.toArray('.c'), step = 240, total = step * items.length
const wrap = gsap.utils.wrap(-step, total - step)
const render = x => items.forEach((el, i) => gsap.set(el, { x: wrap(i * step + x) }))
const proxy = document.createElement('div')
Draggable.create(proxy, { trigger: '.gal', type: 'x', onDrag() { render(this.x) } })
render(0); window.__render = render; window.__items = items; window.gsap = gsap
```
<!-- check test=img-drag: (window.__render(-300), gsap.getProperty(window.__items[0], 'x') >= -240) -->

Add `InertiaPlugin` (free since GSAP 3.13) with `inertia: true` for flick momentum; not tested here.

## WebGL hover distortion
For shader-grade ripple or RGB split, use a textured plane in OGL or three with a `uMouse`/`uStrength` uniform eased with `gsap.to(uniform, { value })`. Setup and plane code live in [webgl-hero.md](webgl-hero.md).

## Premium settings
1. Reveal: `expo.out` (or `cubic-bezier(.16,1,.3,1)`), 1.0-1.4 s, inner image `scale 1.3 -> 1` over the same time.
2. Parallax: `yPercent` +-10 to 15, `scrub: true` (or `scrub: 0.6` for a soft lag), never more than 20.
3. Cursor follow: `quickTo` duration 0.5-0.7, `power3.out`; show with `expo.out` 0.5 s, hide with `power3.in` 0.4 s.
4. Grid reveals: `stagger: { each: 0.08, from: 'start' }`, row by row.
5. Distortion scale 40-80 on hover, out slower than in (0.8 s `expo.out`).

## Perf budget
Animate only `clip-path`, `transform`, `opacity`. Serve AVIF/WebP with `width`/`height` set; lazy-load below the fold; first image `fetchpriority="high"` and never hidden behind a JS reveal that waits for load. Keep under 12 simultaneously animating images and under 2 SVG-filtered elements.

## prefers-reduced-motion
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce) gsap.set(['.frame', '.pic', '.par'], { clearProps: 'all' })  // show final state, no parallax or reveal
else initImageMotion()
```
Skip the follow-preview and filter hover too (feature-detect `(hover: hover)` as well).

## Mobile
No hover: gate pointer effects with `matchMedia('(hover: hover) and (pointer: fine)')`. Replace follow lists with tap-to-open or inline images. Galleries need `touch-action: pan-y` so vertical scroll still works. Halve parallax range.

## Common mistakes
- Parallax image same height as its mask: edges flash. Oversize it.
- `scrub` with an easing other than `none`: motion feels detached from the scroll.
- Animating `width`/`height`/`top` for reveals: layout thrash. Use `clip-path`.
- Reveal waits for `load` and delays LCP: keep the image in the DOM, mask it with CSS, animate the mask.
- `filter: url()` on full-screen elements: janky on mid phones.

Related: [webgl-hero.md](webgl-hero.md), [scroll-animation.md](scroll-animation.md), [smooth-scroll.md](smooth-scroll.md), [micro-interactions.md](micro-interactions.md), [performance-for-wow.md](performance-for-wow.md). Sources: https://gsap.com/docs/v3/ (ScrollTrigger, Draggable, quickTo), https://developer.mozilla.org/en-US/docs/Web/SVG/Element/feDisplacementMap, https://developer.mozilla.org/en-US/docs/Web/CSS/clip-path (2026-12-19).
