# Web Atlas: award-level sites from one line

Read this first when asked for a website, landing page or portfolio that should win awards (Awwwards, FWA, CSSDA) or "look like the best sites out there". Paths are relative to this folder. The impeccable plugin does the build and critique; Atlas sets the direction, the references and the bar.

## Input
One line from the user, e.g. "a site for a moody indie game studio". Do not ask follow-ups in go mode: fill the gaps from the subject and say what you assumed.

## Steps
| # | Step | Read / run | Output |
|---|---|---|---|
| 0 | Setup | `playbook.md` s0; load `impeccable:impeccable`, run its `context` | repo, stack |
| 1 | Concept | `playbook.md` s1; 2 matching `case-studies/*.md` | PRODUCT.md with the big idea as one sentence |
| 2 | Art direction | `python tools/inspo.py moodboard "<words>"`, `inspiration/` (sites, studios, patterns); impeccable new-work-world + `concept-seed` | 2-3 directions, winner picked with reasons |
| 3 | Design system | impeccable new-work steps 4-5; `playbook.md` s3; `techniques/color-and-texture.md`, `techniques/typography-craft.md`, `techniques/micro-interactions.md` | tokens: type, color, grid, motion, direction contract |
| 4 | Comp | impeccable comp-led or code-led first viewport | desktop + mobile key-frame screenshots |
| 5 | Build | `techniques/README.md` recipes and starters; impeccable new-work step 6 | working site |
| 6 | Craft pass | impeccable `polish`/`animate`; `techniques/interface-checklist.md`; `playbook.md` s6 | every state and detail done |
| 7 | Jury pass | `rubric.md` gates then scores; impeccable `audit` + finish review | JURY.md, all categories >= 8 |
| 8 | Launch kit | `playbook.md` s8 | meta, OG, favicons, 404, credits, SUBMISSION.md |

## Done bar
- Every hard gate in `rubric.md` passes (Lighthouse mobile perf >= 90, LCP < 2.5 s, CLS < 0.1, no console errors, reduced motion, keyboard, contrast).
- Rubric: Design, Usability, Creativity, Content each >= 8, weighted total >= 8.0, Developer checklist >= 8.
- Desktop and mobile screenshots looked at, not just taken (`ui-verify`).
- Under 8 anywhere: state the exact anchor missed and what blocks it.

## Files
- `playbook.md`: the long process, hand-offs to the optional impeccable plugin, gotchas from real runs.
- `rubric.md`: jury-mirrored self-scoring, anchors per score, hard gates, how juries punish.
- `case-studies/`: winning sites, one file each: big idea, art direction, motion, tech, why it won, moves to steal.
- `inspiration/`: award-site database, studios, galleries, section patterns; search with `tools/inspo.py`.
- `resources.md`: outside references (repos, guides, standards) with links, licenses and what was taken.
- `techniques/`: tested code recipes and starter projects.

## Never
- Ship the category default (dark + neon glow, cream + serif, bento grid of cards, centered hero with two buttons).
- Gate content behind a loader or scroll-jack without a reason the concept gives.
- Submit to an award, buy a domain or post anything without the user's OK.
