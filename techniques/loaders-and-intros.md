# Loaders and intros

What: a counter preloader, a curtain or clip-path reveal, and the hero entrance that follows, orchestrated in one GSAP timeline. The rule that separates polish from damage: the real content is already in the DOM and paints on time; the loader is an overlay that gets removed.

Seen on: Locomotive, Active Theory, Immersive Garden (branded counters and curtain intros).

## Counter preloader + curtain (vanilla, tested)
```html test=loader-counter
<div class="loader" style="position:fixed;inset:0;z-index:99;background:#111;color:#fff;display:grid;place-items:end start;padding:4vw;font:700 18vw system-ui"><span class="num">0</span></div>
<main><h1 class="hero" style="font:700 10vw system-ui;margin:20vh 4vw">Studio</h1></main>
```
```js test=loader-counter
import gsap from 'gsap'
const count = { v: 0 }, num = document.querySelector('.num')
const tl = gsap.timeline({
  defaults: { ease: 'expo.out' },
  onComplete: () => { document.querySelector('.loader').remove(); sessionStorage.setItem('seen', '1') }
})
tl.to(count, { v: 100, duration: 0.6, ease: 'power2.inOut', onUpdate: () => { num.textContent = Math.round(count.v) } })
  .to('.loader', { clipPath: 'inset(0% 0% 100% 0%)', duration: 0.5, ease: 'expo.inOut' }, '+=0.05')
  .from('.hero', { yPercent: 100, opacity: 0, duration: 0.5 }, '-=0.3')
window.__tl = tl
```
<!-- check test=loader-counter: window.__tl.progress() === 1 && !document.querySelector('.loader') && sessionStorage.getItem('seen') === '1' -->

Real sites run 1.5-2.5 s total; the numbers above are trimmed so the harness can assert. The counter is theatre: tie it to real progress only if there is something heavy (WebGL textures, video), using `count.v` driven by a loader callback with `gsap.to(count, { v: realPercent, duration: 0.4, overwrite: true })`.

## First visit only (tested)
```html test=loader-once
<div class="loader" style="position:fixed;inset:0;z-index:99;background:#111"></div>
<h1 class="hero" style="margin:20vh 4vw;font:700 10vw system-ui">Studio</h1>
```
```js test=loader-once
import gsap from 'gsap'
const seen = sessionStorage.getItem('seen') === '1'
const loader = document.querySelector('.loader')
if (seen) { loader.remove(); gsap.set('.hero', { clearProps: 'all' }) }
else {
  sessionStorage.setItem('seen', '1')
  window.__tl = gsap.timeline({ defaults: { ease: 'expo.out' }, onComplete: () => loader.remove() })
    .to(loader, { yPercent: -100, duration: 0.9, ease: 'expo.inOut', delay: 0.2 })
    .from('.hero', { y: 60, opacity: 0, duration: 0.8 }, '-=0.4')
}
```
<!-- check test=loader-once: window.__tl.progress() === 1 && !document.querySelector('.loader') -->

Set the flag at start, not at the end, so a refresh mid-intro does not replay it. Use `localStorage` plus a timestamp if returning visitors after a day should see it again.

## Never block LCP
- Hero text and image are real HTML in the first response. The overlay is `position: fixed` and covers them; it never replaces them.
- Do not hide content with `display:none` or `opacity:0` in CSS before JS runs. Set the hidden start state from JS (`gsap.from` / `fromTo`), or in CSS under `html.js` only after a script has added the class.
- Overlay timeout: if JS fails, a CSS animation removes it anyway:
```css
.loader { animation: loader-fail 0s 4s forwards; }
@keyframes loader-fail { to { visibility: hidden; pointer-events: none; } }
```
- Preload only what the first screen needs (hero image, one font via `font-display: swap`). Do not make users wait for every asset.

## Timeline orchestration
One timeline, `defaults` for shared ease and duration, position strings for overlap: `'-=0.3'` starts before the previous ends, `'<'` starts with the previous, `'label+=0.2'` anchors to a label. Order: counter, curtain out, hero text lines (`stagger: 0.08`), nav and secondary UI last (`'-=0.4'`). Start Lenis (`lenis.stop()` before, `lenis.start()` in `onComplete`) so the page does not scroll under the loader.

## Premium settings
1. Curtain: `expo.inOut` 0.9-1.1 s, or `cubic-bezier(.16,1,.3,1)` for CSS-only.
2. Counter: `power2.inOut`, 1.0-1.6 s, tabular figures (`font-variant-numeric: tabular-nums`) so digits do not jitter.
3. Hero text in: `expo.out`, 0.9 s, `stagger: 0.08` per line, `yPercent: 100` inside an `overflow: hidden` line.
4. Total intro under 2.5 s; skippable on click or key.
5. Overlap the hero entrance with the last 30% of the curtain.

## Perf budget
Loader is under 2 KB of CSS/JS and animates only `clip-path`/`transform`/`opacity`. No video or WebGL init in the critical path of the overlay; start those after `onComplete`. Target LCP under 2.5 s with the overlay present; test in Lighthouse mobile with throttling.

## prefers-reduced-motion
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce || sessionStorage.getItem('seen') === '1') {
  document.querySelector('.loader')?.remove()   // no counter, no curtain, content visible at once
} else runIntro()
```

## Mobile
Shorten to about 1.2 s; skip heavy counters on slow connections (`navigator.connection?.saveData`). Use `100svh`/`inset: 0` so the overlay covers the iOS address bar change. Lock scroll with `lenis.stop()` rather than `overflow: hidden` on body.

## Common mistakes
- Hiding the whole page until `window.onload`: LCP and bounce both suffer.
- Loader replays on every route change: gate with `sessionStorage`.
- Counter reaches 100 long before the page is ready (fake) or sits at 99 (stuck): cap the wait and fall through.
- Overlay never removed from the DOM: it still eats pointer events; call `.remove()`.
- No fallback if JS errors: add the CSS timeout above.

Related: [smooth-scroll.md](smooth-scroll.md), [micro-interactions.md](micro-interactions.md), [svg-and-morph.md](svg-and-morph.md), [accessibility-with-motion.md](accessibility-with-motion.md), [performance-for-wow.md](performance-for-wow.md). Sources: https://gsap.com/docs/v3/GSAP/Timeline/, https://web.dev/articles/lcp, https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage (2026-12-19).
