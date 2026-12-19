# Custom cursor and magnetic buttons

What: a dot or ring that follows the pointer with eased lag (`gsap.quickTo`), buttons that pull toward the cursor (magnetic), and a cursor that grows and shows a label ("View", "Drag") on hover. Cheap, high-impact polish; desktop only.

Seen on: Cuberto, Locomotive, Immersive Garden, Basement Studio.

## Follower + label + magnetic (vanilla, tested)
```html test=cursor
<div class="cursor"><span class="label"></span></div>
<section><button class="mag" data-cursor="Open">Magnetic</button> <a class="card" href="#" data-cursor="View">Project card</a></section>
```
```css test=cursor
section{min-height:100vh;display:grid;place-items:center;gap:40px;font:600 20px system-ui}
.mag{padding:28px 48px;border:2px solid #111;background:none;font:inherit;border-radius:99px}
.card{display:block;width:300px;height:180px;background:#ddd}
.cursor{display:none}
@media (hover:hover) and (pointer:fine) {
  html{cursor:none} a,button{cursor:none}
  .cursor{display:grid;place-items:center;position:fixed;left:0;top:0;width:18px;height:18px;margin:-9px 0 0 -9px;
    border-radius:50%;background:#e33;pointer-events:none;z-index:99;mix-blend-mode:normal}
  .label{font:600 12px system-ui;color:#fff;opacity:0;white-space:nowrap}
}
```
```js test=cursor
import gsap from 'gsap'
if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
  const cur = document.querySelector('.cursor'), label = cur.querySelector('.label')
  const xTo = gsap.quickTo(cur, 'x', { duration: 0.5, ease: 'power3' })
  const yTo = gsap.quickTo(cur, 'y', { duration: 0.5, ease: 'power3' })
  addEventListener('pointermove', (e) => { xTo(e.clientX); yTo(e.clientY) })

  // hover state: grow and show the label from data-cursor
  document.querySelectorAll('[data-cursor]').forEach((el) => {
    el.addEventListener('pointerenter', () => { label.textContent = el.dataset.cursor
      gsap.to(cur, { width: 84, height: 84, margin: '-42px 0 0 -42px', duration: 0.5, ease: 'expo.out' }); gsap.to(label, { opacity: 1, duration: 0.2 }) })
    el.addEventListener('pointerleave', () => {
      gsap.to(cur, { width: 18, height: 18, margin: '-9px 0 0 -9px', duration: 0.5, ease: 'expo.out' }); gsap.to(label, { opacity: 0, duration: 0.15 }) })
  })

  // magnetic: pull toward the pointer, spring back with elastic
  document.querySelectorAll('.mag').forEach((el) => {
    const mx = gsap.quickTo(el, 'x', { duration: 0.6, ease: 'elastic.out(1, 0.4)' })
    const my = gsap.quickTo(el, 'y', { duration: 0.6, ease: 'elastic.out(1, 0.4)' })
    el.addEventListener('pointermove', (e) => { const r = el.getBoundingClientRect()
      mx((e.clientX - (r.left + r.width / 2)) * 0.35); my((e.clientY - (r.top + r.height / 2)) * 0.35) })
    el.addEventListener('pointerleave', () => { mx(0); my(0) })
  })
  window.__cursor = cur
}
```
<!-- check test=cursor: (() => { const b = document.querySelector('.mag').getBoundingClientRect(); document.querySelector('.mag').dispatchEvent(new PointerEvent('pointermove', { clientX: b.right - 2, clientY: b.top + b.height / 2, bubbles: true })); return !!window.__cursor })() -->

## Premium settings
1. Follower: `quickTo` `duration: 0.4-0.6`, `ease: 'power3'` (lag gives weight); a tight dot at 0.1 s plus a lagging ring at 0.5 s looks richer than one element.
2. Hover grow: `expo.out`, 0.5 s, size 18 px to 80-90 px; label fades in 0.2 s.
3. Magnetic strength `0.25-0.4` of the offset from center; return with `elastic.out(1, 0.4)` at 0.6-0.8 s.
4. Keep the system cursor on text inputs and while dragging: hide the custom one with a class toggle there.
5. Use `mix-blend-mode: difference` with a white dot for a cursor that reads on any background.

## Perf budget
`quickTo` reuses one tween, so pointermove costs near zero. Animate `transform` only (use gsap `x`/`y`, not `left`/`top`). One or two cursor elements total. Magnetic: attach listeners to a few buttons, not every link; read `getBoundingClientRect` on enter, not every move, if you have many.

## prefers-reduced-motion
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce) { /* keep native cursor: do not hide it, skip follower and magnetic */ }
else { /* init as above */ }
```
Never remove the native cursor unless the custom one is definitely running; set `cursor: none` from JS after init (add a `html.has-cursor` class) so a script failure leaves a normal cursor. For reduced motion you may keep the cursor but with `duration: 0` and no elastic.

## Mobile
Touch has no hover: wrap everything in `(hover:hover) and (pointer:fine)` as shown, in CSS and in the JS guard, so phones and most tablets get nothing and no hidden cursor. Hybrid laptops with touchscreens match `pointer:fine` for the mouse; that is correct. Provide `:active` press feedback for touch instead.

## Common mistakes
- `cursor: none` without a working replacement: keyboard and touch users lose the pointer. Never hide it on touch or focus-visible states.
- Cursor element blocks clicks: needs `pointer-events: none`.
- Using `mousemove` with `left`/`top`: janky. Use `pointermove` with transforms.
- Magnetic effect on the whole page instead of small targets; moving a hit area away from the pointer causes flicker. Move the inner span, not the button, if it flickers.
- Not hiding when the pointer leaves the window (`document.documentElement` `pointerleave`).
- Re-adding listeners after page transitions: use event delegation or re-init in `afterEnter`.

## React (untested)
```jsx
useGSAP(() => { const x = gsap.quickTo(ref.current, 'x', { duration: 0.5, ease: 'power3' }); const y = gsap.quickTo(ref.current, 'y', { duration: 0.5, ease: 'power3' })
  const mv = (e) => { x(e.clientX); y(e.clientY) }; addEventListener('pointermove', mv); return () => removeEventListener('pointermove', mv) })
```

Related: [scroll-animation.md](scroll-animation.md), [text-reveal.md](text-reveal.md), [page-transitions.md](page-transitions.md). Sources: https://gsap.com/docs/v3/GSAP/gsap.quickTo() , https://developer.mozilla.org/docs/Web/CSS/@media/hover (2026-12-19).
