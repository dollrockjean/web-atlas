# Micro-interactions

What: the small responses that make a site feel built: button fills, arrow swaps, link underlines, menu open/close, form feedback, toggles, tooltips. Rule: CSS first (hover, focus, transitions), GSAP only when you need sequencing, stagger or interruptible timelines.

Seen on: Cuberto, Basement Studio, Locomotive (button fills, menu choreography, cursor and link effects).

## Button fill + arrow swap + underline (CSS only, tested)
```html test=micro-css
<a class="btn" href="#"><span class="t">Start a project</span><span class="ar" aria-hidden="true"><i>&rarr;</i><i>&rarr;</i></span></a>
<p><a class="ul" href="#">Read the case study</a></p>
```
```css test=micro-css
.btn { --ease: cubic-bezier(.16,1,.3,1); position: relative; display: inline-flex; gap: .6em; align-items: center; padding: 1em 1.6em; border: 1px solid currentColor; border-radius: 99px; overflow: hidden; color: #111; text-decoration: none; isolation: isolate; }
.btn::before { content: ""; position: absolute; inset: 0; background: #111; clip-path: circle(0% at 50% 120%); transition: clip-path .7s var(--ease); z-index: -1; }
.btn .t { transition: color .4s var(--ease); }
.ar { display: grid; overflow: hidden; width: 1em; height: 1em; }
.ar i { grid-area: 1/1; font-style: normal; line-height: 1; transition: transform .6s var(--ease); }
.ar i + i { transform: translateX(-120%); }
@media (hover: hover) {
  .btn:hover::before, .btn:focus-visible::before { clip-path: circle(150% at 50% 120%); }
  .btn:hover .t, .btn:hover .ar, .btn:focus-visible .t { color: #fff; }
  .btn:hover .ar i:first-child { transform: translateX(120%); }
  .btn:hover .ar i + i { transform: none; }
}
.ul { background: linear-gradient(currentColor 0 0) 100% 100% / 0% 1px no-repeat; transition: background-size .6s cubic-bezier(.16,1,.3,1); text-decoration: none; color: inherit; }
.ul:hover, .ul:focus-visible { background-position: 0 100%; background-size: 100% 1px; }
```
<!-- check test=micro-css: getComputedStyle(document.querySelector('.btn'), '::before').clipPath.includes('circle') -->

The underline draws in from the left and exits to the right (background-position flips on hover). Focus-visible mirrors hover so keyboard users get the same feedback.

## Menu open/close timeline with stagger (GSAP, tested)
```html test=micro-menu
<button class="burger" aria-expanded="false" aria-controls="menu">Menu</button>
<nav id="menu" style="position:fixed;inset:0;background:#111;color:#fff;visibility:hidden;font:700 8vw system-ui"><a href="#" class="it" style="display:block;color:inherit">Work</a><a href="#" class="it" style="display:block;color:inherit">About</a><a href="#" class="it" style="display:block;color:inherit">Contact</a></nav>
```
```js test=micro-menu
import gsap from 'gsap'
const btn = document.querySelector('.burger')
const tl = gsap.timeline({ paused: true, defaults: { ease: 'expo.out' } })
tl.set('#menu', { visibility: 'visible' })
  .fromTo('#menu', { clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0% 0)', duration: 0.7, ease: 'expo.inOut' })
  .from('.it', { yPercent: 100, opacity: 0, duration: 0.7, stagger: 0.07 }, '-=0.35')
tl.eventCallback('onReverseComplete', () => gsap.set('#menu', { visibility: 'hidden' }))
btn.addEventListener('click', () => {
  const open = btn.getAttribute('aria-expanded') === 'true'
  btn.setAttribute('aria-expanded', String(!open))
  open ? tl.timeScale(1.4).reverse() : tl.timeScale(1).play()
})
window.__tl = tl; window.__btn = btn
```
<!-- check test=micro-menu: (b => new Promise(r => { b.click(); setTimeout(() => r(b.getAttribute('aria-expanded') === 'true' && window.__tl.progress() === 1), 1300) }))(window.__btn) -->

One reversible timeline beats separate open and close tweens: interrupting mid-way just reverses from where it is. With Lenis call `lenis.stop()` on open and `lenis.start()` on close; move focus into the menu on open and back to the button on close; close on Escape.

## Form field feedback with ARIA live (tested)
```html test=micro-form
<form novalidate><label for="email">Email</label><input id="email" type="email" required aria-describedby="msg"><p id="msg" role="status" aria-live="polite"></p></form>
```
```css test=micro-form
input { border: 1px solid #999; transition: border-color .3s, box-shadow .3s; }
input:focus-visible { outline: none; border-color: #36c; box-shadow: 0 0 0 3px #36c4; }
input[aria-invalid="true"] { border-color: #d22; }
input[aria-invalid="false"] { border-color: #2a6; }
```
```js test=micro-form
const input = document.querySelector('#email'), msg = document.querySelector('#msg')
function validate() {
  const ok = input.validity.valid
  input.setAttribute('aria-invalid', String(!ok))
  msg.textContent = ok ? 'Looks good.' : 'Enter a valid email like name@site.com'
}
input.addEventListener('blur', validate)
input.addEventListener('input', () => { if (input.hasAttribute('aria-invalid')) validate() })
```
<!-- check test=micro-form: (i => { i.value = 'bad'; i.setAttribute('aria-invalid', 'false'); i.dispatchEvent(new Event('input')); return i.getAttribute('aria-invalid') === 'true' && document.querySelector('#msg').textContent.length > 0 })(document.querySelector('#email')) -->

Validate on blur first, then live on input once the field has been touched. Never rely on colour alone: the message text carries the state. A shake is optional (`gsap.fromTo(input, { x: -6 }, { x: 0, duration: .5, ease: 'elastic.out(1,.3)' })`), skipped under reduced motion.

## Toggle and tooltip (CSS, tested)
```html test=micro-toggle
<button class="tg" role="switch" aria-checked="false"><span></span></button>
<button class="tip-host" aria-describedby="tip1">Info</button><span id="tip1" role="tooltip" class="tip">Opens in a new tab</span>
```
```css test=micro-toggle
.tg { width: 52px; height: 28px; border-radius: 99px; border: 0; background: #bbb; padding: 3px; transition: background .3s; }
.tg span { display: block; width: 22px; height: 22px; border-radius: 50%; background: #fff; transition: transform .5s cubic-bezier(.16,1,.3,1); }
.tg[aria-checked="true"] { background: #2a6; }
.tg[aria-checked="true"] span { transform: translateX(24px); }
.tip { opacity: 0; transform: translateY(4px); transition: opacity .2s, transform .3s cubic-bezier(.16,1,.3,1); pointer-events: none; }
.tip-host:hover + .tip, .tip-host:focus-visible + .tip { opacity: 1; transform: none; }
```
```js test=micro-toggle
const tg = document.querySelector('.tg')
tg.addEventListener('click', () => tg.setAttribute('aria-checked', String(tg.getAttribute('aria-checked') !== 'true')))
window.__tg = tg
```
<!-- check test=micro-toggle: (t => { t.click(); return t.getAttribute('aria-checked') === 'true' })(window.__tg) -->

## Motion (motion.dev, `motion` v15) minimal
`animate`, `hover`, `press` and `inView` are exported from `motion` (6 KB-ish for `animate`, no framework needed). `hover` and `press` handle touch correctly (no sticky hover); each returns a cleanup function.
```html test=micro-motion
<div style="height:60vh"></div><button class="m" style="padding:1em 2em">Press me</button><div class="reveal" style="margin:30vh 0;opacity:0">In view</div>
```
```js test=micro-motion
import { animate, hover, press, inView } from 'motion'
const btn = document.querySelector('.m')
hover(btn, el => { animate(el, { scale: 1.06 }, { duration: 0.4, ease: [0.16, 1, 0.3, 1] }); return () => animate(el, { scale: 1 }, { duration: 0.4 }) })
press(btn, el => { animate(el, { scale: 0.96 }, { duration: 0.15 }); return () => animate(el, { scale: 1.06 }, { duration: 0.3 }) })
inView('.reveal', el => { animate(el, { opacity: 1, y: [24, 0] }, { duration: 0.8, ease: [0.16, 1, 0.3, 1] }); window.__seen = true })
const a = animate(btn, { rotate: 0 }, { duration: 0.1 })
window.__a = a; window.__btn = btn
```
<!-- check test=micro-motion: typeof window.__a.stop === 'function' || typeof window.__a.cancel === 'function' -->

React variant (untested): `import { motion } from 'motion/react'` then `<motion.button whileHover={{ scale: 1.06 }} whileTap={{ scale: 0.96 }} transition={{ duration: 0.4, ease: [0.16, 1, 0.3, 1] }} />`.

## Premium settings
1. Default ease `cubic-bezier(.16,1,.3,1)` (CSS) / `expo.out` (GSAP) for entering, `power3.in` for leaving.
2. Hover in 0.4-0.7 s, press 0.15 s; out slightly faster than in (0.4 s).
3. Menu: panel `expo.inOut` 0.7 s, items `stagger: 0.07`, close at `timeScale(1.4)`.
4. Fills via `clip-path: circle()` from the entry edge, not a width animation.
5. Stagger lists 0.05-0.09 s; above 12 items cap total at about 0.6 s with `stagger: { amount: 0.6 }`.

## Perf budget
Only `transform`, `opacity`, `clip-path`. No `transition: all`. Avoid animating `box-shadow` on large lists (animate an `opacity` on a pseudo-element). Tooltips and toggles cost nothing; menus: one `will-change: transform` on the panel while animating, removed after.

## prefers-reduced-motion
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { transition-duration: .01ms !important; animation-duration: .01ms !important; }
}
```
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce) gsap.defaults({ duration: 0.01, stagger: 0 })  // menu still opens, just instantly
```
Keep colour and focus-state changes; remove movement and scale.

## Mobile
Wrap hover styles in `@media (hover: hover)` so taps do not stick. Use `:active` or Motion `press` for touch feedback. Hit targets at least 44x44 px. Menu uses `100svh` and `lenis.stop()` or `overscroll-behavior: contain`.

## Common mistakes
- Hover-only information (tooltips) with no focus equivalent: pair `:hover` with `:focus-visible`.
- Menu built from two unrelated tweens: reversing mid-way jumps. Use one timeline.
- `aria-live` region inserted at the same moment as its text: announce fails. Keep the region in the DOM, change only its text.
- `outline: none` with no replacement focus style.
- Animating `width` for fills and underlines.

Related: [smooth-scroll.md](smooth-scroll.md), [loaders-and-intros.md](loaders-and-intros.md), [image-and-gallery.md](image-and-gallery.md), [accessibility-with-motion.md](accessibility-with-motion.md). Sources: https://motion.dev/docs, https://gsap.com/docs/v3/GSAP/Timeline/, https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions (2026-12-19).
