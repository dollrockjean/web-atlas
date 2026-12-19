#!/usr/bin/env python3
"""inspo.py - query the Web Atlas inspiration database (inspiration/sites.jsonl).

  inspo.py search [--style X] [--industry Y] [--technique Z] [--year 2025] [--award SOTD] [--studio S] [-q text] [--limit N]
  inspo.py moodboard "one-line direction" [--limit 8]
  inspo.py stats
  inspo.py check
  inspo.py designmd <site-id>      short DESIGN.md-shaped brief for one site (a style anchor)
  inspo.py lint <folder>           deterministic anti-slop smoke checks on html/css/js/jsx/tsx/svelte/vue
  inspo.py selftest

Stdlib only, Windows/Mac. One compact line per site. Tags are comma separated; repeat or comma-join
filters (all must match within one flag unless you use --any).
"""
import argparse, json, os, re, sys
from collections import Counter, defaultdict
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
def _find_db():
    """INSPO_DB env var, else the database next to this tool (repo layout), else the Claude skill layout."""
    for rel in (('..', 'inspiration', 'sites.jsonl'),
                ('..', 'skills', 'design', 'references', 'web', 'inspiration', 'sites.jsonl')):
        c = os.path.normpath(os.path.join(HERE, *rel))
        if os.path.exists(c):
            return c
    return os.path.normpath(os.path.join(HERE, '..', 'inspiration', 'sites.jsonl'))


DEFAULT = _find_db()
DB = os.environ.get('INSPO_DB', DEFAULT)

INDUSTRY = set('''agency portfolio product-saas ecommerce editorial event nonprofit game music fashion luxury food-drink architecture
real-estate sports film-tv culture-education art-illustration photography automotive travel-hospitality health finance corporate
campaign tech-hardware local-business beauty kids other'''.split())
STYLE = set('''brutalist editorial-serif swiss-grid kinetic-type webgl-immersive 3d-product minimal-mono maximal-color retro-futurism bento
scrollytelling y2k organic dark-luxury light-minimal dark-tech illustrative playful photo-led video-led experimental type-led
gallery-grid horizontal-scroll split-screen retro collage glass gradient-mesh pixel hand-drawn'''.split())
TECH = set('''gsap scrolltrigger lenis locomotive-scroll three r3f shaders webgl webgpu view-transitions scroll-driven-css variable-fonts
custom-cursor page-transitions canvas-2d svg-morph video-scrub lottie rive spline barba swup pixi horizontal-scroll marquee sound
webflow framer nextjs nuxt astro wordpress shopify sanity contentful prismic svelte react vue css-animations parallax infinite-scroll
split-text microinteractions unusual-nav preloader'''.split())
REQ = ('id', 'url', 'name', 'year', 'awards', 'industry', 'styles', 'techniques', 'why', 'source', 'alive', 'checked')
ALIVE = {'yes', 'no', 'blocked'}


def load(path=None):
    p = path or DB
    rows = []
    with open(p, encoding='utf8') as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                o = json.loads(line)
            except Exception as e:
                raise SystemExit('bad json line %d: %s' % (n, e))
            o['_n'] = n
            rows.append(o)
    return rows


def dom(u):
    h = urlparse(u).netloc.lower()
    return h[4:] if h.startswith('www.') else h


def line(o, extra=''):
    aw = '+'.join(a['name'] for a in o.get('awards', [])) or '-'
    s = '%s | %s | %s | %s | %s | %s | %s' % (o['name'], o['year'], aw, ','.join(o['industry'][:2]), ','.join(o['styles'][:3]),
                                           ','.join(o['techniques'][:4]), o['url'])
    if o.get('alive') == 'no':
        s += ' [DEAD]'
    return s + extra


def tags(arg):
    out = []
    for a in arg or []:
        out += [x.strip().lower() for x in a.split(',') if x.strip()]
    return out


def award_rank(o):
    w = {'SOTY': 6, 'DEV': 3, 'SOTM': 4, 'SOTD': 2, 'FWA': 3, 'WOTD': 2, 'WEBBY': 3, 'HM': 1, 'NOM': 1}
    return max([w.get(a['name'], 1) for a in o.get('awards', [])] or [0])


def cmd_search(a):
    rows = load()
    st, ind, te = tags(a.style), tags(a.industry), tags(a.technique)
    res = []
    for o in rows:
        if a.alive and o.get('alive') == 'no':
            continue
        if st and not all(x in o['styles'] for x in st):
            continue
        if ind and not all(x in o['industry'] for x in ind):
            continue
        if te and not all(x in o['techniques'] for x in te):
            continue
        if a.year and str(o['year']) not in [y.strip() for y in str(a.year).split(',')]:
            continue
        if a.award and not any(a.award.upper() == x['name'].upper() for x in o['awards']):
            continue
        if a.studio and a.studio.lower() not in (o.get('studio') or '').lower():
            continue
        if a.q:
            blob = ' '.join([o['name'], o.get('studio') or '', o['why'], ' '.join(o.get('type') or []), o.get('stack') or '']).lower()
            if not all(w in blob for w in a.q.lower().split()):
                continue
        res.append(o)
    res.sort(key=lambda o: (-award_rank(o), -int(o['year']), o['name']))
    for o in res[:a.limit]:
        print(line(o))
    print('-- %d match, showing %d' % (len(res), min(len(res), a.limit)))
    return 0


# keyword -> (industry tags, style tags, technique tags, free-text words). Matched on stems in the direction.
KEYS = [
    (r'luxur|premium|high.?end|jewel|haute|couture|elegant|prestige', ['luxury', 'fashion'], ['dark-luxury', 'editorial-serif', 'photo-led'], [], ''),
    (r'watch|horolog|timepiece|chrono', ['luxury', 'ecommerce', 'tech-hardware'], ['dark-luxury', '3d-product', 'editorial-serif'], ['three', 'webgl'], 'watch cartier'),
    (r'game|gaming|gamer|studio.*game|esport|playstation|xbox', ['game'], ['webgl-immersive', 'playful', 'maximal-color'], ['three', 'webgl'], 'game'),
    (r'indie', ['game', 'art-illustration'], ['illustrative', 'hand-drawn', 'pixel'], [], ''),
    (r'roblox|minecraft|fortnite|kids|children|toy|cartoon|fun', ['game', 'kids'], ['playful', 'maximal-color', 'illustrative'], ['microinteractions'], 'game play'),
    (r'bakery|bake|bread|pastry|cake|cafe|coffee|restaurant|food|drink|kitchen|pizza|bar\b|brewery|wine|chocolate', ['food-drink', 'local-business'], ['organic', 'illustrative', 'photo-led', 'playful'], [], 'food'),
    (r'local|small business|shop|neighbou?rhood|family|boutique|salon|studio.*local', ['local-business', 'food-drink'], ['organic', 'photo-led', 'light-minimal'], [], ''),
    (r'saas|dashboard|software|\bapp\b|platform|startup|b2b|devtool|developer|api|fintech|product', ['product-saas'], ['dark-tech', 'bento', 'light-minimal'], [], 'product'),
    (r'\bai\b|artificial|machine learning|llm|agent|model', ['product-saas', 'tech-hardware'], ['dark-tech', 'gradient-mesh', 'bento'], ['shaders', 'webgl'], 'ai'),
    (r'portfolio|personal|freelanc|designer|developer.*site', ['portfolio'], ['type-led', 'experimental', 'minimal-mono'], [], 'portfolio'),
    (r'agency|studio|creative', ['agency'], ['type-led', 'kinetic-type', 'experimental'], [], ''),
    (r'fashion|clothing|apparel|streetwear|brand', ['fashion', 'ecommerce'], ['editorial-serif', 'photo-led', 'maximal-color'], [], 'fashion'),
    (r'shop|store|ecommerce|e-commerce|sell|commerce|merch', ['ecommerce'], ['3d-product', 'photo-led', 'light-minimal'], [], ''),
    (r'music|album|band|artist|festival|concert|dj', ['music', 'event'], ['maximal-color', 'kinetic-type', 'experimental'], ['sound'], 'music'),
    (r'film|movie|cinema|video|documentary|tv', ['film-tv'], ['video-led', 'dark-luxury', 'scrollytelling'], [], 'film'),
    (r'architect|interior|real estate|property|furniture|design studio', ['architecture', 'real-estate'], ['minimal-mono', 'photo-led', 'swiss-grid'], [], 'architecture'),
    (r'museum|gallery|exhibit|culture|education|school|university|course', ['culture-education', 'art-illustration'], ['editorial-serif', 'gallery-grid', 'scrollytelling'], [], ''),
    (r'nonprofit|charity|climate|sustainab|cause|social|campaign|ngo', ['nonprofit', 'campaign'], ['scrollytelling', 'illustrative', 'editorial-serif'], [], 'story'),
    (r'car|auto|vehicle|electric|ev\b|motor|bike', ['automotive', 'tech-hardware'], ['3d-product', 'dark-tech', 'webgl-immersive'], ['three'], ''),
    (r'travel|hotel|resort|tour|hospitality|destination', ['travel-hospitality'], ['photo-led', 'editorial-serif', 'video-led'], [], ''),
    (r'health|wellness|medical|clinic|fitness|yoga|skincare|beauty|cosmetic', ['health', 'beauty'], ['organic', 'light-minimal', 'photo-led'], [], ''),
    (r'finance|bank|invest|insur|crypto|payment', ['finance', 'product-saas'], ['dark-tech', 'light-minimal', 'bento'], [], ''),
    (r'sport|athlet|racing|f1|football|soccer|basketball', ['sports'], ['kinetic-type', 'maximal-color', 'photo-led'], [], ''),
    (r'brutal|raw|anti.?design|ugly', [], ['brutalist', 'experimental'], [], ''),
    (r'retro|vintage|y2k|90s|80s|nostalg|pixel', [], ['retro', 'y2k', 'retro-futurism', 'pixel'], [], ''),
    (r'minimal|clean|simple|swiss|whitespace', [], ['minimal-mono', 'light-minimal', 'swiss-grid'], [], ''),
    (r'3d|three|webgl|immersive|interactive|shader', [], ['webgl-immersive', '3d-product'], ['three', 'webgl', 'shaders'], ''),
    (r'colou?rful|vibrant|bold|loud|playful|fun', [], ['maximal-color', 'playful'], [], ''),
    (r'organic|natural|earth|warm|handmade|craft|artisan', [], ['organic', 'hand-drawn', 'illustrative'], [], ''),
    (r'story|scroll|narrative|journey', [], ['scrollytelling'], ['scrolltrigger'], ''),
]


STOP = {'brand', 'studio', 'landing', 'page', 'site', 'website', 'local', 'dashboard', 'company', 'game', 'games', 'agency', 'portfolio', 'design', 'with', 'that', 'this', 'from', 'your', 'about', 'online', 'store', 'shop'}


# Mood words -> (luminance preference, style tags, techniques, warm palette?). Luminance is scored from the real hex palette.
MOODS = [
    (r'moody|dark|atmospheric|cinematic|eerie|horror|noir|gothic|haunt|spooky|creepy|night|mysterious|brooding|black|ominous|dystopi', 'dark',
     ['dark-luxury', 'dark-tech', 'webgl-immersive', 'scrollytelling', 'video-led', 'experimental'], ['webgl', 'three'], False),
    (r'playful|fun\b|kids|children|cheerful|whimsic|quirky|cartoon|toy', 'bright', ['maximal-color', 'playful', 'illustrative'], [], False),
    (r'luxur|premium|elegan|refined|prestig|upscale', None, ['editorial-serif', 'dark-luxury', 'light-minimal'], [], False),
    (r'techy|futurist|sci-?fi|cyber|space|neon', 'dark', ['retro-futurism', 'webgl-immersive', 'dark-tech'], ['webgl', 'three'], False),
    (r'warm|cozy|local|homey|homely|rustic|handmade|artisan|friendly|family', 'light', ['organic', 'hand-drawn', 'illustrative'], [], True),
    (r'bright|airy|fresh|clean|light\b|minimal', 'light', ['light-minimal', 'swiss-grid'], [], False),
]
CUR = {'lum': None, 'sty': Counter(), 'warm': False}


def hexlum(h):
    h = h.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255


def hexwarm(h):
    import colorsys
    h = h.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    hh, s, v = colorsys.rgb_to_hsv(r, g, b)
    return s > 0.25 and v > 0.4 and (hh < 0.14 or hh > 0.93)


def mood_profile(text):
    t = text.lower()
    m = {'lum': None, 'sty': Counter(), 'tec': Counter(), 'warm': False}
    for rx, lum, sty, tec, warm in MOODS:
        if re.search(rx, t):
            if lum and (m['lum'] is None or lum == 'dark'):
                m['lum'] = lum
            for x in sty: m['sty'][x] += 1
            for x in tec: m['tec'][x] += 1
            m['warm'] = m['warm'] or warm
    return m


def mood_score(o):
    m = CUR
    s = 0.0
    if not (m['lum'] or m['sty'] or m['warm']):
        return 0.0
    pal = o.get('palette') or []
    if m['lum'] and pal:
        avg = sum(hexlum(c) for c in pal[:3]) / len(pal[:3])
        s += (0.4 - avg) * 9 if m['lum'] == 'dark' else (avg - 0.45) * 8 if m['lum'] == 'light' else (avg - 0.5) * 8
    elif m['lum'] == 'dark':
        s += 2.5 if any(x in o['styles'] for x in ('dark-luxury', 'dark-tech')) else -1.0
    if m['warm'] and pal:
        s += 1.5 * sum(hexwarm(c) for c in pal[:3]) / len(pal[:3])
    for x in o['styles']:
        s += m['sty'].get(x, 0) * 1.2
    for x in o['techniques']:
        s += m['tec'].get(x, 0) * 0.4
    if m['lum'] == 'dark' and any(x in o['styles'] for x in ('maximal-color', 'playful', 'light-minimal')) and not any(x in o['styles'] for x in ('dark-luxury', 'dark-tech')):
        s -= 6.0
    return s


def direction_profile(text):
    t = text.lower()
    ind, sty, tec, words = Counter(), Counter(), Counter(), []
    hits = 0
    for rx, i, s, te, w in KEYS:
        if re.search(rx, t):
            hits += 1
            for x in i: ind[x] += 1
            for x in s: sty[x] += 1
            for x in te: tec[x] += 1
            words += w.split()
    for w in re.findall(r'[a-z0-9]{4,}', t):
        words.append(w)
    return ind, sty, tec, set(words), hits


def score(o, ind, sty, tec, words):
    s = 0.0
    for k, x in enumerate(o['industry']):
        s += ind.get(x, 0) * (5.0 if k == 0 else 2.2)
    for x in o['styles']:
        s += sty.get(x, 0) * 1.4
    for x in o['techniques']:
        s += tec.get(x, 0) * 0.5
    blob = (o['name'] + ' ' + o['why'] + ' ' + (o.get('studio') or '')).lower()
    s += sum((4.0 if w in o['name'].lower() else 0.8) for w in words if w in blob and w not in STOP)
    s += mood_score(o)
    if s <= 0:
        return 0.0
    s += award_rank(o) * 0.35 + (int(o['year']) - 2022) * 0.25
    return s


def cmd_moodboard(a):
    rows = [o for o in load() if o.get('alive') != 'no']
    ind, sty, tec, words, hits = direction_profile(a.direction)
    mp = mood_profile(a.direction)
    CUR.update(mp)
    if mp['lum'] == 'dark':
        for x in ('playful', 'maximal-color', 'light-minimal'):
            sty.pop(x, None)
    for x, n in mp['sty'].items():
        sty[x] += n
    if not (ind or sty or tec or mp['sty']):
        print('no keyword match; try industry or style words (e.g. "luxury watch", "indie game")')
        return 1
    ranked = sorted(((score(o, ind, sty, tec, words), o) for o in rows), key=lambda x: -x[0])
    ranked = [(s, o) for s, o in ranked if s > 0]
    # direction = primary style of each candidate; pick top 3 directions by summed score of top candidates
    groups = defaultdict(list)
    for s, o in ranked[:80]:
        key = next((x for x in o['styles'] if sty.get(x)), o['styles'][0] if o['styles'] else 'general')
        groups[key].append((s, o))
    order = sorted(groups, key=lambda k: -(groups[k][0][0] * 2 + sum(s for s, _ in groups[k][1:3])))[:3]
    picked, studios, doms = [], set(), set()
    per = max(2, (a.limit + len(order) - 1) // len(order))
    hits = [(s, o) for s, o in ranked[:40] if any(w in o['name'].lower() for w in words if w not in STOP and len(w) > 3)][:2]
    for s, o in hits + ranked[:12]:  # literal name matches, then the best scores, always make the board
        if len(picked) >= 4:
            break
        d = dom(o['url'])
        if d not in doms:
            picked.append((next((x for x in o['styles'] if sty.get(x)), o['styles'][0]), o))
            doms.add(d)
            studios.add((o.get('studio') or '').lower())
    order += [k for k, _ in picked if k not in order]
    for k in order:
        n = 0
        for s, o in groups[k]:
            d, st = dom(o['url']), (o.get('studio') or '').lower()
            if d in doms or (st and st in studios and len(picked) < a.limit - 1) or len(picked) >= a.limit:
                continue
            picked.append((k, o))
            doms.add(d)
            studios.add(st)
            n += 1
            if n >= per or len(picked) >= a.limit:
                break
    for s, o in ranked:  # top up if short
        if len(picked) >= min(a.limit, 6):
            break
        if dom(o['url']) not in doms:
            picked.append((next((x for x in o['styles'] if sty.get(x)), o['styles'][0]), o))
            doms.add(dom(o['url']))
    print('moodboard: %s' % a.direction)
    last = None
    for k, o in sorted(picked, key=lambda x: order.index(x[0]) if x[0] in order else 9):
        if k != last:
            print('[direction: %s]' % k)
            last = k
        print('  ' + line(o))
        print('    why: ' + o['why'])
        if o.get('type') or o.get('palette'):
            print('    type: %s | palette: %s' % (', '.join(o.get('type') or ['?'][:1]), ' '.join((o.get('palette') or [])[:4])))
    return 0


def cmd_stats(a):
    rows = load()
    print('sites: %d  alive: %d  dead: %d  blocked: %d' % (len(rows), sum(o['alive'] == 'yes' for o in rows),
          sum(o['alive'] == 'no' for o in rows), sum(o['alive'] == 'blocked' for o in rows)))
    for label, f in (('year', lambda o: [str(o['year'])]), ('award', lambda o: [x['name'] for x in o['awards']]),
                     ('industry', lambda o: o['industry'][:1]), ('style', lambda o: o['styles']),
                     ('technique', lambda o: o['techniques']), ('source', lambda o: [dom(o['source'])])):
        c = Counter(x for o in rows for x in f(o))
        print('%s: %s' % (label, ', '.join('%s %d' % kv for kv in c.most_common(40))))
    return 0


def check_rows(rows):
    err, seen = [], {}
    for o in rows:
        n = o.get('_n', '?')
        miss = [k for k in REQ if k not in o or o[k] in (None, '', [])]
        for k in miss:
            if k in ('awards', 'techniques') and k in o and o[k] == [] and k == 'techniques':
                continue
            err.append('line %s %s: missing %s' % (n, o.get('name', '?'), k))
        if miss:
            continue
        if not str(o['url']).startswith(('http://', 'https://')):
            err.append('line %s: bad url' % n)
        if not (2005 <= int(o['year']) <= 2027):
            err.append('line %s: year %s' % (n, o['year']))
        if o['alive'] not in ALIVE:
            err.append('line %s: alive %s' % (n, o['alive']))
        for a in o['awards']:
            if not (isinstance(a, dict) and a.get('name') and str(a.get('src', '')).startswith('http')):
                err.append('line %s %s: award without source url' % (n, o['name']))
        if not str(o['source']).startswith('http'):
            err.append('line %s: source not url' % n)
        for key, allowed in (('industry', INDUSTRY), ('styles', STYLE), ('techniques', TECH)):
            for x in o[key]:
                if x not in allowed:
                    err.append('line %s %s: unknown %s tag %r' % (n, o['name'], key, x))
        if len(o['why']) < 30:
            err.append('line %s %s: why too short' % (n, o['name']))
        d = dom(o['url'])
        if d in seen:
            err.append('line %s %s: duplicate domain %s (line %s)' % (n, o['name'], d, seen[d]))
        seen[d] = n
        if o['id'] in seen:
            err.append('line %s: duplicate id %s' % (n, o['id']))
        seen[o['id']] = n
    return err


def cmd_check(a):
    rows = load()
    err = check_rows(rows)
    for e in err[:60]:
        print(e)
    print('check: %d rows, %d problems' % (len(rows), len(err)))
    return 1 if err else 0


def cmd_designmd(a):
    rows = load()
    key = a.site.lower()
    hit = [o for o in rows if o['id'] == key] or [o for o in rows if key in o['id'] or key in o['name'].lower()]
    if not hit:
        print('no site matches %r' % a.site)
        return 1
    o = hit[0]
    print('# DESIGN.md anchor: %s' % o['name'])
    print('\nSource: %s (studio: %s, %s). Study the pattern; do not clone.\n' % (o['url'], o.get('studio') or 'n/a', o['year']))
    print('## Intent\n%s\n' % o['why'])
    print('## Tokens')
    if o.get('palette'):
        print('- Palette: %s (%s)' % (', '.join(o['palette']), o.get('palette_note', '')))
    if o.get('type'):
        print('- Type: %s' % ', '.join(o['type']))
    print('- Styles: %s' % ', '.join(o['styles']))
    print('- Industry: %s' % ', '.join(o['industry']))
    print('\n## Techniques\n%s\n' % (', '.join(o['techniques']) or 'none recorded'))
    if o.get('stack'):
        print('Stack: %s\n' % o['stack'])
    print('## Do\n- Borrow the structure and the idea behind the interaction.\n- Change content, colour and type to your own subject.')
    print('## Do not\n- Copy layout, copy text, or palette one to one.')
    return 0


LINT_EXT = ('.html', '.htm', '.css', '.js', '.jsx', '.ts', '.tsx', '.vue', '.svelte', '.astro')
LINT_SKIP = {'node_modules', 'dist', 'build', '.git', '__pycache__', '.next', '.astro'}


def lint_text(name, t):
    """Return a list of (line, rule, message) for one file's text."""
    out = []
    low = t.lower()
    for n, ln in enumerate(t.split('\n'), 1):
        l = ln.lower()
        if re.search(r'transition\s*:\s*all\b', l):
            out.append((n, 'transition-all', 'transition: all animates everything; list the properties'))
        if re.search(r'outline\s*:\s*(none|0)\b', l) and 'focus-visible' not in low:
            out.append((n, 'outline-none', 'outline removed with no :focus-visible replacement in this file'))
        if 'user-scalable=no' in l or 'maximum-scale=1' in l:
            out.append((n, 'zoom-disabled', 'never disable pinch zoom'))
        if 'lorem ipsum' in l:
            out.append((n, 'placeholder-text', 'placeholder copy'))
        if re.search(r'\bh-screen\b|height\s*:\s*100vh', l):
            out.append((n, 'vh-height', 'use dvh or svh for full-height sections on mobile'))
        if re.search(r'<img\b', l) and not re.search(r'\balt\s*=', l) and '>' in l:
            out.append((n, 'img-alt', 'img without alt'))
        if re.search(r'<button\b[^>]*>\s*<(svg|i|img)\b', l) and 'aria-label' not in l:
            out.append((n, 'icon-button-name', 'icon-only button without aria-label'))
    if name.endswith(('.css', '.html', '.htm', '.astro', '.vue', '.svelte')) and re.search(r'(animation|transition)\s*:', low) \
            and 'prefers-reduced-motion' not in low:
        out.append((0, 'reduced-motion', 'animations present but no prefers-reduced-motion handling in this file'))
    if name.endswith(('.html', '.htm')):
        hs = [int(x) for x in re.findall(r'<h([1-6])\b', low)]
        for prev, cur in zip(hs, hs[1:]):
            if cur > prev + 1:
                out.append((0, 'heading-skip', 'heading level jumps from h%d to h%d' % (prev, cur)))
                break
    return out


def cmd_lint(a):
    total = 0
    for root, dirs, files in os.walk(a.folder):
        dirs[:] = [d for d in dirs if d not in LINT_SKIP]
        for fn in sorted(files):
            if not fn.lower().endswith(LINT_EXT):
                continue
            path = os.path.join(root, fn)
            try:
                with open(path, encoding='utf8', errors='replace') as f:
                    t = f.read()
            except OSError:
                continue
            for n, rule, msg in lint_text(fn.lower(), t):
                total += 1
                print('%s:%s [%s] %s' % (path, n or '-', rule, msg))
    print('lint: %d finding(s). Smoke test only; see techniques/anti-slop.md for triage.' % total)
    return 1 if total and a.strict else 0


def selftest_extra():
    bad = '<h1>a</h1><h3>b</h3><img src=x><button><svg></svg></button><style>a{transition: all .3s; outline:none}</style>'
    rules = {r for _, r, _ in lint_text('x.html', bad)}
    want = {'transition-all', 'outline-none', 'img-alt', 'icon-button-name', 'heading-skip', 'reduced-motion'}
    assert want <= rules, 'lint missed %s' % (want - rules)
    good = '<h1>a</h1><h2>b</h2><img src=x alt="y"><style>a{transition: opacity .3s} @media (prefers-reduced-motion: reduce){a{transition:none}}</style>'
    assert not lint_text('x.html', good), lint_text('x.html', good)


def cmd_selftest(a):
    global DB
    if os.path.exists(DB):
        rows = load()
        err = check_rows(rows)
        assert not err, 'check failed: %s' % err[:3]
        assert len(rows) >= 250, 'only %d rows' % len(rows)
        boards = ['luxury watch brand', 'indie game studio', 'Roblox game landing page', 'local bakery', 'AI SaaS dashboard']
        for b in boards:
            ns = argparse.Namespace(direction=b, limit=8)
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = cmd_moodboard(ns)
            n = buf.getvalue().count('\n    why:')
            assert rc == 0 and 6 <= n <= 8, 'moodboard %r gave %d' % (b, n)
        import io, contextlib
        byname = {o['name']: o for o in rows}

        def board_rows(d):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                cmd_moodboard(argparse.Namespace(direction=d, limit=8))
            names = [l.strip().split(' | ')[0] for l in buf.getvalue().splitlines() if l.startswith('  ') and not l.startswith('    ')]
            return [byname[n] for n in names if n in byname]

        def frac(rs, pred):
            return sum(1 for o in rs if pred(o)) / max(1, len(rs))

        def dark(o):
            pal = o.get('palette') or []
            return (pal and sum(hexlum(c) for c in pal[:3]) / len(pal[:3]) < 0.3) or any(x in o['styles'] for x in ('dark-luxury', 'dark-tech'))
        r = board_rows('moody indie horror game studio')
        assert frac(r, dark) >= 0.6 and not any(o['name'] == 'Messenger' for o in r), 'moody board not dark: %s' % [o['name'] for o in r]
        r = board_rows('playful kids toy brand')
        assert frac(r, lambda o: bool({'playful', 'maximal-color', 'illustrative'} & set(o['styles']))) >= 0.6, 'playful board off'
        r = board_rows('warm cozy local cafe')
        assert frac(r, lambda o: bool({'organic', 'hand-drawn', 'illustrative'} & set(o['styles'])) or bool({'food-drink', 'local-business'} & set(o['industry']))) >= 0.6, 'warm board off'
        selftest_extra()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert cmd_designmd(argparse.Namespace(site=rows[0]['id'])) == 0
        assert '# DESIGN.md anchor' in buf.getvalue()
        print('selftest: ok (%d rows, %d boards, 3 mood cases, lint, designmd)' % (len(rows), len(boards)))
        return 0
    print('selftest: no database at %s' % DB)
    return 1


def main():
    p = argparse.ArgumentParser(prog='inspo.py', description='Web Atlas inspiration database')
    sp = p.add_subparsers(dest='cmd', required=True)
    s = sp.add_parser('search')
    s.add_argument('--style', action='append')
    s.add_argument('--industry', action='append')
    s.add_argument('--technique', action='append')
    s.add_argument('--year')
    s.add_argument('--award')
    s.add_argument('--studio')
    s.add_argument('-q')
    s.add_argument('--limit', type=int, default=15)
    s.add_argument('--alive', action='store_true', help='hide dead links')
    s.set_defaults(f=cmd_search)
    m = sp.add_parser('moodboard')
    m.add_argument('direction')
    m.add_argument('--limit', type=int, default=8)
    m.set_defaults(f=cmd_moodboard)
    sp.add_parser('stats').set_defaults(f=cmd_stats)
    sp.add_parser('check').set_defaults(f=cmd_check)
    d = sp.add_parser('designmd')
    d.add_argument('site')
    d.set_defaults(f=cmd_designmd)
    l = sp.add_parser('lint')
    l.add_argument('folder')
    l.add_argument('--strict', action='store_true', help='exit 1 when anything is found')
    l.set_defaults(f=cmd_lint)
    sp.add_parser('selftest').set_defaults(f=cmd_selftest)
    a = p.parse_args()
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.exit(a.f(a))


if __name__ == '__main__':
    main()
