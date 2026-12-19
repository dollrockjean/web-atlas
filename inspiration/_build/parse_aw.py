import re, os, json, html, hashlib
W = os.path.join(os.environ['TEMP'], 'atlas')
C = os.path.join(W, 'cache')
lists = json.load(open(os.path.join(W, 'aw_lists.json')))
badge = {}
for k, v in lists.items():
    for s in v:
        badge.setdefault(s, set()).add(k)

TECH = {'WebGL', 'GSAP', 'Webflow', 'Three.js', 'React', 'Next.js', 'Vue', 'Nuxt', 'Shopify', 'WordPress', 'Wordpress', 'Framer', 'Figma',
        'CSS Animations', 'Lottie', 'Barba.js', 'Svelte', 'Gatsby', 'Sanity', 'Contentful', 'Astro', 'Craft CMS', 'Statamic', 'Vite',
        'Locomotive Scroll', 'Lenis', 'p5.js', 'Pixi.js', 'Babylon.js', 'Spline', 'Rive', 'Blender', 'Cinema 4D', 'TypeScript', 'Node.js',
        'Tailwind', 'Stripe', 'Cloudflare', 'Netlify', 'Vercel', 'AWS', 'Sass', 'jQuery', 'WebGPU', 'Alpine.js', 'Strapi', 'Prismic',
        'Webpack', 'Anime.js', 'Matter.js', 'Phaser', 'A-Frame', 'Unity', 'Unreal Engine', 'Houdini', 'After Effects', 'Rive', 'Cargo'}
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def clean(t):
    t = re.sub(r'<script.*?</script>|<style.*?</style>|<svg.*?</svg>', '', t, flags=re.S)
    x = re.sub(r'<[^>]+>', '|', t)
    x = html.unescape(re.sub(r'\s+', ' ', x))
    return re.sub(r'(\| ?)+', '| ', x)


out = []
for s in sorted(badge):
    p = os.path.join(C, hashlib.md5(('https://www.awwwards.com/sites/' + s).encode()).hexdigest() + '.html')
    if not os.path.exists(p):
        continue
    raw = open(p, encoding='utf8', errors='ignore').read()
    m = re.search(r'class="toolbar-bts__item" href="(https?://[^"]+)" target="_blank"', raw)
    if not m:
        continue
    url = m.group(1)
    t = clean(raw)
    i = t.find(' by | ')
    # title, studio
    mt = re.search(r'\| ([^|]+) - Awwwards (SOTD|SOTM|SOTY|HM|Nominee|Honorable Mention)', t)
    name = mt.group(1).strip() if mt else s
    ms = re.search(r'\| ' + re.escape(name) + r'\| by \| ([^|]+)\|', t)
    studio = ms.group(1).strip() if ms else ''
    award = []
    for a, lab in (('Site of the Year', 'SOTY'), ('Site of the Month', 'SOTM'), ('Site of the Day', 'SOTD'), ('Developer Award', 'DEV'), ('Honorable Mention', 'HM')):
        pass
    md = re.search(r'Site of the Day - ([A-Z][a-z]{2}) (\d+), (\d{4})', t)
    sotd = '%s-%02d' % (md.group(3), MONTHS.index(md.group(1)) + 1) if md else ''
    year = md.group(3) if md else ''
    ms2 = re.search(r'\| (SOTD|SOTM|SOTY|HM) \| ([\d.]+)\| /10', t)
    score = ms2.group(2) if ms2 else ''
    cols = re.findall(r'HEX\| (#[0-9A-Fa-f]{6})', t)
    mtags = re.search(r'Technologies & Tools\|(.*?)\| Description\|', t)
    tags = [x.strip() for x in mtags.group(1).split('|') if x.strip()] if mtags else []
    md2 = re.search(r'Description\| (.*?)\| Inside look', t)
    desc = md2.group(1).strip() if md2 else ''
    b = badge[s]
    lab = mt.group(2) if mt else ''
    aw = []
    if 'soty' in b: aw.append('SOTY')
    if 'sotm' in b: aw.append('SOTM')
    if sotd or 'sotd' in b: aw.append('SOTD')
    if 'dev' in b: aw.append('DEV')
    if lab=='HM' and not aw: aw.append('HM')
    if lab=='Nominee' and not aw: aw.append('NOM')
    out.append(dict(slug=s, url=url, name=name, studio=studio, date=sotd, year=year, score=score, colors=cols[:6], tags=tags, desc=desc, awards=aw))
json.dump(out, open(os.path.join(W, 'aw_sites.json'), 'w'), indent=1)
from collections import Counter
print(len(out), Counter(o['year'] for o in out).most_common(), sum(1 for o in out if 'SOTM' in o['awards']), sum(1 for o in out if 'SOTY' in o['awards']))
tc = Counter(t for o in out for t in o['tags'])
print(tc.most_common(80))
