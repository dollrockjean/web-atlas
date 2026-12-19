# Text reveal (GSAP SplitText)

What: split headings into lines, words or characters and animate them: masked line reveals, character staggers, scroll-scrubbed word highlight, and a velocity-skewed marquee. SplitText was rewritten in GSAP 3.13 (current `gsap@3.15.1`, free under the Standard no-charge license, Webflow 2025): smaller, accessible by default (aria labels added), `mask`, `autoSplit` and `onSplit` built in.

Seen on: Locomotive, Immersive Garden, Cuberto, Basement Studio.

## Line mask reveal (vanilla, tested)
```html test=split-lines
<h1 class="title">Award winning websites are built from many small, careful decisions about motion.</h1>
<p class="chars">Character stagger</p>
```
```css test=split-lines
.title{font:700 5vw/1.1 system-ui;width:80vw;margin:10vh auto}
.chars{font:700 8vw system-ui;margin:0 10vw}
.line-mask{overflow:clip}
```
```js test=split-lines
import gsap from 'gsap'
import { SplitText } from 'gsap/SplitText'
gsap.registerPlugin(SplitText)

document.fonts.ready.then(() => {
  SplitText.create('.title', {
    type: 'lines', mask: 'lines', autoSplit: true,   // autoSplit re-splits on resize and font load
    linesClass: 'line',
    onSplit(self) {
      // return the tween so autoSplit can revert and sync progress
      return gsap.from(self.lines, { yPercent: 110, duration: 1.1, ease: 'expo.out', stagger: 0.08 })
    },
  })
  const c = SplitText.create('.chars', { type: 'words,chars', charsClass: 'char', wordsClass: 'word' })
  gsap.from(c.chars, { yPercent: 100, opacity: 0, rotate: 6, duration: 0.8, ease: 'power3.out', stagger: 0.025 })
  window.__chars = c.chars.length
})
```
<!-- check test=split-lines: window.__chars === 16 && document.querySelectorAll('.title .line').length > 1 -->

## Scroll-scrubbed word highlight (tested)
```html test=split-scrub
<section style="height:60vh"></section>
<p class="lead">Every word lights up as you scroll past it, one after another.</p>
<section style="height:120vh"></section>
```
```css test=split-scrub
.lead{font:700 5vw/1.2 system-ui;width:80vw;margin:0 auto}
```
```js test=split-scrub
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { SplitText } from 'gsap/SplitText'
gsap.registerPlugin(ScrollTrigger, SplitText)

const s = SplitText.create('.lead', { type: 'words', wordsClass: 'word' })
gsap.fromTo(s.words, { opacity: 0.15 }, { opacity: 1, ease: 'none', stagger: 0.1,
  scrollTrigger: { trigger: '.lead', start: 'top 80%', end: 'bottom 40%', scrub: true } })
window.__st = ScrollTrigger; window.__words = s.words.length
```
<!-- check test=split-scrub: window.__words === 12 && window.__st.getAll().length === 1 -->

## Kinetic marquee with velocity skew (tested)
```html test=marquee
<div class="mq"><div class="row"><span>KINETIC TYPE *</span><span>KINETIC TYPE *</span><span>KINETIC TYPE *</span><span>KINETIC TYPE *</span></div></div>
<section style="height:200vh"></section>
```
```css test=marquee
.mq{overflow:clip;margin-top:20vh}.row{display:flex;width:max-content;font:800 12vw system-ui;white-space:nowrap}
.row span{padding-right:3vw}
```
```js test=marquee
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)

const row = document.querySelector('.row')
const loop = gsap.to(row, { x: () => -row.scrollWidth / 2, duration: 12, ease: 'none', repeat: -1 })
const skew = gsap.quickTo(row, 'skewX', { duration: 0.4, ease: 'power3.out' })
ScrollTrigger.create({ onUpdate(self) {
  skew(gsap.utils.clamp(-12, 12, self.getVelocity() / -150))
  loop.timeScale(1 + Math.abs(self.getVelocity()) / 400 * Math.sign(self.direction))
} })
window.__loop = loop
```
<!-- check test=marquee: window.__loop.isActive() -->
Note: the row holds 4 spans and moves half its width; for a seamless loop the first half must equal the second.

## Premium settings
1. Line reveal: `yPercent: 110`, `duration: 1.1`, `ease: 'expo.out'`, `stagger: 0.08` (mask clips the overflow).
2. Chars: `yPercent: 100`, `duration: 0.8`, `ease: 'power3.out'`, `stagger: 0.02` to `0.03`; keep total stagger under 0.6 s (use `stagger: { each: 0.025, from: 'start' }` or `amount: 0.5` for long text).
3. Scrub highlight: opacity `0.15` to `1`, `ease: 'none'`, stagger `0.1`.
4. Marquee skew: clamp to +-12 degrees, `quickTo` 0.4 s `power3.out`.
5. Wait for `document.fonts.ready` before splitting, or use `autoSplit: true`.

## Perf budget
Chars create many nodes: split chars only on headings under about 60 characters; use lines/words for paragraphs. Under 600 animated nodes at once. Animate `transform`/`opacity`; add `will-change: transform` only during the tween.

## prefers-reduced-motion
```js
if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
  gsap.set('.title, .chars, .lead', { opacity: 1 })   // show text, skip SplitText entirely
} else { /* split and animate */ }
```
Hide-before-JS CSS must be scoped: `.js .title{visibility:hidden}` and set `visibility: visible` once split.

## Mobile
Narrow screens re-wrap lines: rely on `autoSplit: true` and build the tween inside `onSplit`. Lower char stagger to `0.015`. Skip the velocity skew on touch (momentum scroll gives noisy velocity) or clamp to +-6.

## Common mistakes
- Splitting before fonts load: lines break wrong. Use `fonts.ready` or `autoSplit`.
- Tweening outside `onSplit` with `autoSplit`: animations reference reverted elements; return the tween from `onSplit`.
- `mask: 'lines'` on text with descenders: add `padding-block: 0.1em` on the mask or tails clip.
- Letter-spacing or ligatures break: set `font-kerning` and skip char splitting on ligature fonts.
- Forgetting `split.revert()` on unmount; use `gsap.context()`.

## Splitting.js alternative (optional)
`splitting@1.1.0` (`Splitting()` adds `--char-index` CSS variables, no animation engine): good for CSS-only staggers via `transition-delay: calc(var(--char-index) * 25ms)`. No mask, no autoSplit, so prefer SplitText.

## React (untested)
```jsx
useGSAP(() => { SplitText.create(ref.current, { type: 'lines', mask: 'lines', autoSplit: true, onSplit: (s) => gsap.from(s.lines, { yPercent: 110, stagger: 0.08, ease: 'expo.out' }) }) }, { scope: ref })
```

Related: [scroll-animation.md](scroll-animation.md), [smooth-scroll.md](smooth-scroll.md), [cursor-and-magnetic.md](cursor-and-magnetic.md). Sources: https://gsap.com/docs/v3/Plugins/SplitText/ , https://gsap.com/blog/3-13-0/ , https://github.com/shshaw/Splitting (2026-12-19).
