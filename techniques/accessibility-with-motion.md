# Accessibility with motion (reduced motion done properly)

What: how to keep award-level animation usable for people with vestibular disorders, motion sensitivity, low vision, keyboard-only use and screen readers. Principle: reduced motion means less and gentler motion (fades, instant state changes), not a broken or empty page.

Skipped here (see web.dev, MDN and WCAG 2.2 in `resources.md`): semantic HTML, ARIA basics, form labels, general focus management, CSS-only reduced-motion basics, spinner semantics. This file covers only what GSAP/WebGL/custom-cursor sites add.

## 1. gsap.matchMedia (tested)
One `matchMedia` owns every animation; GSAP reverts all tweens and ScrollTriggers created inside a branch when its condition stops matching, and on `mm.revert()`.
```html test=a11y-mm
<section class="hero" style="height:60vh"><h1 class="title">Hello</h1></section>
<div style="height:150vh"></div>
```
```js test=a11y-mm
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)
const ran = { full: 0, reduced: 0, cleanup: 0 }
const mm = gsap.matchMedia()
mm.add({ ok: '(prefers-reduced-motion: no-preference)', reduce: '(prefers-reduced-motion: reduce)' }, (ctx) => {
  const { ok, reduce } = ctx.conditions
  if (ok) {
    ran.full++
    gsap.from('.title', { y: 80, opacity: 0, duration: 1, ease: 'expo.out' })
    gsap.to('.hero', { yPercent: 20, scrollTrigger: { trigger: '.hero', scrub: true } })   // parallax only here
  }
  if (reduce) {
    ran.reduced++
    gsap.set('.title', { opacity: 1 })              // final state, no movement
    gsap.from('.title', { opacity: 0, duration: 0.2 })   // a short fade is fine
  }
  return () => ran.cleanup++                         // runs on revert
})
window.__ran = ran; window.__mm = mm; window.__st = ScrollTrigger
```
<!-- check test=a11y-mm: (window.__ran.full + window.__ran.reduced === 1) && window.__st.getAll().length === window.__ran.full -->
Rules: create everything inside the callback (never outside, or it will not revert); put scroll-linked parallax, pinning, scrub and big transforms only in the no-preference branch; the reduce branch sets final states and optionally a short opacity fade. Call `mm.revert()` on SPA route change.

## 2. CSS pattern (tested via the matchMedia API)
Write the motion as opt-in, so unsupported or unknown cases fall back to no motion:
```css test=a11y-css
.card { opacity: 1; }
@media (prefers-reduced-motion: no-preference) {
  .card { animation: rise .6s cubic-bezier(.16,1,.3,1) both; }
}
@media (prefers-reduced-motion: reduce) {
  html:focus-within { scroll-behavior: auto; }
  .card { animation: none; }
}
@keyframes rise { from { opacity: 0; transform: translateY(24px); } }
```
```html test=a11y-css
<div class="card">Card</div>
```
```js test=a11y-css
const q = matchMedia('(prefers-reduced-motion: reduce)')
const n = matchMedia('(prefers-reduced-motion: no-preference)')
window.__mq = { reduceMedia: q.media, supported: q.matches !== n.matches }   // exactly one is true
window.__anim = getComputedStyle(document.querySelector('.card')).animationName
q.addEventListener('change', () => location.reload())        // react to OS toggle
```
<!-- check test=a11y-css: window.__mq.supported && (window.__anim === (matchMedia('(prefers-reduced-motion: reduce)').matches ? 'none' : 'rise')) -->
Not run: real emulation of `reduce` (no Playwright emulation in this harness), so the reduce branch of sections 1 and 2 is verified by the matchMedia API and by the assertion that exactly one branch registered, not by a rendered reduce run. In DevTools use Rendering > Emulate CSS media feature prefers-reduced-motion.

## 3. Pause, stop, hide (WCAG 2.2.2)
Any motion that starts automatically and lasts over 5 s (looping video, marquee, auto-rotating hero, ambient shader) needs a visible pause control, or must stop within 5 s.
```html
<button type="button" id="motion-toggle" aria-pressed="false">Pause animation</button>
```
```js
const btn = document.querySelector('#motion-toggle'); let paused = false
btn.addEventListener('click', () => {
  paused = !paused
  gsap.globalTimeline.paused(paused)                // all GSAP tweens
  document.querySelectorAll('video[autoplay]').forEach((v) => (paused ? v.pause() : v.play()))
  window.glPaused = paused                          // your render loop checks this
  btn.setAttribute('aria-pressed', paused); btn.textContent = paused ? 'Play animation' : 'Pause animation'
})
```
Keep the button in the first tab stops, or in the header. Persist the choice in `localStorage` and initialise it to paused when reduce is on.

## 4. Flashing and vestibular triggers
- 2.3.1: nothing flashes more than 3 times in any second (hard strobing glitch effects, rapid colour inversions, fast shader noise). Safe default: no flash faster than 2 Hz and keep flashes small.
- Vestibular triggers to remove under reduce: parallax, full-screen zoom/scale, rotating or spinning, camera moves in WebGL, scroll-jacking and smooth-scroll inertia (skip Lenis, see [smooth-scroll.md](smooth-scroll.md)), large background movement, auto-scrolling.
- Keep: opacity fades, colour changes, small (< 8 px) offsets, progress bars, static layout changes.

## 5. Keyboard, focus, targets
- Focus must stay visible during transitions (2.4.7) and not be hidden behind sticky headers or overlays (2.4.11 Focus Not Obscured, minimum): add `scroll-padding-top` equal to the header height, and keep a `:focus-visible` outline of at least 2 px with 3:1 contrast.
- Custom cursor: leave the native cursor on interactive elements or draw the follower with `pointer-events: none`; never hide the cursor with `cursor: none` on text, links or form fields. Disable the follower on touch and under reduce. It must not be the only hover affordance: keyboard focus needs the same state.
- Full-screen menus: real `<button aria-expanded aria-controls>`, move focus into the menu on open, trap Tab only while it is modal (prefer `<dialog>` or `inert` on the page behind), Esc closes and returns focus to the button. Do not animate with `display:none` flips that drop focus mid-transition.
- Skip link first in the DOM: `<a class="skip" href="#main">Skip to content</a>`, visually hidden until `:focus`; the target `<main id="main" tabindex="-1">`.
- Pointer targets at least 24 by 24 CSS px, or spaced so a 24 px circle on each does not overlap another target (2.5.8, checked against the W3C Understanding page). Aim for 44 px on touch.
- Preloader / page-transition: announce with a polite live region and release it, never trap the user behind a counter.
```html
<div id="loader" role="status" aria-live="polite">Loading, 40%</div>
<!-- on done: loader.textContent = 'Loaded'; then loader.remove() after a tick; set inert off the page content only while loading -->
```
Cap any preloader to about 2 s of enforced time and skip it for repeat visits and for reduce.

## 6. Canvas, WebGL, media
- Decorative canvas: `<canvas aria-hidden="true">`; the same information must exist as real HTML text (the hero headline is an `<h1>`, not drawn into the shader).
- Meaningful canvas (data viz, product viewer): `role="img"` with `aria-label`, or fallback content inside `<canvas>`, plus a text/table alternative and keyboard controls for any rotate/zoom.
- No WebGL (or reduce, or low power): show the static poster image in the same slot; test with WebGL disabled.
- Text over moving or video media: 4.5:1 for body, 3:1 for large text against the worst frame, not the average. Add a scrim (`linear-gradient` overlay at 40-60% black) or a solid text plate; check with the lightest frame.
- Split-text animation: keep the original string in `aria-label` on the parent and `aria-hidden="true"` on the character spans, or screen readers read one letter at a time.

## 7. View transitions and reduced motion
```css
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; }
}
```
Under reduce, either skip `document.startViewTransition` or let it run with no animation (the DOM still updates atomically). Focus moves to the new page heading after navigation in both cases.

## Common mistakes
- Disabling animation by `* { animation: none !important }` and `transition: none`: it breaks JS that waits for `animationend` or `transitionend`, so menus and loaders never finish. Replace durations with `0.01ms` or branch the code.
- Creating GSAP tweens outside `gsap.matchMedia()`, so they do not revert when the setting changes.
- Checking the preference once at load only; add the `change` listener or use matchMedia contexts.
- Pause control missing on a looping hero video.
- `outline: none` with no replacement; focus hidden by pinned sections.
- Custom cursor hiding the real cursor on touch or in forced-colors mode.
- Skipping reduced motion for WebGL: a still frame or poster is required, not a slower camera.

Related: [smooth-scroll.md](smooth-scroll.md), [scroll-animation.md](scroll-animation.md), [webgl-hero.md](webgl-hero.md), [performance-for-wow.md](performance-for-wow.md).

Sources (read 2026-12-19): https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html (2.2.2), https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html (2.3.1), https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html (2.4.7), https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html (2.4.11), https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (2.5.8, 24 by 24 CSS px verified), https://gsap.com/docs/v3/GSAP/gsap.matchMedia/, https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion, https://web.dev/articles/prefers-reduced-motion.
