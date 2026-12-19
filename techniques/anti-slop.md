# Anti-slop: avoid the generated look

Short, opinionated rules for spotting and removing the default "AI site" look. Ideas paraphrased from Anthropic's
frontend-design skill (Apache-2.0), impeccable (Apache-2.0), ibelick/skills (MIT) and Refactoring UI (link only).
The brief's own words always override this list: if the subject genuinely calls for cream and serif, use it on purpose.

## Defaults to avoid unless the concept demands them
- Cream background + serif display + terracotta accent.
- Near-black + one acid or neon accent with glow.
- Centered hero, two buttons, a gradient blob.
- A grid of identical rounded cards with the same soft shadow (and a hover lift on every one).
- Template chrome: all-caps eyebrow above every heading, middle-dot meta strings, "WORD - fragment" labels.
- Numbered markers (01 / 02 / 03) on content that is not a sequence.
- One headline word singled out in italic or colour.
- Fade-up on every section. Motion should answer an action or explain a change.
- Tinted near-black used where a true neutral would do; grey text on a coloured background.

## Two-pass method
1. **Plan:** 4-6 named colours with hex, type roles (display, text, mono), one layout idea, one signature interaction.
2. **Critique:** for each choice ask "would I produce this for any similar page?" If yes, replace it with something
   taken from the subject's own world: its materials, vocabulary, the most characteristic thing about it. Note what changed.

## Ground it in the subject
Open the hero with the thing itself (the object, the place, the sound), not a stat row over a gradient. Borders,
eyebrows and labels must carry information, never decoration.

## Deterministic checks (run `python tools/inspo.py lint <folder>`)
The linter flags: `transition: all`, `h-screen`/`100vh` heroes without `dvh`, missing `prefers-reduced-motion`,
`outline: none` without a replacement, images without `alt`, icon-only buttons without `aria-label`, `user-scalable=no`,
placeholder text ("Lorem ipsum"), and skipped heading levels. It is a smoke test, not a judge.

## Triage (P0-P3)
- P0 blocks use: broken keyboard, no focus, contrast failure, console errors, content unreachable.
- P1 hurts a lot: layout shift, jank on mobile, illegible type, dead-end states.
- P2 noticeable: inconsistent spacing, weak hierarchy, stray defaults.
- P3 polish: easing, micro-timing, icon alignment.
Fix in that order; report what remains.

## Tokens worth naming
Name easings, durations, shadows and spacing once (Open Props is a good vocabulary reference) and reuse them:
e.g. `--ease-out`, `--ease-spring`, `--dur-fast`, `--dur-slow`, `--space-1..8`. One-off magic numbers are how pages drift.
