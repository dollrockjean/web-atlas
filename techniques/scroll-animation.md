# Scroll animation (GSAP ScrollTrigger and CSS scroll-driven)

What: animation tied to scroll position. Two layers: GSAP ScrollTrigger (`gsap@3.15.1`, pin, scrub, horizontal scroll, batch) for anything complex, and native CSS scroll-driven animations (`animation-timeline: scroll()` / `view()`) for simple reveals and progress bars with zero JS. GSAP and all its plugins (ScrollTrigger, SplitText, Flip and the rest) are free under the Standard no-charge license (Webflow, 2025), commercial use included.

Seen on: Locomotive, Immersive Garden, Basement Studio, Studio Freight/Darkroom sites. CSS scroll-driven: Chrome 115+, Safari 26, Firefox 159 (Oct 2026), so baseline newly available; still ship the fallback.

## Pin + scrub + stagger reveal (vanilla, tested)
```html test=st-core
<section class="hero"><h1>Pinned</h1><div class="bar"></div></section>
<section class="cards"><div class="card">1</div><div class="card">2</div><div class="card">3</div><div class="card">4</div></section>
<section class="hs"><div class="track"><div class="panel">A</div><div class="panel">B</div><div class="panel">C</div></div></section>
<section style="height:60vh"></section>
```
```css test=st-core
section{min-height:100vh;display:grid;place-items:center;font:700 6vw system-ui}
.bar{width:60vw;height:8px;background:#e33;transform-origin:left;transform:scaleX(0)}
.cards{display:flex;gap:2vw}.card{width:20vw;height:30vh;background:#222;color:#fff;display:grid;place-items:center}
.hs{overflow:hidden;display:block;padding:0}.track{display:flex;width:300vw;height:100vh}.panel{width:100vw;display:grid;place-items:center}
```
```js test=st-core
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)

// pin + scrub: the section holds while the bar fills
gsap.to('.bar', { scaleX: 1, ease: 'none',
  scrollTrigger: { trigger: '.hero', start: 'top top', end: '+=100%', pin: true, scrub: 0.6 } })

// batch: cards that enter together get one staggered tween
ScrollTrigger.batch('.card', {
  start: 'top 85%', once: true,
  onEnter: (els) => gsap.fromTo(els, { y: 60, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 1, ease: 'power3.out', stagger: 0.1 }),
})
gsap.set('.card', { autoAlpha: 0 })

// horizontal scroll: pin the wrapper, move the track by its overflow width
const track = document.querySelector('.track')
gsap.to(track, { x: () => -(track.scrollWidth - innerWidth), ease: 'none',
  scrollTrigger: { trigger: '.hs', start: 'top top', end: () => '+=' + (track.scrollWidth - innerWidth),
    pin: true, scrub: 1, invalidateOnRefresh: true } })
window.__st = ScrollTrigger
```
<!-- check test=st-core: window.__st.getAll().length >= 3 -->

## CSS scroll-driven (tested in Firefox 159+, falls back otherwise)
```html test=st-css
<div class="progress"></div>
<section style="height:100vh"></section>
<p class="reveal">Fades up as it enters the viewport.</p>
<section style="height:100vh"></section>
```
```css test=st-css
.progress{position:fixed;inset:0 0 auto 0;height:4px;background:#e33;transform-origin:left;transform:scaleX(0);z-index:9}
.reveal{font:700 5vw system-ui;opacity:0;transform:translateY(40px)}
@supports (animation-timeline: view()) {
  .progress{animation:grow linear both;animation-timeline:scroll(root block)}
  .reveal{animation:rise linear both;animation-timeline:view();animation-range:entry 0% cover 35%}
  @keyframes grow{to{transform:scaleX(1)}}
  @keyframes rise{to{opacity:1;transform:none}}
}
@supports not (animation-timeline: view()) { .reveal{opacity:1;transform:none} }
```
Fallback for the unsupported case: the `@supports not` rule shows content statically; or run the GSAP version above. Never hide content without a fallback.

## Premium settings
1. Scrub as smoothing: `scrub: 0.6` to `1` (seconds of catch-up) feels silky; `scrub: true` is rigid. Use `ease: 'none'` on scrubbed tweens so motion maps 1:1 to scroll.
2. Reveals (not scrubbed): `ease: 'power3.out'`, `duration: 1` to `1.2`, `stagger: 0.08` to `0.12`, from `y: 40-60`. Hero entrances: `expo.out`, 1.4 s.
3. Triggers: `start: 'top 85%'` for reveals, `'top top'` for pins, `once: true` where re-play adds noise.
4. Pin length `end: '+=100%'` to `'+=300%'` per beat; horizontal scroll end = track overflow width.
5. CSS: `animation-range: entry 0% cover 35%` for reveal-on-enter; `animation-timeline: scroll(root block)` for page progress.

## Perf budget
Animate only `transform` and `opacity`. Max 5 pins per page, under 60 ScrollTriggers total (batch groups many into few callbacks). Keep each frame under 8 ms scripting. CSS scroll-driven runs off the main thread for transform/opacity, so prefer it for simple reveals.

## prefers-reduced-motion
```js
const mm = gsap.matchMedia()
mm.add('(prefers-reduced-motion: no-preference)', () => { /* all pins, scrubs, horizontal scroll here */ })
mm.add('(prefers-reduced-motion: reduce)', () => { gsap.set('.card', { autoAlpha: 1 }) }) // static, no pin
```
In CSS wrap the scroll-driven block in `@media (prefers-reduced-motion: no-preference)`. matchMedia auto-reverts triggers when the query flips.

## Mobile
Horizontal pinned scroll is fragile on phones: inside `mm.add('(min-width: 800px)')` only; below that stack the panels vertically. Use `100svh` for pins, `ScrollTrigger.config({ ignoreMobileResize: true })` to stop address-bar refreshes, and call `ScrollTrigger.refresh()` after fonts and images load. Use `normalizeScroll` sparingly.

## Common mistakes
- Pinning inside a transformed parent (breaks `position: fixed`); wrap pins in plain divs.
- Creating triggers in DOM order wrong: pins above change later positions; create top to bottom or set `refreshPriority`.
- Not reverting on route change or React unmount: use `gsap.context()` / `useGSAP` and `ctx.revert()`.
- Forgetting `invalidateOnRefresh: true` when values are functions of viewport size.
- Combining `scrub` with `toggleActions`, or animating `top`/`left`/`width` on scroll.
- Using Lenis without `lenis.on('scroll', ScrollTrigger.update)`.

## React (untested)
```jsx
import { useGSAP } from '@gsap/react'
useGSAP(() => { gsap.from('.card', { y: 60, autoAlpha: 0, scrollTrigger: { trigger: '.card', start: 'top 85%' } }) }, { scope: ref })
```

Related: [smooth-scroll.md](smooth-scroll.md), [text-reveal.md](text-reveal.md), [page-transitions.md](page-transitions.md), [cursor-and-magnetic.md](cursor-and-magnetic.md). Sources: https://gsap.com/docs/v3/Plugins/ScrollTrigger/ , https://developer.mozilla.org/docs/Web/CSS/animation-timeline , https://scroll-driven-animations.style (2026-12-19).
