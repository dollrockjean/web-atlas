# Smooth scroll (Lenis)

What: Lenis (darkroom.engineering, MIT, `lenis@1.3.32`, checked 2026-12-19) replaces jerky wheel steps with an eased glide while keeping native scrollbar, `position: sticky`, anchors and keyboard. It is the scroll layer under most award sites (Locomotive moved to it too). Do not use GSAP ScrollSmoother and Lenis together; pick one (Lenis).

Seen on: Darkroom Engineering sites, Locomotive Scroll v5 sites, most Awwwards SOTD portfolios built with GSAP.

## Minimal (vanilla, tested)
```html test=lenis-basic
<main style="height:400vh;background:linear-gradient(#111,#ddd)"><h1 style="position:sticky;top:40vh;color:#fff;font:700 8vw system-ui">Scroll</h1></main>
```
```js test=lenis-basic
import Lenis from 'lenis'
const lenis = new Lenis({ lerp: 0.1, smoothWheel: true, anchors: true })
function raf(t) { lenis.raf(t); requestAnimationFrame(raf) }
requestAnimationFrame(raf)
window.__lenis = lenis
```
<!-- check test=lenis-basic: (lenis => { lenis.scrollTo(800, { immediate: true }); return Math.round(lenis.scroll) === 800 })(window.__lenis) -->

Lenis also needs this CSS (from its README) so native and smooth scroll do not fight:
```css test=lenis-css
html.lenis, html.lenis body { height: auto; }
.lenis:not(.lenis-autoToggle).lenis-stopped { overflow: clip; }
.lenis [data-lenis-prevent] { overscroll-behavior: contain; }
.lenis.lenis-smooth iframe { pointer-events: none; }
```

## With GSAP ScrollTrigger (the default pairing, tested)
```html test=lenis-gsap
<section style="height:100vh;display:grid;place-items:center"><h1>Hello</h1></section>
<section style="height:100vh;display:grid;place-items:center"><div class="box" style="width:120px;height:120px;background:#e33"></div></section>
<section style="height:100vh"></section>
```
```js test=lenis-gsap
import Lenis from 'lenis'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)

const lenis = new Lenis({ lerp: 0.1 })
lenis.on('scroll', ScrollTrigger.update)            // keep triggers in sync
gsap.ticker.add((time) => lenis.raf(time * 1000))   // one clock for everything
gsap.ticker.lagSmoothing(0)                         // no catch-up jumps after a slow frame

gsap.to('.box', { x: 400, rotation: 180, scrollTrigger: { trigger: '.box', start: 'top 80%', end: 'bottom 20%', scrub: true } })
window.__lenis = lenis; window.__st = ScrollTrigger
```
<!-- check test=lenis-gsap: window.__st.getAll().length === 1 -->

## Premium settings
1. `lerp: 0.08-0.12` (0.1 default feel). Lower = floatier, more "luxury"; below 0.06 feels laggy. Alternative: `duration: 1.2` with an exponential easing `t => Math.min(1, 1.001 - Math.pow(2, -10 * t))`.
2. Leave `wheelMultiplier` at 1; raise to 1.2 only on very long pages.
3. `syncTouch: false` (default). Native touch inertia already feels right; forcing smoothing on phones feels wrong and breaks pull-to-refresh.
4. Single clock: drive Lenis from `gsap.ticker`, never from a second `requestAnimationFrame`, and call `lagSmoothing(0)`.
5. Scroll-to with an offset and ease: `lenis.scrollTo('#work', { offset: -80, duration: 1.4 })`.

## Perf budget
Lenis itself is about 3 KB gzip and costs under 0.2 ms per frame. The cost is what you animate on scroll: animate only `transform`/`opacity`, keep pinned sections under 5, avoid `filter: blur` on large layers.

## prefers-reduced-motion
Do not create Lenis when the user asks for less motion:
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
const lenis = reduce ? null : new Lenis({ lerp: 0.1 })
```
Anchor links, find-in-page and keyboard keep working because Lenis never replaces the native scroller.

## Mobile
Leave touch native (`syncTouch` false). Test iOS Safari address-bar resize: use `100svh`/`100lvh`, not `100vh`, for pinned heroes, and call `ScrollTrigger.refresh()` after fonts and images load.

## Common mistakes
- Forgetting `lenis.on('scroll', ScrollTrigger.update)`: scrubbed animations stutter or lag one frame.
- Two RAF loops (Lenis own `autoRaf` plus gsap ticker) double-advance; use one.
- Modals and menus scroll the page behind them: call `lenis.stop()` on open, `lenis.start()` on close, and put `data-lenis-prevent` on inner scrollers (cookie panels, textareas, maps).
- `overflow-x: hidden` on `body` kills sticky; use `overflow-x: clip`.
- Not destroying on route change (SPA/Astro transitions): `lenis.destroy()` then recreate.

Related: [scroll-animation.md](scroll-animation.md), [accessibility-with-motion.md](accessibility-with-motion.md), [performance-for-wow.md](performance-for-wow.md). Sources: https://github.com/darkroomengineering/lenis (README, 2026-12-19).
