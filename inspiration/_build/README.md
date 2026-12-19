# Rebuild scripts
Run order (work dir %TEMP%/atlas): crawl_aw.py, parse_aw.py, crawl_x.py, probe.py aw_f.json probe.json (filter to year>=2024 or SOTY/SOTM/DEV first), probe.py extra.json probe_x.json, build.py, loaders.py (needs a first sites.jsonl), finalize.py, studios.py, patterns.py. notes.json holds hand-written why lines.
