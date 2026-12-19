"""Merge Awwwards + extra galleries + probes + hand notes into sites.jsonl."""
import json, os, re, urllib.parse
from collections import Counter

W = os.path.join(os.environ['TEMP'], 'atlas')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sites.jsonl')
S = os.path.dirname(os.path.abspath(__file__))
aw = json.load(open(os.path.join(W, 'aw_sites.json')))
ex = json.load(open(os.path.join(W, 'extra_all.json')))
pa = json.load(open(os.path.join(W, 'probe.json')))
px = json.load(open(os.path.join(W, 'probe_x.json')))
notes = {}
np_ = os.path.join(S, 'notes.json')
if os.path.exists(np_):
    notes = json.load(open(np_))
TODAY = '2026-12-19'

IND_AW = [  # priority order: specific first
    ('Luxury', 'luxury'), ('Food & Drink', 'food-drink'), ('Games & Entertainment', 'game'), ('Fashion', 'fashion'), ('Music & Sound', 'music'),
    ('Sports', 'sports'), ('Architecture', 'architecture'), ('Real Estate', 'real-estate'), ('Film & TV', 'film-tv'), ('Photography', 'photography'),
    ('Photo & Video', 'photography'), ('Art & Illustration', 'art-illustration'), ('Culture & Education', 'culture-education'),
    ('Social responsibility', 'nonprofit'), ('Events', 'event'), ('E-Commerce', 'ecommerce'), ('Design Agencies', 'agency'),
    ('Portfolio', 'portfolio'), ('Mobile & Apps', 'product-saas'), ('Startups', 'product-saas'), ('Technology', 'product-saas'),
    ('Hotel & Restaurant', 'travel-hospitality'), ('Restaurant & Hotel', 'travel-hospitality'), ('Magazine/Newspaper/Blog', 'editorial'),
    ('Business & Corporate', 'corporate'), ('Promotional', 'campaign'), ('Institutions', 'corporate')]
KW_IND = [(r'\b(car|automotive|vehicle|motor|ev charging|electric vehicle)\b', 'automotive'), (r'\b(health|clinic|medical|wellness|therapy|biotech|pharma)', 'health'),
          (r'\b(bank|fintech|finance|invest|insur|payments?)\b', 'finance'), (r'\b(skincare|beauty|cosmetic|perfume)', 'beauty'),
          (r'\b(hotel|resort|travel|tourism|restaurant|izakaya|cafe|caf\u00e9s?)\b', 'travel-hospitality'), (r'\b(hardware|robot|chip|device|semiconductor)', 'tech-hardware'),
          (r'\b(bakery|bread|pastry|coffee|wine|spirits|vodka|whisky|chocolate|brewery|sauce|honey)', 'food-drink'), (r'\b(kids|children|toy)\b', 'kids')]
STYLE_AW = {'Minimal': 'light-minimal', 'Colorful': 'maximal-color', 'Typography': 'type-led', 'Experimental': 'experimental', 'Storytelling': 'scrollytelling',
            'Retro': 'retro', 'Illustration': 'illustrative', 'Photographic': 'photo-led', 'Big Background Images': 'photo-led', 'Video': 'video-led',
            'Gallery': 'gallery-grid', 'Horizontal Layout': 'horizontal-scroll', 'Graphic design': 'type-led'}
TECH_AW = {'GSAP': 'gsap', 'WebGL': 'webgl', 'Three.js': 'three', 'Webflow': 'webflow', 'Nuxt.js': 'nuxt', 'Next.js': 'nextjs', 'React': 'react', 'Vue.js': 'vue',
           'Wordpress': 'wordpress', 'Shopify': 'shopify', 'Sanity': 'sanity', 'Contentful': 'contentful', 'Prismic': 'prismic', 'Framer': 'framer',
           'Parallax': 'parallax', 'Infinite Scroll': 'infinite-scroll', 'Microinteractions': 'microinteractions', 'Transitions': 'page-transitions',
           'Unusual Navigation': 'unusual-nav', 'Horizontal Layout': 'horizontal-scroll', 'Sound-Audio': 'sound', 'Barba.js': 'barba',
           'Locomotive Scroll': 'locomotive-scroll', 'Pixi.js': 'pixi', 'GLSL': 'shaders', 'Lottie': 'lottie', 'Rive': 'rive', 'Spline': 'spline',
           'Svelte': 'svelte', 'Astro': 'astro', 'Highway.js': 'page-transitions'}
SIG_T = {'gsap': 'gsap', 'scrolltrigger': 'scrolltrigger', 'lenis': 'lenis', 'locomotive-scroll': 'locomotive-scroll', 'three': 'three', 'barba': 'barba',
         'swup': 'swup', 'pixi': 'pixi', 'lottie': 'lottie', 'rive': 'rive', 'spline': 'spline', 'webgl': 'webgl', 'webflow': 'webflow', 'nextjs': 'nextjs',
         'nuxt': 'nuxt', 'astro': 'astro', 'shopify': 'shopify', 'wordpress': 'wordpress', 'sanity': 'sanity', 'contentful': 'contentful', 'prismic': 'prismic',
         'svelte': 'svelte', 'custom-cursor': 'custom-cursor', 'variable-fonts': 'variable-fonts', 'view-transitions': 'view-transitions',
         'scroll-driven-css': 'scroll-driven-css', 'svg-morph': 'svg-morph', 'marquee': 'marquee', 'framer-motion': 'framer', 'squarespace': None, 'wix': None}
SERIF = re.compile(r'(playfair|cormorant|garamond|didot|bodoni|canela|sectra|tiempos|ivar|newsreader|instrument serif|freight|lora|merriweather|fraunces|gt super|reckless|signifier|ogg|editorial new|pp editorial|serif)', re.I)
MONO = re.compile(r'(mono|courier|jetbrains|plex mono|space mono|geist mono|fira code)', re.I)
SWISS = re.compile(r'(helvetica|neue haas|akzidenz|suisse|grotesk|grotesque|neue montreal|inter\b|aktiv|haas)', re.I)
DESC_STYLE = [(r'brutal', 'brutalist'), (r'\bbento\b', 'bento'), (r'retro|vintage|nostalg|90s|80s', 'retro'), (r'y2k', 'y2k'), (r'organic|natural|handcraft|artisan', 'organic'),
              (r'kinetic|typograph', 'kinetic-type'), (r'immersive|3d|webgl', 'webgl-immersive'), (r'playful|fun\b|whimsic|quirk', 'playful'),
              (r'luxur|elegan|prestig|refined', 'dark-luxury'), (r'pixel', 'pixel'), (r'collage', 'collage'), (r'glass', 'glass'), (r'gradient', 'gradient-mesh'),
              (r'hand.?drawn|sketch', 'hand-drawn'), (r'split.?screen', 'split-screen'), (r'futur|sci-?fi|cyber', 'retro-futurism'), (r'swiss|grid', 'swiss-grid')]


def lum(h):
    h = h.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255


def color_name(h):
    h = h.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    mx, mn = max(r, g, b), min(r, g, b)
    v, d = mx, mx - mn
    if v < 0.16:
        return 'near-black'
    if d < 0.08:
        return 'off-white' if v > 0.88 else ('light-grey' if v > 0.65 else ('grey' if v > 0.35 else 'charcoal'))
    import colorsys
    hh, ss, vv = colorsys.rgb_to_hsv(r, g, b)
    hd = hh * 360
    names = [(15, 'red'), (40, 'orange'), (65, 'yellow'), (80, 'lime'), (160, 'green'), (200, 'teal'), (255, 'blue'), (290, 'violet'), (335, 'pink'), (361, 'red')]
    n = next(nm for lim, nm in names if hd < lim)
    if ss < 0.35 and vv > 0.8:
        n = 'pastel ' + n
    elif vv < 0.45:
        n = 'deep ' + n
    elif ss > 0.8 and vv > 0.85 and n in ('lime', 'yellow', 'orange', 'pink'):
        n = 'acid ' + n
    return n


def palette_note(cols):
    if not cols:
        return ''
    names = []
    for c in cols[:4]:
        n = color_name(c)
        if n not in names:
            names.append(n)
    avg = sum(lum(c) for c in cols[:3]) / len(cols[:3])
    hd = any(lum(c) < 0.2 for c in cols[:3]); hl = any(lum(c) > 0.8 for c in cols[:3])
    mode = 'light/dark contrast' if hd and hl else ('dark base' if avg < 0.35 else ('light base' if avg > 0.6 else 'mid-tone mix'))
    return '%s; %s' % (mode, ', '.join(names))


def dom(u):
    h = urllib.parse.urlparse(u).netloc.lower()
    return h[4:] if h.startswith('www.') else h


def sid(name, url):
    s = re.sub(r'[^a-z0-9]+', '-', dom(url).split('.')[0] + '-' + name.lower()).strip('-')
    return s[:48]


def uniq(l):
    r = []
    for x in l:
        if x and x not in r:
            r.append(x)
    return r


def stack_of(sig, tags, gen):
    parts = []
    for k, v in (('nextjs', 'Next.js'), ('nuxt', 'Nuxt'), ('astro', 'Astro'), ('webflow', 'Webflow'), ('wordpress', 'WordPress'), ('shopify', 'Shopify'), ('svelte', 'Svelte'),
                 ('squarespace', 'Squarespace'), ('wix', 'Wix')):
        if k in sig:
            parts.append(v)
    for t in tags:
        if t in ('React', 'Vue.js', 'Framer') and t not in parts:
            parts.append(t)
    for k, v in (('three', 'three.js'), ('gsap', 'GSAP'), ('lenis', 'Lenis'), ('locomotive-scroll', 'Locomotive Scroll'), ('barba', 'Barba'), ('pixi', 'PixiJS'), ('sanity', 'Sanity'),
                 ('contentful', 'Contentful'), ('prismic', 'Prismic')):
        if k in sig:
            parts.append(v)
    return ' + '.join(uniq(parts)[:5])


rows = []
doms = set()
SKIP_TAGS = {'Web & Interactive', 'Other', 'Responsive Design', 'Responsive', 'HTML5', 'Javascript', 'CSS', 'jQuery'}


def aw_entry(o):
    p = pa.get(o['url'], {})
    alive = 'yes' if p.get('alive') and p.get('status', 0) < 400 else ('blocked' if p.get('alive') else 'no')
    tags = o['tags']
    ind = []
    for t, v in IND_AW:
        if t in tags:
            ind.append(v)
    txt = (o['name'] + ' ' + o['desc']).lower()
    for rx, v in KW_IND:
        if re.search(rx, txt) and v not in ind:
            ind.append(v)
    if not ind:
        ind = ['other']
    cols = o['colors']
    sty = [STYLE_AW[t] for t in tags if t in STYLE_AW]
    fonts = p.get('fonts', [])
    fj = ' '.join(fonts)
    if cols:
        if lum(cols[0]) < 0.28 and (len(cols) < 2 or lum(cols[1]) < 0.5):
            sty.append('dark-tech' if any(i in ind for i in ('product-saas', 'tech-hardware', 'finance')) else 'dark-luxury' if any(i in ind for i in ('luxury', 'fashion', 'film-tv')) else 'dark-tech')
        if len(cols) <= 2 and ('Minimal' in tags or 'Clean' in tags) and 'maximal-color' not in sty:
            sty.append('minimal-mono')
        if len(cols) >= 5 and 'maximal-color' not in sty:
            sty.append('maximal-color')
    if SERIF.search(fj):
        sty.append('editorial-serif')
    if MONO.search(fj):
        sty.append('type-led')
    if SWISS.search(fj) and 'light-minimal' in sty:
        sty.append('swiss-grid')
    if 'Illustration' in tags and re.search(r'hand|draw|sketch|doodle|paint|craft|crayon|ink', txt) and 'hand-drawn' not in sty:
        sty.append('hand-drawn')
    for rx, v in DESC_STYLE:
        if re.search(rx, txt) and v not in sty:
            sty.append(v)
    if any(t in tags for t in ('3D', 'WebGL', 'Three.js')) and ('3D' in tags):
        sty.append('webgl-immersive')
        if 'E-Commerce' in tags or re.search(r'product|bottle|sneaker|watch|device', txt):
            sty.append('3d-product')
    if 'Typography' in tags and ('Animation' in tags):
        sty.append('kinetic-type')
    dark_base = bool(cols) and lum(cols[0]) < 0.3
    if 'Colorful' in tags and ('Illustration' in tags or set(ind) & {'game', 'food-drink', 'kids', 'event', 'music'}):
        sty.append('playful')
    if set(ind) & {'food-drink', 'health', 'beauty'} and not dark_base:
        sty.append('organic')
    if set(ind) & {'food-drink'} or 'Hotel & Restaurant' in tags or 'Restaurant & Hotel' in tags:
        ind.append('local-business')
    sty = uniq(sty)[:5] or ['light-minimal']
    tech = [TECH_AW[t] for t in tags if t in TECH_AW]
    sig = p.get('sig', [])
    tech += [SIG_T[s] for s in sig if SIG_T.get(s)]
    tech = uniq(tech)
    if 'WebGL' in tags and 'webgl' not in tech:
        tech.append('webgl')
    if any(t in tech for t in ('three',)) and 'webgl' not in tech:
        tech.append('webgl')
    aws = []
    src = 'https://www.awwwards.com/sites/' + o['slug']
    for a in o['awards']:
        label = {'SOTD': 'SOTD', 'SOTM': 'SOTM', 'SOTY': 'SOTY', 'DEV': 'DEV', 'HM': 'HM', 'NOM': 'NOM'}.get(a, a)
        aws.append({'name': label, 'src': src})
    year = int(o['year']) if o['year'] else 0
    if not year:
        return None
    studio = o['studio'] if o['studio'] and '#' not in o['studio'] and '>' not in o['studio'] else ''
    pn = palette_note(cols)
    why = notes.get(o['slug']) or ''
    return dict(id=sid(o['name'], o['url']), url=p.get('final') if p.get('alive') and p.get('final', '').startswith('http') and dom(p['final']) == dom(o['url']) else o['url'], name=o['name'], studio=studio,
                year=year, date=o['date'], awards=aws, industry=uniq(ind)[:3], styles=sty, techniques=tech[:9], palette=cols[:5], palette_note=pn, type=fonts[:4],
                stack=stack_of(sig, tags, p.get('gen', '')), score=o['score'], why=why, source=src, alive=alive, checked=TODAY, _tags=tags, _desc=o['desc'])


cands = []
for o in aw:
    e = aw_entry(o)
    if not e:
        continue
    a = set(o['awards'])
    big = a & {'SOTY', 'SOTM', 'DEV'}
    if big:
        pri = 100 + (30 if 'SOTY' in a else 0) + (20 if 'SOTM' in a else 0) + (10 if 'DEV' in a else 0) + (e['year'] - 2000)
    elif e['year'] >= 2024 and 'SOTD' in a:
        pri = 60 + (e['year'] - 2024) * 5 + float(o['score'] or 0)
    elif e['year'] >= 2024:
        pri = 20 + float(o['score'] or 0) if o['score'] else 20
    else:
        pri = 0
    if pri <= 0:
        continue
    if e['alive'] == 'no' and not big:
        continue
    e['_pri'] = pri
    cands.append(e)
cands.sort(key=lambda e: -e['_pri'])

MAXAW = int(os.environ.get('MAXAW', '520'))
sel = []
indcount = Counter()
for e in cands:
    if dom(e['url']) in doms:
        continue
    # keep breadth: cap very common industries after enough
    if len(sel) >= MAXAW and not (set(e['industry']) & {'food-drink', 'game', 'local-business', 'luxury', 'kids', 'health', 'beauty', 'automotive', 'travel-hospitality', 'finance', 'real-estate', 'sports', 'nonprofit', 'music'} and indcount[e['industry'][0]] < 90):
        continue
    doms.add(dom(e['url']))
    indcount[e['industry'][0]] += 1
    sel.append(e)

# extras
IND_X = [('food', 'food-drink'), ('real estate', 'real-estate'), ('wellbeing', 'health'), ('entertainment', 'film-tv'), ('services', 'corporate'), ('community', 'nonprofit'), ('restaurant', 'travel-hospitality'), ('hotel', 'travel-hospitality'), ('travel', 'travel-hospitality'), ('architecture', 'architecture'), ('real-estate', 'real-estate'),
         ('photograph', 'photography'), ('fashion', 'fashion'), ('e-commerce', 'ecommerce'), ('ecommerce', 'ecommerce'), ('shop', 'ecommerce'), ('health', 'health'), ('finance', 'finance'),
         ('sport', 'sports'), ('automotive', 'automotive'), ('event', 'event'), ('education', 'culture-education'), ('museum', 'culture-education'), ('gallery', 'art-illustration'),
         ('illustration', 'art-illustration'), ('craft', 'art-illustration'), ('art', 'art-illustration'), ('beauty', 'beauty'), ('music', 'music'), ('agency', 'agency'), ('production-studio', 'agency'), ('branding', 'agency'), ('advertising', 'campaign'),
         ('saas', 'product-saas'), ('software', 'product-saas'), ('application', 'product-saas'), ('startup', 'product-saas'), ('ai', 'product-saas'), ('app', 'product-saas'),
         ('tools', 'product-saas'), ('product', 'product-saas'), ('programming', 'product-saas'), ('portfolio', 'portfolio'), ('personal', 'portfolio'), ('writer', 'editorial'),
         ('type-foundry', 'editorial'), ('publish', 'editorial'), ('magazine', 'editorial'), ('game', 'game'), ('film', 'film-tv'), ('video', 'film-tv'), ('non-profit', 'nonprofit'),
         ('charity', 'nonprofit'), ('science', 'culture-education'), ('workshop', 'culture-education')]
STY_X = {'illustrated': 'illustrative', 'colorful': 'maximal-color', 'flat design': 'light-minimal', 'brutalist': 'brutalist', 'typographic': 'type-led', 'dark': 'dark-tech', 'light': 'light-minimal', 'monotone': 'minimal-mono', 'minimal': 'light-minimal',
         'retro': 'retro', 'colourful': 'maximal-color', 'illustrative': 'illustrative', 'photographic': 'photo-led', 'grid': 'swiss-grid', 'print': 'editorial-serif',
         'interactive': 'experimental', 'non-standard-layout': 'experimental', 'non-standard-navigation': 'experimental', 'scrolling-behaviour': 'scrollytelling',
         'fullscreen': 'photo-led'}
SRC_NAME = {'brutalistwebsites': 'Brutalist Websites', 'cssda': 'CSS Design Awards', 'minimal.gallery': 'Minimal Gallery', 'httpster': 'Httpster', 'onepagelove': 'One Page Love', 'hoverstat.es': 'Hoverstat.es', 'land-book': 'Land-book'}
nx = 0
nb = 0
for o in ex:
    p = px.get(o['url'], {})
    if not p.get('alive'):
        continue
    if o['src'] == 'brutalistwebsites':
        if nb >= 60:
            continue
        nb += 1
    d = dom(o['url'])
    if d in doms or 'ref=' in o['url']:
        continue
    tg = [t.lower() for t in o['tags']]
    ind = []
    for t in tg + [o['name'].lower()]:
        for k, v in IND_X:
            if k in t and v not in ind:
                ind.append(v)
    if not ind:
        ind = ['other']
    sty = uniq([v for k, v in STY_X.items() if any(k in t for t in tg)])
    fj = ' '.join(p.get('fonts', []))
    if SERIF.search(fj):
        sty.append('editorial-serif')
    if MONO.search(fj):
        sty.append('type-led')
    if 'illustrative' in sty and re.search(r'hand|draw|sketch|doodle|paint|craft|paper|collage|crayon|ink', ' '.join(tg) + ' ' + o['name'].lower()):
        sty.append('hand-drawn')
    sig = p.get('sig', [])
    if not sty:
        if 'three' in sig or 'webgl' in sig:
            sty = ['webgl-immersive']
        elif o['src'] == 'httpster':
            sty = ['type-led']
        elif o['src'] == 'hoverstat.es':
            sty = ['experimental']
        elif o['src'] == 'land-book':
            sty = ['light-minimal']
        else:
            sty = ['light-minimal']
    sty = uniq(sty)[:4]
    if 'food-drink' in ind and 'local-business' not in ind:
        ind.append('local-business')
    tech = uniq([SIG_T[s] for s in sig if SIG_T.get(s)])[:9]
    yr = int(o['date'][:4]) if o.get('date') else 2026
    why = ''
    alive = 'yes' if p.get('status', 0) < 400 else 'blocked'
    sel.append(dict(id=sid(o['name'], o['url']), url=p.get('final') if dom(p.get('final', 'x://')) == d else o['url'], name=o['name'], studio='', year=yr, date=o.get('date', ''), awards=[{'name': 'WOTD' if o['src'] == 'cssda' else 'FEATURED', 'src': o['srcurl']}],
                    industry=ind[:3], styles=sty, techniques=tech, palette=[], palette_note='', type=p.get('fonts', [])[:4], stack=stack_of(sig, [], p.get('gen', '')), score='', why='', source=o['srcurl'],
                    alive=alive, checked=TODAY, _tags=tg, _desc='', _src=SRC_NAME.get(o['src'], o['src'])))
    doms.add(d)
    nx += 1
print('aw selected', len(sel) - nx, 'extras', nx)
json.dump(sel, open(os.path.join(W, 'merged.json'), 'w'), indent=0)
print(Counter(e['industry'][0] for e in sel).most_common())
