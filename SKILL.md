---
name: web-atlas
description: Use when asked to design or build a website, landing page, portfolio or microsite that should look award-level (Awwwards, FWA, CSS Design Awards) or "like the best sites out there"; when you need a mood board of real award-winning sites for a direction ("luxury watch brand", "indie game studio"); when scoring a site against a jury-style rubric; or when you need tested motion, scroll, WebGL, typography and layout recipes. Provides a build process, rubric with hard gates, case studies, technique recipes with starter projects, and a searchable database of about 2,400 award sites. Skip for plain CRUD apps, backend work or quick CSS fixes.
---

# Web Atlas

An end-to-end playbook for award-level websites, plus the references an agent needs: a process, a scoring rubric,
case studies, tested technique recipes and a database of real award-winning sites.

## How to use
1. Read `ATLAS.md` (the nine-step flow and the done bar). It points into the rest.
2. Get references for the direction (paths are relative to this folder; run from here):
   - `python tools/inspo.py moodboard "<one-line direction>"` for 6-8 real sites with why each fits.
   - `python tools/inspo.py search --style editorial-serif --industry luxury --year 2026` for filtered lists.
   - `python tools/inspo.py designmd <site-id>` for a short DESIGN.md-style anchor from one site.
3. Follow `playbook.md` step by step. Pull recipes from `techniques/` and starters from `techniques/starters/`.
4. Before calling it done: `python tools/inspo.py lint <project folder>`, `techniques/interface-checklist.md`,
   then score with `rubric.md` (hard gates first, every category 8 or higher).
5. Avoid the generated look: `techniques/anti-slop.md`.

## Rules
- Take the pattern, never clone a site: change content, colour and type.
- Do not submit to awards, buy domains or publish without the owner's approval.
- Do not invent claims or numbers; label demonstration content as such.
- `examples/atlas-pilot/` is a finished site built with this process; read its `PRODUCT.md`, `DESIGN.md` and `JURY.md`.

Optional: the steps mention the impeccable plugin (https://github.com/pbakaus/impeccable) as a build and critique engine. Without it, follow the playbook's own steps.
