# Web Atlas

A playbook, rubric and reference library for building award-level websites with an AI agent.
One line in ("a site for a moody indie game studio"), a site that can stand next to Awwwards winners out.

- **Process:** a nine-step flow from concept to launch kit (`ATLAS.md`, `playbook.md`).
- **Rubric:** jury-style scoring with hard gates (Lighthouse, CLS, reduced motion, keyboard, contrast) (`rubric.md`).
- **Database:** about 2,400 real award sites you can search and turn into mood boards (`inspiration/`, `tools/inspo.py`).
- **Case studies:** 12 winning sites, each broken down to the big idea and the moves worth stealing (`case-studies/`).
- **Technique recipes:** tested code for smooth scroll, scroll animation, text reveals, shaders, WebGL, page transitions,
  cursors, loaders, sound, accessibility with motion, performance, plus two starter projects (`techniques/`).
- **Anti-slop and interface checklists:** how to avoid the generated look (`techniques/anti-slop.md`, `techniques/interface-checklist.md`).
- **Outside references:** 20 curated sources with licenses and what was taken (`resources.md`).
- **Example:** `examples/atlas-pilot/`, a finished site built with this process, with its product brief, design system and jury log.

## Quick start
Needs Python 3.8+ (standard library only).

```
git clone <this repo> web-atlas
cd web-atlas
python tools/inspo.py moodboard "luxury watch brand"
python tools/inspo.py search --style editorial-serif --industry luxury --year 2026 --limit 10
python tools/inspo.py designmd igloo
python tools/inspo.py lint path/to/your/site
python tests/run_tests.py
```

## Install for your agent
- **Claude Code / Claude skills:** clone into your skills folder so the folder name is `web-atlas`
  (for example `<skills dir>/web-atlas`). `SKILL.md` at the root carries the trigger description.
- **Codex, Gemini CLI, Cursor, Copilot, others:** keep the repo in your project (or next to it) and point the agent at
  `AGENTS.md`; most tools read it automatically from the repo root. Or paste: "Read AGENTS.md in web-atlas and follow it."

## How an agent uses it
1. Reads `ATLAS.md` and `playbook.md`; reads `rubric.md` so the bar is known up front.
2. Runs `moodboard` for the direction, opens 2-3 sites, names what to borrow.
3. Writes the one-sentence big idea, a design system and a comp, builds with the recipes and starters.
4. Runs `lint`, the checklists and the rubric; fixes anything under 8; writes the launch kit.

## Examples
```
$ python tools/inspo.py moodboard "local bakery"       # 6-8 sites across 2-3 directions, each with why
$ python tools/inspo.py search -q cartier --award SOTM --alive --limit 10
$ python tools/inspo.py designmd igloo                 # DESIGN.md-shaped anchor for one site
$ python tools/inspo.py lint examples/atlas-pilot/src  # deterministic smoke checks
```
Try the finished example: `cd examples/atlas-pilot && npm install && npm run dev`.

## Layout
```
SKILL.md  AGENTS.md  ATLAS.md  playbook.md  rubric.md  resources.md
tools/inspo.py        search, moodboard, designmd, lint, check, selftest
inspiration/          sites.jsonl, studios, galleries, patterns, _build/ (rebuild scripts, Windows-oriented)
case-studies/  techniques/  examples/atlas-pilot/  tests/
```

## Honest limits
Tags in the database are derived from public tags, palettes, fonts and descriptions: a good filter, not truth. Some
sites will have gone offline (`alive` field). The `lint` command is a smoke test, not a judge. The browser recipe tests
in `techniques/_test/` need Node, Vite and Playwright and are not part of the default test run.

## License
Code and writing: MIT (`LICENSE`). The site list notes: CC BY 4.0 (`DATA-LICENSE.md`). Credits and third-party
licenses: `CREDITS.md`. Private by default: share the repo only with people you trust until you are ready to publish.
