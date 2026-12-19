import json, os
W = os.path.join(os.environ['TEMP'], 'atlas')
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + os.sep
rows = {json.loads(l)['url']: json.loads(l) for l in open(D + 'sites.jsonl', encoding='utf8')}
merged = json.load(open(os.path.join(W, 'merged.json')))
tags = {m['url']: m['_tags'] for m in merged}
RANK = {'SOTY': 6, 'SOTM': 4, 'DEV': 3, 'SOTD': 2}


def rk(r):
    return max([RANK.get(a['name'], 0) for a in r['awards']] or [0]) * 10 + (r['year'] - 2000)


def pick(pred, n=3, recent=2024):
    c = [r for u, r in rows.items() if pred(r, tags.get(u, [])) and r['alive'] == 'yes' and r['awards'][0]['name'] != 'FEATURED' and r['year'] >= recent]
    c.sort(key=lambda r: -rk(r))
    out, studios = [], set()
    for r in c:
        if r['studio'] and r['studio'] in studios:
            continue
        out.append(r)
        studios.add(r['studio'])
        if len(out) == n:
            break
    return out


P = [
    ('Hero', [
        ('Full-viewport real-time 3D scene', 'The hero is a live WebGL scene the visitor can nudge (mouse, drag, scroll). It states the brand\'s craft before any copy loads. Keep one line of headline over it and a visible scroll cue; ship a still image fallback for low-power devices.',
         lambda r, t: 'webgl-immersive' in r['styles'] and 'three' in r['techniques'] and 'Fullscreen' in t),
        ('Type-only hero, one huge line', 'A headline set at 12-20vw with tight tracking, no imagery; motion comes from per-line or per-letter reveals and a variable-weight hover. Cheap, fast, memorable.',
         lambda r, t: 'kinetic-type' in r['styles'] or ('Typography' in t and 'Clean' in t and 'Animation' in t)),
        ('Full-bleed photo or video hero', 'A single cinematic image or looped video fills the screen, with the nav as the only chrome. Works for luxury, food, hospitality, architecture.',
         lambda r, t: 'photo-led' in r['styles'] and ('Big Background Images' in t or 'Video' in t or 'Fullscreen' in t)),
    ]),
    ('Navigation', [
        ('Unconventional navigation', 'The menu is part of the concept: radial, a timeline, a spatial map, or a full-screen overlay with oversized type. Use when the site is an experience; keep a plain fallback for utility pages.',
         lambda r, t: 'unusual-nav' in r['techniques'] or 'Unusual Navigation' in t),
        ('Full-screen overlay menu', 'A minimal top bar opens an overlay with huge links, sub-links and a contact line; links get a staggered reveal and a hover state that dims the siblings.',
         lambda r, t: 'Navigation Menu' in t),
    ]),
    ('Project grid / gallery', [
        ('Gallery grid with hover distortion or preview', 'Work shown as a grid or list where hover swaps a preview image, a video or a shader ripple; the click expands into the case study with a shared-element transition.',
         lambda r, t: 'gallery-grid' in r['styles'] or 'Gallery' in t),
        ('Horizontal scroll rail', 'Projects pinned in a sideways rail driven by vertical scroll; good for 5-12 pieces of equal weight.',
         lambda r, t: 'horizontal-scroll' in r['techniques']),
    ]),
    ('Case-study / project page', [
        ('Story-sequenced project page', 'Hero image, one-line outcome, then alternating full-width media and short text blocks, ending in a "next project" teaser that pulls the visitor on.',
         lambda r, t: 'Project Page' in t or 'About Page' in t),
    ]),
    ('Footer', [
        ('Footer as a final set-piece', 'The last screen carries oversized contact type, a live clock or location, social links and a playful or 3D detail. Winners treat it as the call to action, not an afterthought.',
         lambda r, t: 'Footer Design' in t),
    ]),
    ('Loaders and intros', [
        ('Branded preloader', 'A short (1-2 s) counter, logo build or progress word that masks asset loading and sets tone; never longer than the actual load, skippable on repeat visits. Heuristic: these sites ship preloader or loader markup in their home page.',
         lambda r, t: 'preloader' in r['techniques'] and ('gsap' in r['techniques'] or 'webgl' in r['techniques'])),
    ]),
    ('404 page', [
        ('Designed dead end', 'The 404 is a small game, a joke in the brand voice or a full-bleed illustration with one clear way home. Cheap to build, often cited in jury notes.',
         lambda r, t: '404 pages' in t),
    ]),
    ('Cursor', [
        ('Custom cursor', 'A dot or ring that grows over links, turns into a label ("View", "Drag") over media and hides over text fields. Disable on touch devices and when the user prefers reduced motion. Heuristic: these sites hide the native cursor in their CSS.',
         lambda r, t: 'custom-cursor' in r['techniques'] and 'gsap' in r['techniques']),
    ]),
    ('Page transitions', [
        ('Persistent-canvas or wipe transitions', 'Pages change without a white flash: a wipe, a shared-element morph or a 3D camera move that keeps the scene alive between routes.',
         lambda r, t: 'page-transitions' in r['techniques'] and ('barba' in r['techniques'] or 'webgl' in r['techniques'])),
    ]),
    ('Scroll storytelling', [
        ('Pinned scenes with scroll-scrubbed motion', 'The story advances with scroll: pinned sections, scrubbed timelines, camera moves, with copy in short beats. Smooth scroll (Lenis) keeps scrub motion from stuttering.',
         lambda r, t: 'scrollytelling' in r['styles'] and 'scrolltrigger' in r['techniques'] and 'lenis' in r['techniques']),
    ]),
    ('Colour system', [
        ('Two-colour discipline', 'One saturated accent plus one near-black or off-white carries the whole brand (the Lando Norris acid-lime and black is the recent example). Fewer colours, bigger type, more contrast.',
         lambda r, t: 'minimal-mono' in r['styles'] and 'maximal-color' not in r['styles'] and r['year'] >= 2025),
    ]),
]
out = ['# Winning patterns by section', '',
       'Each pattern lists 3 live examples from sites.jsonl (jury-awarded, link alive on 2026-12-19, one per studio, 2024+ weighted). Patterns are described in my own words from the tags, tech signals and layouts of those sites.',
       'Tech signals ("preloader", "custom cursor") are detected from the home-page source and CSS, so they are strong hints, not proof of how good the effect is. Open the example before copying.', '']
for sec, items in P:
    out.append('## ' + sec)
    for name, desc, pred in items:
        ex = pick(pred)
        out.append('### ' + name)
        out.append(desc)
        for r in ex:
            out.append('- %s (%d, %s): %s' % (r['name'], r['year'], '+'.join(a['name'] for a in r['awards']), r['url']))
        if not ex:
            out.append('- (no live example matched in the db; widen with `inspo.py search`)')
        out.append('')
open(D + 'patterns.md', 'w', encoding='utf8').write('\n'.join(out) + '\n')
print(sum(1 for l in out if l.startswith('- (no')), 'empty')
