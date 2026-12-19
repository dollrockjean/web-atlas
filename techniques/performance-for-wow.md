# Performance for wow (60 fps, LCP under 2.5 s, with heavy effects)

What: the rules that let a WebGL hero, scrubbed GSAP timelines and big imagery coexist with good Core Web Vitals. Pattern: real content and the LCP image paint first from plain HTML; everything heavy is progressive enhancement that loads after first paint and can be paused.

Thresholds (checked against web.dev, 2026-12-19, 75th percentile of real users): LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1.

Skipped here (see web.dev, MDN and WCAG 2.2 in `resources.md`): generic image/lazy-loading basics, caching headers, third-party script hygiene, generic Core Web Vitals fixes. This file covers only what is specific to effect-heavy sites.

## 1. Content first, canvas second (tested)
The LCP element is an `<img>` or text in the DOM, never the canvas. The canvas sits behind it and fades in when ready.
```html test=perf-lazy
<section id="hero" style="position:relative;min-height:80vh;display:grid;place-items:center">
  <img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="" width="1600" height="900" fetchpriority="high" decoding="async" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
  <h1 style="position:relative">Hero</h1>
  <canvas id="gl" aria-hidden="true" style="position:absolute;inset:0;opacity:0;transition:opacity .6s"></canvas>
</section>
<div style="height:200vh"></div>
```
```js test=perf-lazy
const hero = document.querySelector('#hero')
let started = false
async function boot() {
  if (started) return; started = true
  const { default: gsap } = await import('gsap')      // stand-in for import('./webgl-hero.js'); separate chunk in a bundler
  const canvas = hero.querySelector('canvas')
  canvas.style.opacity = 1; window.__booted = !!gsap
}
// 1) start only after first paint (idle), 2) only when the hero is on screen
const idle = window.requestIdleCallback || ((f) => setTimeout(f, 200))
addEventListener('load', () => idle(() => {
  new IntersectionObserver(([e], io) => { if (e.isIntersecting) { io.disconnect(); boot() } }, { rootMargin: '200px' }).observe(hero)
}))
```
<!-- check test=perf-lazy: window.__booted === true -->

## 2. Render loop discipline
```js
const MAX_DPR = 1.75                                  // 2 on desktop heroes, 1.5 on phones; 3x phones cost 2.25x the fill of 2x
renderer.setPixelRatio(Math.min(devicePixelRatio, MAX_DPR))
let visible = true, tabOn = !document.hidden
new IntersectionObserver(([e]) => (visible = e.isIntersecting)).observe(canvas)
document.addEventListener('visibilitychange', () => (tabOn = !document.hidden))
gsap.ticker.add(() => { if (visible && tabOn) renderer.render(scene, camera) })  // no work when offscreen or hidden
```
- Adaptive quality: if the average frame time over 30 frames exceeds 20 ms, drop DPR by 0.25 (floor 1) and disable post-processing first.
- OffscreenCanvas in a Worker (`canvas.transferControlToOffscreen()`) keeps the main thread free for scroll and input; worth it for heavy shaders, but needs a worker-safe renderer (three.js and ogl both run there) and you must forward resize and pointer events by `postMessage`. Safari support is recent; feature-detect and fall back to the main thread.

## 3. Assets
- LCP image: AVIF first, WebP fallback, `<picture>` plus `srcset`/`sizes`, explicit `width`/`height`, `fetchpriority="high"`, never `loading="lazy"`. Preload only if it is a CSS background or discovered late: `<link rel="preload" as="image" href="hero.avif" fetchpriority="high">`.
- Textures: ship KTX2 (Basis Universal) and transcode on the GPU. A 2048 px JPEG is about 16 MB in VRAM; the same in KTX2 is 2-4 MB and decodes off the main thread. Use `KTX2Loader` (three) with the transcoder files self-hosted. Power-of-two sizes, mipmaps on, max 2048 for backgrounds.
- Models: Draco or Meshopt compressed glTF, under 1 MB over the wire for a hero object.
- Fonts: preload only the one or two files used above the fold, `font-display: swap`, and a metric-matched fallback so the swap does not shift layout.
```css
@font-face { font-family: "Display"; src: url(/f/display.woff2) format("woff2"); font-display: swap; }
@font-face { font-family: "Display Fallback"; src: local("Arial"); size-adjust: 104%; ascent-override: 92%; descent-override: 24%; line-gap-override: 0%; }
h1 { font-family: "Display", "Display Fallback", sans-serif; }
```
Tune the override numbers with a font-metrics tool per font; the values above are placeholders.
- Offscreen sections: `content-visibility: auto; contain-intrinsic-size: auto 800px;` skips layout and paint until near the viewport. Do not put it on sections that ScrollTrigger pins or measures before they are visible (call `ScrollTrigger.refresh()` after, or leave those sections alone).

## 4. Animate on the compositor, avoid layout thrash
- Animate only `transform`, `opacity` (and `filter` on small layers). Never `top/left/width/height/margin`.
- `will-change: transform` only on elements that animate right now; add on interaction/enter, remove on complete. A page full of permanent `will-change` exhausts GPU memory.
- Pointer-driven effects: write with `gsap.quickTo` or `gsap.quickSetter` (reuse one tween, no allocation per event), read layout (`getBoundingClientRect`) once and cache it, never read and write alternately in one frame.
```js test=perf-quick
import gsap from 'gsap'
document.body.insertAdjacentHTML('beforeend', '<div id="dot" style="width:20px;height:20px;background:#e33"></div>')
const xTo = gsap.quickTo('#dot', 'x', { duration: 0.4, ease: 'power3' })
const yTo = gsap.quickTo('#dot', 'y', { duration: 0.4, ease: 'power3' })
const setOpacity = gsap.quickSetter('#dot', 'opacity')
addEventListener('pointermove', (e) => { xTo(e.clientX); yTo(e.clientY) })
xTo(120); yTo(80); setOpacity(0.5)
window.__dot = document.querySelector('#dot'); window.gsap = gsap
```
<!-- check test=perf-quick: Math.round(gsap.getProperty(window.__dot, 'opacity') * 10) === 5 -->
- `ScrollTrigger.refresh()`: call once after `document.fonts.ready` and after hero images decode, not on every image load. Debounce resize; avoid calling it inside scroll handlers.

## 5. Bundle
Split by route and by effect: the entry bundle holds layout, GSAP core and ScrollTrigger; WebGL, Lottie, Rive and heavy plugins are `import()` chunks. Tree-shake three (`import { WebGLRenderer } from 'three'`) or choose ogl (about 30 KB) for a single shader hero. Defer analytics and chat widgets until after `load` plus idle.

## Budget table (premium defaults)
| Item | Budget |
|---|---|
| Critical JS (entry, gzip) | <= 90 KB; with GSAP+ScrollTrigger about 45 KB of it |
| WebGL chunk (gzip) | <= 200 KB (three tree-shaken) or <= 40 KB (ogl) |
| Total JS on first view | <= 300 KB gzip |
| Draw calls per frame | <= 100 desktop, <= 50 mobile (merge, instance) |
| Triangles | <= 300k desktop, <= 100k mobile |
| Texture memory | <= 64 MB desktop, <= 32 MB mobile (width x height x 4 x 1.33 per uncompressed texture) |
| LCP image over the wire | <= 150 KB AVIF at 1600 px |
| LCP / INP / CLS | <= 2.5 s / <= 200 ms / <= 0.1 |
| Frame time | <= 16.6 ms (60 fps); long task <= 50 ms |
Test on a throttled mid Android profile (4x CPU slowdown), not your dev machine.

## In-page monitor (tested)
Paste in dev only. Guards each entry type because support varies (Firefox lacks `largest-contentful-paint` and `layout-shift`, and `longtask` in some versions; the tested run therefore proves the guard path, not every metric).
```js test=perf-monitor
const stats = { fps: 0, lcp: null, cls: 0, longTasks: 0, supported: PerformanceObserver.supportedEntryTypes }
const watch = (type, fn) => { if (PerformanceObserver.supportedEntryTypes.includes(type)) new PerformanceObserver((l) => l.getEntries().forEach(fn)).observe({ type, buffered: true }) }
watch('largest-contentful-paint', (e) => (stats.lcp = Math.round(e.startTime)))
watch('layout-shift', (e) => { if (!e.hadRecentInput) stats.cls += e.value })
watch('longtask', () => stats.longTasks++)
let frames = 0, t0 = performance.now()
;(function loop(t) { frames++; if (t - t0 >= 1000) { stats.fps = Math.round((frames * 1000) / (t - t0)); frames = 0; t0 = t } requestAnimationFrame(loop) })(t0)
window.__stats = stats
```
<!-- check test=perf-monitor: window.__stats.fps >= 0 && Array.isArray(window.__stats.supported) -->
Headless fps is not representative; use the check only for "runs without errors".

## How to measure
- Lab: `npx lighthouse https://example.com --preset=desktop --view` (omit preset for the default mobile run; run 3 times and take the median).
- DevTools Performance panel: record with 4x CPU throttle, look for long tasks (red corner), layout/recalc purple blocks during scroll, and the Frames lane for drops. Enable Rendering > Paint flashing and Layer borders to find repaint regions.
- Field: `web-vitals` library or CrUX; lab numbers do not replace them.

## Common mistakes
- The canvas or a Lottie is the LCP element, so LCP waits for JS and shader compile.
- `loading="lazy"` on the hero image, or no `fetchpriority`.
- Importing three/GSAP plugins statically in the entry bundle.
- rAF loop running when the tab is hidden or the canvas is offscreen.
- Uncapped DPR on 3x phones.
- Permanent `will-change`, or `filter: blur()` on full-screen layers.
- Calling `ScrollTrigger.refresh()` before fonts and images settle, or reading layout inside `mousemove`.
- Fonts swapping with no `size-adjust`, causing CLS in the headline.

Related: [smooth-scroll.md](smooth-scroll.md), [scroll-animation.md](scroll-animation.md), [webgl-hero.md](webgl-hero.md), [accessibility-with-motion.md](accessibility-with-motion.md).

Sources (all read 2026-12-19): https://web.dev/articles/vitals (LCP 2.5 s, CLS 0.1), https://web.dev/articles/inp (INP 200 ms), https://web.dev/articles/optimize-lcp, https://web.dev/articles/fetch-priority, https://web.dev/articles/font-best-practices, https://web.dev/articles/content-visibility, https://gsap.com/docs/v3/GSAP/gsap.quickTo/, https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/supportedEntryTypes_static, https://github.com/KhronosGroup/KTX-Software.
