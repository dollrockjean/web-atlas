# AGENTS.md: Web Atlas

For Codex, Gemini CLI, Cursor, Copilot and any other agent. (Claude Code users: `SKILL.md` has the same content as a skill.)

**What this repo is:** a build process, scoring rubric, case studies, tested code recipes and a searchable database of
about 2,400 award-winning websites, for making websites that look award-level.

**When to use it:** the user asks for a website, landing page or portfolio that should be exceptional, "award-winning",
or "like the best sites"; or asks for design references for a direction.

**Do this**
1. Read `ATLAS.md`, then `playbook.md`. Read `rubric.md` before the first design decision so the bar is known.
2. Get references (Python 3.8+, stdlib only; run from the repo root):
   - `python tools/inspo.py moodboard "<one-line direction>"`
   - `python tools/inspo.py search --style <s> --industry <i> --technique <t> --year <y> --limit 10`
   - `python tools/inspo.py designmd <site-id>`
3. Open 2-3 of the returned sites, name what to borrow (structure, motion, type, palette), then write a one-sentence
   big idea that names a mechanism, not a mood.
4. Build with `techniques/*.md` recipes and `techniques/starters/`. Check `techniques/anti-slop.md` and
   `techniques/interface-checklist.md`.
5. Verify: `python tools/inspo.py lint <your project folder>`, then Lighthouse, keyboard, reduced motion and mobile
   screenshots per `rubric.md`. Score honestly; fix anything under 8.

**Never:** clone a site, invent facts, publish, submit to an award or spend money without the user's OK.

**Test this repo:** `python tests/run_tests.py`
