# Layout and grids

What: the grid systems behind award-site pages: a 12-column editorial grid, deliberate overlap, a container-query bento, state-driven layout via `:has()`, sticky split screens and anchored tooltips. All plain CSS, no library. Generic spacing tiers live in [../../ui-rules.md](../../ui-rules.md); color and type basics in [../../color-type.md](../../color-type.md). This file adds the numbers and the editorial moves.

Seen on: Locomotive, Active Theory, Resn (editorial grids with overlap and huge margins). Names only; check each site before quoting.

## Tokens (tested)
```css test=lg-grid
:root {
  --gutter: clamp(12px, 1.6vw, 24px);      /* column gap */
  --margin: clamp(16px, 4vw, 64px);        /* page edge */
  --rhythm: 8px;                           /* base unit; all vertical gaps are multiples */
}
.grid { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--gutter); padding-inline: var(--margin); }
.a { grid-column: 1 / span 7; }
.b { grid-column: 9 / -1; margin-top: calc(var(--rhythm) * 12); }   /* offset, not equal halves */
.over { grid-area: 1 / 5 / 3 / 12; z-index: 2; }                    /* overlap: same row as .img */
.img  { grid-area: 1 / 1 / 3 / 8; }
.full { grid-column: 1 / -1; margin-inline: calc(var(--margin) * -1); } /* full-bleed inside the padded grid */
```
```html test=lg-grid
<div class="grid"><div class="a">A</div><div class="b">B</div>
<div class="img" style="background:#888;height:200px"></div><div class="over" style="background:#e33;height:120px;align-self:end">over</div>
<div class="full" style="height:40px;background:#222"></div></div>
```
<!-- check test=lg-grid: (() => { const g = getComputedStyle(document.querySelector(".grid")); const a = document.querySelector(".a").getBoundingClientRect(), b = document.querySelector(".b").getBoundingClientRect(); return g.gridTemplateColumns.split(" ").length === 12 && b.left > a.right && Math.abs(document.querySelector(".full").getBoundingClientRect().width - innerWidth) < 2 })() -->

## Bento with container queries and subgrid (tested)
Cards respond to their own width, not the viewport, so the same card works in a 4-up or 2-up slot. Subgrid keeps titles and bodies on shared lines across cards.
```css test=lg-bento
.bento { display: grid; grid-template-columns: repeat(4, 1fr); gap: var(--g, 16px); }
.bento > .card { container-type: inline-size; display: grid; grid-template-rows: subgrid; grid-row: span 2; background: #eee; padding: 16px; }
.bento > .wide { grid-column: span 2; }
.card h3 { margin: 0; font-size: 1rem; }
@container (min-width: 360px) { .card h3 { font-size: 1.75rem; } }
```
```html test=lg-bento
<div class="bento"><div class="card wide"><h3>Wide</h3><p>Body</p></div><div class="card"><h3>One</h3><p>Body</p></div><div class="card"><h3>Two</h3><p>Body</p></div></div>
```
<!-- check test=lg-bento: (() => { const h = document.querySelector('.wide h3'); const s = document.querySelectorAll('.card h3')[1]; return parseFloat(getComputedStyle(h).fontSize) > parseFloat(getComputedStyle(s).fontSize) && CSS.supports('grid-template-rows','subgrid') })() -->

## :has() layout switch, sticky split screen (tested)
```css test=lg-has
.list:has(.item:hover) .item:not(:hover) { opacity: .4; }          /* dim siblings */
.shell:has(input#wide:checked) { grid-template-columns: 1fr; }     /* state drives layout, no JS */
.shell { display: grid; grid-template-columns: 1fr 1fr; gap: var(--gutter, 16px); }
.split-media { position: sticky; top: 0; height: 100svh; }         /* left pins, right scrolls */
```
```html test=lg-has
<div class="shell"><input type="checkbox" id="wide"><div class="split-media">M</div></div>
```
<!-- check test=lg-has: (() => { document.getElementById('wide').click(); return getComputedStyle(document.querySelector('.shell')).gridTemplateColumns.split(' ').length === 1 && getComputedStyle(document.querySelector('.split-media')).position === 'sticky' })() -->

## Anchor positioning tooltip (untested in Firefox harness, ships in Chrome/Safari)
MDN lists anchor positioning as Baseline 2026 newly available (since September 2026, checked 2026-12-19). Keep a fallback for older browsers: the tooltip simply sits below its trigger in normal flow.
```css
.tip-btn { anchor-name: --tip; }
.tip { position: fixed; position-anchor: --tip; position-area: top; margin-bottom: 8px;
       position-try-fallbacks: flip-block; }
@supports not (position-area: top) { .tip { position: absolute; top: 100%; left: 0; } }
```

## View-transition-ready cards
Give each card a unique name so a list-to-detail change morphs: `.card { view-transition-name: var(--vt); }` with `style="--vt: card-7"`. Names must be unique per page; set them inline per item, only on the clicked card if you have more than about 20. Wrap the DOM change in `document.startViewTransition(() => update())`. Cross-document: `@view-transition { navigation: auto; }`. Pairs with [text-reveal.md](text-reveal.md) for the entrance after the morph.

## Premium settings
1. Gutter `clamp(12px, 1.6vw, 24px)`, page margin `clamp(16px, 4vw, 64px)`; on 1440 px that is 23 px and 58 px.
2. Vertical rhythm: 8 px base; section gaps 96 px mobile, 160-200 px desktop (`clamp(96px, 14vw, 200px)`). Space between sections is where "expensive" comes from.
3. Break symmetry: 7/5 or 8/4 splits, start a block at column 2 or 9, never 6/6 everywhere.
4. Overlap by 1-2 columns and 1 row with `grid-area`; text on top gets `z-index: 2` and a solid or blurred backing if it crosses an image.
5. Max content width 1440 px for the grid, 65ch for prose; full-bleed images ignore both.

## Perf budget
Layout is cheap; cost comes from animating layout properties. Animate `transform`/`opacity` only. Keep container-query cards under about 50 per page (each is a containment context). Limit `view-transition-name` elements to what is on screen.

## prefers-reduced-motion and contrast
Sticky and grid are static, so they pass. Wrap view transitions: `@media (prefers-reduced-motion: reduce) { ::view-transition-group(*) { animation-duration: .01ms; } }`. Overlapping text needs 4.5:1 against the image worst case (see [../../color-type.md](../../color-type.md)).

## Mobile
Collapse to a 4-column grid under 768 px: `grid-template-columns: repeat(4, 1fr)` and spans become full width; release sticky split screens to normal flow (pinned 100svh panels trap thumbs). Use `svh`, not `vh`. Touch targets 44 px.

## Common mistakes
- Overlap that leaves text unreadable on the small screen: reset `grid-area` in the mobile query.
- `overflow-x: hidden` on body breaks sticky; use `clip`.
- `100vw` full-bleed produces a horizontal scrollbar; use negative margins as above or `100%`.
- Container query on the element itself: the container must be a parent of what you restyle.
- Subgrid without `grid-row: span N` matching the rows you want to share.

Related: [typography-craft.md](typography-craft.md), [color-and-texture.md](color-and-texture.md), [smooth-scroll.md](smooth-scroll.md), [../../ui-rules.md](../../ui-rules.md), [../../color-type.md](../../color-type.md).
Sources (2026-12-19): https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_anchor_positioning, https://developer.mozilla.org/en-US/docs/Web/CSS/:has, https://developer.mozilla.org/en-US/docs/Web/CSS/position-anchor, https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API.
