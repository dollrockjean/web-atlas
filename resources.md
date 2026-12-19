# Resources: what to read and why it matters

Curated outside references. Everything here is linked, not copied; ideas are paraphrased in our own words and folded into
`playbook.md`, `rubric.md` and `techniques/`. Licenses were checked on GitHub on 2026-12-19. Where a source has no
open license (or share-alike), it is link-only: nothing was paraphrased beyond generic facts.

| # | Resource | License | Why it matters | Folded into |
|---|---|---|---|---|
| 1 | [anthropics/skills, frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Apache-2.0 (folder) | Two-pass token plan then self-critique; an explicit list of default AI looks to avoid; ground the design in the subject's own world. | `techniques/anti-slop.md`, `playbook.md` |
| 2 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | Narrow steering verbs, product context (PRODUCT.md) split from design system (DESIGN.md), P0-P3 triage, deterministic slop rules. | `techniques/anti-slop.md`, `rubric.md` |
| 3 | [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | MIT | MUST/SHOULD/NEVER interface checklist: targets, forms, URL state, animation limits. | `techniques/interface-checklist.md` |
| 4 | [ibelick/skills](https://github.com/ibelick/skills) and [ui-skills](https://github.com/ibelick/ui-skills) | MIT | Baseline UI rules as a review command: violating line, why, concrete fix; one skill per failure mode. | `techniques/anti-slop.md`, `techniques/interface-checklist.md` |
| 5 | [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | MIT | A library of per-brand DESIGN.md files as style anchors; inspired `inspo.py designmd`. | `tools/inspo.py`, `inspiration/README.md` |
| 6 | [bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills) | MIT | Splits agent rules (SKILL.md) from human rationale (DESIGN.md). | `playbook.md` |
| 7 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | Industry -> style -> palette -> anti-patterns lookup and a pre-delivery checklist. | `playbook.md` (delivery checklist) |
| 8 | [sergey-pimenov/awesome-web-animation](https://github.com/sergey-pimenov/awesome-web-animation) | CC0-1.0 | Index of animation libraries and books; fill gaps (FLIP, springs, Lottie). | `techniques/README.md` pointers |
| 9 | [alexpate/awesome-design-systems](https://github.com/alexpate/awesome-design-systems) | Unlicense | Real systems to read for token naming and component APIs. | `playbook.md` (design tokens) |
| 10 | [argyleink/open-props](https://github.com/argyleink/open-props) | MIT | Named easings, shadows and size scales as CSS variables; token vocabulary. | `techniques/anti-slop.md` (motion and tokens) |
| 11 | [darkroomengineering/lenis](https://github.com/darkroomengineering/lenis) | MIT | The smooth-scroll library our recipes use. | `techniques/smooth-scroll.md` |
| 12 | [web.dev learn](https://web.dev/learn) (Google) | Link only | Authoritative guides on Core Web Vitals, CSS, responsive design, accessibility. | `rubric.md` hard gates |
| 13 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [Understanding WCAG](https://www.w3.org/WAI/WCAG22/Understanding/) (W3C) | W3C document license, link only | The contrast, target size (2.5.8), focus appearance and motion criteria the gates map to. | `rubric.md`, `techniques/accessibility-with-motion.md` |
| 14 | [MDN Web Docs](https://developer.mozilla.org/) | CC-BY-SA, link only | The reference for CSS (scroll-driven animations, view transitions, container queries). | `techniques/` |
| 15 | [Practical Typography](https://practicaltypography.com/) (Matthew Butterick) | Link only | Plain rules for body size, line length, spacing, and when to break them. | `techniques/typography-craft.md` |
| 16 | [Utopia](https://utopia.fyi/) fluid type and space | Link only | A way to derive a fluid type and spacing scale from two viewport sizes. | `techniques/typography-craft.md` |
| 17 | [Every Layout](https://every-layout.dev/) | Link only | Layout primitives (stack, cluster, sidebar, switcher) instead of one-off media queries. | `techniques/layout-and-grids.md` |
| 18 | [Inclusive Components](https://inclusive-components.design/) (Heydon Pickering) | Link only | Accessible patterns for menus, tabs, cards, toggles. | `techniques/interface-checklist.md` |
| 19 | [Refactoring UI](https://refactoringui.com/) (Wathan, Schoger) | Link only (book) | Hierarchy through size, weight and colour rather than borders and boxes. | `techniques/anti-slop.md` |
| 20 | [Josh Comeau, the CSS articles](https://www.joshwcomeau.com/css/) | Link only | Deep, accurate explanations of layout, stacking contexts and animation. | `techniques/` |

## Ideas folded in (paraphrased)

- **Plan, then critique.** Write a compact token plan (named colours, type roles, a layout idea) before code, then
  attack it: which parts would you produce for any similar page? Replace those. (anthropics/skills, impeccable)
- **Name the defaults to avoid** and let the brief's own words override the list (anthropics/skills). See `techniques/anti-slop.md`.
- **Rank findings P0-P3** so blocking issues are fixed first (impeccable). Used in the rubric's fix list.
- **Context split.** PRODUCT.md holds who and why; DESIGN.md holds tokens and rules; later steps read both (impeccable).
- **Checklist wording.** MUST, SHOULD, NEVER with a one-line reason per rule (Vercel guidelines, ibelick).
- **Review output format.** Quote the violating line, say why it matters, give the fix (ibelick).
- **Style anchors as DESIGN.md.** `inspo.py designmd <id>` turns a database row into a short DESIGN.md-shaped brief (VoltAgent).
- **Pre-delivery checklist** by industry and a separate rationale file for humans (ui-ux-pro-max, bergside).
