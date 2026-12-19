# Credits

## Reference repos and guides
Full table with licenses, links and what was taken: `resources.md`. In short, ideas were paraphrased (never copied
verbatim) from permissively licensed sources, with credit here and there:

| Source | License | Used for |
|---|---|---|
| anthropics/skills, frontend-design (Anthropic) | Apache-2.0 | plan-then-critique method, default-look avoid list |
| pbakaus/impeccable (Paul Bakaus) | Apache-2.0 | context split, P0-P3 triage, deterministic checks idea; optional engine for the playbook |
| vercel-labs/web-interface-guidelines (Vercel) | MIT | MUST/SHOULD/NEVER interface checklist |
| ibelick/skills, ibelick/ui-skills | MIT | baseline UI rules, review output format |
| VoltAgent/awesome-design-md | MIT | per-site DESIGN.md anchor idea (`inspo.py designmd`) |
| bergside/awesome-design-skills | MIT | agent rules vs human rationale split |
| nextlevelbuilder/ui-ux-pro-max-skill | MIT | industry to style lookup and delivery checklist idea |
| sergey-pimenov/awesome-web-animation | CC0-1.0 | animation reading index |
| alexpate/awesome-design-systems | Unlicense | token naming references |
| argyleink/open-props | MIT | token vocabulary |
| darkroomengineering/lenis | MIT | smooth-scroll recipe base |

Link-only (no text used): web.dev, MDN, W3C WCAG 2.2, Practical Typography, Utopia, Every Layout, Inclusive Components,
Refactoring UI, Josh Comeau's CSS articles.

## Data sources for sites.jsonl (public listings, facts only)
Awwwards (jury results, tags, palettes), CSS Design Awards (Website of the Day), Minimal Gallery, Httpster, One Page Love,
Hoverstat.es, Land-book, Brutalist Websites. Each row's `source` field links the public page that proves its listing.

## Libraries in the recipes and starters
GSAP (GreenSock standard license; free to use, not for building a competing no-code animation tool), Lenis (MIT),
three.js (MIT), react-three-fiber and drei (MIT), OGL (Unlicense), postprocessing (Zlib), Vite (MIT), Astro (MIT).
lygia is non-commercial and is referenced only, never bundled. Check each library's own license before shipping.

## Example site
`examples/atlas-pilot/` was designed and coded by Claude from a one-line brief. Fonts: Anybody (Etcetera Type Co) and
Atkinson Hyperlegible Next (Braille Institute), both SIL OFL. Plates are generated synthetic art.
