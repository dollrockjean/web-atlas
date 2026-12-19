# Interface checklist (MUST / SHOULD / NEVER)

Paraphrased from vercel-labs/web-interface-guidelines (MIT), ibelick/skills (MIT) and Inclusive Components (link only).
Use as a final pass after `rubric.md` gates. Each line has its reason.

## Input and targets
- MUST make touch targets at least 44 px on mobile (24 px minimum on desktop): fingers are imprecise (WCAG 2.5.8).
- MUST keep form fields at 16 px or larger on mobile: smaller triggers iOS zoom.
- NEVER disable pinch zoom (`user-scalable=no`): low-vision users need it.
- NEVER block paste. SHOULD keep submit enabled until the request starts, show errors inline, focus the first error.
- SHOULD warn before leaving a form with unsaved changes.

## State and navigation
- MUST reflect state in the URL (tab, filter, open panel) so links and Back work; Back restores scroll.
- MUST give every interactive element a visible focus style; NEVER `outline: none` without a replacement.
- MUST give icon-only buttons an accessible name (`aria-label`). Destructive actions need a confirm step.
- SHOULD design empty, sparse, dense, loading (skeletons shaped like the content) and error states. No dead ends.

## Motion
- MUST animate only `transform` and `opacity` for anything continuous; NEVER `transition: all`.
- MUST set a correct `transform-origin`. For SVG, transform a `<g>` with `transform-box: fill-box`.
- MUST honour `prefers-reduced-motion` with a calmer alternative, not just a cut.
- Autoplay motion over 5 s needs a pause control. Animations must be interruptible by input.

## Layout and type
- SHOULD use `dvh`, not `vh`, for full-height sections on mobile; respect safe-area insets.
- SHOULD use `text-wrap: balance` on headings, `tabular-nums` on number columns.
- MUST test at mobile, laptop and ultra-wide (about 2560 px) widths.
- SHOULD use one accessible primitive set per surface; do not mix systems for dialogs and menus.

## Review output format
For each finding: quote the line, say why it matters, give the concrete fix, tag P0-P3.
