# Page transitions (View Transitions API, Barba.js)

What: animated change between pages or states. The View Transitions API snapshots old and new states and cross-fades or morphs them with CSS. Same-document (`document.startViewTransition`) works in Chrome 111+, Safari 18+, Firefox 144+; cross-document (`@view-transition { navigation: auto }`) in Chrome 126+ and Safari 18.2+, Firefox not yet. Barba.js (`@barba/core@2.10.3`) is the JS fallback that works everywhere by swapping containers with GSAP.

Seen on: Locomotive, Resn, Active Theory, Immersive Garden.

## Same-document transition with shared element morph (tested, Firefox)
```html test=vt-same
<div class="list"><img class="thumb" id="a" alt="" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='120'%3E%3Crect width='200' height='120' fill='%23e33'/%3E%3C/svg%3E"></div>
<div class="detail" hidden><img class="big" alt="" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='120'%3E%3Crect width='200' height='120' fill='%23e33'/%3E%3C/svg%3E"></div>
```
```css test=vt-same
.thumb{width:200px;cursor:pointer}.big{width:80vw}
.thumb.active,.big{view-transition-name:hero}   /* same name on old and new = morph */
::view-transition-group(hero){animation-duration:.7s;animation-timing-function:cubic-bezier(.16,1,.3,1)}
::view-transition-old(root),::view-transition-new(root){animation-duration:.4s}
```
```js test=vt-same
const list = document.querySelector('.list'), detail = document.querySelector('.detail'), thumb = document.querySelector('.thumb')
function swap(show) { list.hidden = show; detail.hidden = !show; thumb.classList.toggle('active', !show) }
function go(show) {
  if (!document.startViewTransition) return swap(show)       // fallback: instant swap
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return swap(show)
  thumb.classList.add('active')                               // name the OLD element before the snapshot
  return document.startViewTransition(() => swap(show))
}
thumb.addEventListener('click', () => go(true))
detail.addEventListener('click', () => go(false))
window.__vt = !!document.startViewTransition
window.__t = go(true)
```
<!-- check test=vt-same: !window.__vt || (!document.querySelector('.detail').hidden && document.querySelector('.list').hidden) -->
Only one element per page may hold a given `view-transition-name` at snapshot time; duplicates abort the transition.

## Cross-document (MPA) transition (untested: Firefox lacks it, needs two real pages)
```css
@view-transition { navigation: auto; }               /* put on BOTH pages, same origin */
.card img { view-transition-name: hero; }            /* on the list page; same name on the detail page */
::view-transition-old(root) { animation: 300ms cubic-bezier(.16,1,.3,1) both out; }
::view-transition-new(root) { animation: 500ms cubic-bezier(.16,1,.3,1) both in; }
@keyframes out { to { opacity: 0; transform: translateY(-20px); } }
@keyframes in  { from { opacity: 0; transform: translateY(20px); } }
```
Unsupported browsers ignore the at-rule and navigate normally: this is a true progressive enhancement. For per-item unique names use inline `style="view-transition-name: card-12"`.

## Barba.js minimal (tested)
```html test=barba
<div data-barba="wrapper"><main data-barba="container" data-barba-namespace="home"><h1>Home</h1><a href="#x">link</a></main></div>
```
```js test=barba
import barba from '@barba/core'
import gsap from 'gsap'
barba.init({
  prevent: () => true, // tested page has no real routes; remove this in production
  transitions: [{
    name: 'fade',
    async leave({ current }) { await gsap.to(current.container, { opacity: 0, duration: 0.4, ease: 'power2.in' }) },
    enter({ next }) { return gsap.from(next.container, { opacity: 0, y: 30, duration: 0.7, ease: 'expo.out' }) },
  }],
})
window.__barba = barba
```
<!-- check test=barba: typeof window.__barba.go === 'function' && !!document.querySelector('[data-barba=container]') -->
In production: containers need identical wrapper markup on every page; after each swap re-run page scripts (`afterEnter`), call `ScrollTrigger.refresh()`, and destroy per-page triggers in `beforeLeave`. Use `data-barba-prevent` on links to skip. Barba is mature, light maintenance; fine for static or WordPress sites.

## Premium settings
1. Easing: `cubic-bezier(.16,1,.3,1)` (expo out) for enters; `cubic-bezier(.7,0,.84,0)` or `power2.in` for leaves.
2. Durations: leave 0.3-0.4 s, enter 0.6-0.9 s, morph group 0.7 s. Total under 1.2 s or users feel blocked.
3. Overlap, not sequence: start the enter while the leave finishes (`mode: 'sync'` in Barba, or short leave).
4. Morph one hero element; keep everything else a simple fade plus 20-30 px Y shift.
5. Wipe style: `clip-path: inset(0 0 100% 0)` to `inset(0)` on `::view-transition-new(root)`.

## Perf budget
Snapshots are GPU textures; keep named elements under 5 and avoid huge `view-transition-name` on the full body. Animate `transform`, `opacity`, `clip-path`. Do not block navigation on the transition: cross-document ones are skipped after about 4 s.

## prefers-reduced-motion
```css
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; }
}
```
In JS skip `startViewTransition` (shown above) and in Barba return early from `leave`/`enter` with no tween.

## Mobile
Same API on iOS Safari 18+. Keep transitions shorter on phones (0.5 s total); heavy morphs of large images can drop frames on mid Android. Preserve back-swipe: never intercept `popstate` gestures with an animation that lags.

## Common mistakes
- Duplicate `view-transition-name` values on screen: transition silently skipped.
- Setting names on the new page only; the old element must carry the name before the snapshot.
- Reading layout inside the update callback; keep it a pure DOM swap.
- Barba without an identical wrapper/container structure, or with scripts that run once and never re-init.
- Not feature-detecting; always `if (!document.startViewTransition)`.

## Astro (untested)
Astro: `import { ClientRouter } from 'astro:transitions'` then `<ClientRouter />` in `<head>` gives SPA-style navigation with View Transitions and a fallback for browsers without the API. Persist elements with `transition:persist`, name morphs with `transition:name="hero-12"`. Re-init scripts on the `astro:page-load` event.

Related: [scroll-animation.md](scroll-animation.md), [smooth-scroll.md](smooth-scroll.md) (destroy Lenis on swap), [cursor-and-magnetic.md](cursor-and-magnetic.md). Sources: https://developer.mozilla.org/docs/Web/API/View_Transition_API , https://developer.chrome.com/docs/web-platform/view-transitions , https://barba.js.org/ , https://docs.astro.build/en/guides/view-transitions/ (2026-12-19).
