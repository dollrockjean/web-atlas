# Web Atlas: inspiration database

Real, dated, sourced award-site references so a one-line direction ("luxury watch brand") becomes a mood board of
live sites to study. Built 2026-12-19 by crawling Awwwards (jury results, tags, palettes) plus Minimal Gallery, Httpster,
One Page Love, Hoverstat.es and Land-book, plus CSS Design Awards Website-of-the-Day winners (via the browser pane) and Brutalist Websites, then fetching every site's home page for status, fonts and tech signals.
Store URLs only, no screenshots or copied text.

## Use
    python tools/inspo.py moodboard "local bakery"        # 6-8 sites across 2-3 directions, with why
    python tools/inspo.py search --style editorial-serif --industry luxury --technique three --year 2026
    python tools/inspo.py search -q cartier --award SOTM --alive --limit 10
    python tools/inspo.py stats | check | selftest
Open 2-3 of the board's URLs, name what to borrow (structure, motion, type, palette), then hand to the design pipeline.
Do not clone a site: take the pattern, change the content, colour and type.

## Files
- sites.jsonl   one site per line (schema below)
- studios.md    34 studios that win repeatedly, best 3 sites each
- galleries.md  each gallery: good for, URL patterns, free or not, plus verified GitHub lists
- patterns.md   winning patterns by section (hero, nav, grid, case study, footer, loader, 404, cursor) with 3 examples

## Schema (sites.jsonl)
id, url, name, studio, year, date (YYYY-MM when known), awards [{name, src}], industry [1-3], styles [1-5],
techniques [], palette [hex] + palette_note (Awwwards sites only), type [font families found in the CSS], stack,
score (Awwwards jury, /10), why (one specific line), source (page proving the listing), alive (yes|no|blocked), checked.
Award names: SOTY, SOTM, SOTD, DEV (Awwwards), HM, NOM, FEATURED (curated gallery pick, src = that gallery page).
Allowed industry/style/technique values live in inspo.py (INDUSTRY, STYLE, TECH); `check` rejects anything else.

## Honest limits
- styles and industry are derived from Awwwards tags, palette, fonts and description keywords; treat as a good filter, not truth.
- techniques come from tags plus a scan of the home page, CSS and first scripts; "preloader" and "custom-cursor" are hints.
- alive: no = failed to load 2026-12-19 (kept only when it won a top award); blocked = bot-blocked but exists.
- CSS Design Awards answers scripts with HTTP 502 but loads in a browser, so 57 recent WOTD winners were read there (_build/css_wotd.tsv). FWA (JS-rendered) and Webby Gallery (login) are not listed.
- Undated curated picks (Brutalist Websites, One Page Love, Hoverstat.es, Land-book) carry year 2026 = year seen, not year built.
- No true horror/dark-game sites exist in the sources; the dark-mood boards use the darkest game, film and experimental sites.
- inspo.py moodboard scores mood words (moody, playful, warm, luxury, techy...) and real palette luminance from the hex values.
- Refresh: the build scripts and run order are in _build/README.md.
