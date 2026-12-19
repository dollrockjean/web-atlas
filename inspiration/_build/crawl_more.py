"""Gap-filling crawl: more Awwwards category pages, Httpster deep pages (style/type labels), Minimal Gallery tag posts, One Page Love genres.
Writes extra_more.json (same schema as extra.json) and extends aw_lists.json. Work dir %TEMP%/atlas."""
import re, os, json, html, time, hashlib
import urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

W = os.path.join(os.environ['TEMP'], 'atlas')
C = os.path.join(W, 'cache')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}


def g(u, cache=True):
    p = os.path.join(C, hashlib.md5(u.encode()).hexdigest() + '.html')
    if cache and os.path.exists(p) and os.path.getsize(p) > 1500:
        return open(p, encoding='utf8', errors='ignore').read()
    for i in range(2):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).read().decode('utf8', 'ignore')
            if cache:
                open(p, 'w', encoding='utf8').write(b)
            return b
        except Exception:
            time.sleep(1)
    return ''


def strip(u):
    u = re.sub(r'[?&]ref=[^&]*', '', u)
    u = re.sub(r'[?&]utm_[^&]*', '', u)
    return u.rstrip('?&')


# 1) Awwwards category pages
lists = json.load(open(os.path.join(W, 'aw_lists.json')))
CATS = 'health travel wellness medical illustration hotel-restaurant food-drink retro fashion luxury real-estate bakery coffee cafe restaurant hospitality hand-drawn art-illustration culture-education photography'.split()
jobs = []
for c in CATS:
    for p in range(1, 7):
        jobs.append((c, 'https://www.awwwards.com/websites/%s/' % c + ('?page=%d' % p if p > 1 else '')))


def aw(j):
    t = g(j[1])
    return j[0], list(dict.fromkeys(re.findall(r'href="/sites/([a-z0-9][a-z0-9_-]*)"', t)))


with ThreadPoolExecutor(8) as ex:
    for c, s in ex.map(aw, jobs):
        k = 'cat2:' + c
        lists.setdefault(k, [])
        for x in s:
            if x not in lists[k]:
                lists[k].append(x)
allsl = {x for v in lists.values() for x in v}
with ThreadPoolExecutor(8) as ex:
    list(ex.map(lambda s: g('https://www.awwwards.com/sites/' + s), allsl))
json.dump(lists, open(os.path.join(W, 'aw_lists.json'), 'w'), indent=1)
print('awwwards slugs', len(allsl))

out = []
# 2) Httpster deep
hs = json.loads(g('https://httpster.net/websites.json', cache=False))['websites']
MON = 'January February March April May June July August September October November December'.split()


def hrow(w):
    page = g('https://httpster.net' + w['url'])
    m = re.search(r'href="(https?://[^"]+ref=httpster\.net[^"]*)"', page)
    if not m:
        return None
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', page))
    d = re.search(r'Published (\d+) (\w+) (\d{4})', txt)
    date = '%s-%02d' % (d.group(3), MON.index(d.group(2)) + 1) if d and d.group(2) in MON else ''
    st = re.search(r'Style\s+(.*?)\s+Type\s+(.*?)\s+(Credits|Prev)', txt)
    tg = [x.strip().lower().replace(' ', '-') for x in re.split(r'\s{2,}|,', (st.group(1) + '  ' + st.group(2))) if x.strip()] if st else []
    return dict(src='httpster', srcurl='https://httpster.net' + w['url'], name=w['title'], url=strip(html.unescape(m.group(1))), date=date, tags=tg)


with ThreadPoolExecutor(14) as ex:
    out += [r for r in ex.map(hrow, hs[160:1500]) if r]
print('httpster', len(out))

# 3) Minimal Gallery tags
for tid, nm in ((83, 'food-drink'), (102, 'travel'), (53, 'healthcare'), (47, 'hotel-venue')):
    try:
        ps = json.loads(g('https://minimal.gallery/wp-json/wp/v2/posts?tags=%d&per_page=100' % tid, cache=False))
    except Exception:
        continue

    def mrow(p):
        page = g(p['link'])
        m = re.search(r'href="(https?://[^"]+ref=minimal\.gallery[^"]*)"', page)
        if not m:
            return None
        return dict(src='minimal.gallery', srcurl=p['link'], name=html.unescape(p['title']['rendered']), url=strip(html.unescape(m.group(1))), date=p['date'][:7],
                    tags=[c[4:] for c in p['class_list'] if c.startswith('tag-')])
    with ThreadPoolExecutor(10) as ex:
        out += [r for r in ex.map(mrow, ps) if r]
print('with minimal', len(out))

# 4) One Page Love genres
for gname in ('restaurant', 'food-drink', 'travel', 'healthcare', 'event'):
    t = g('https://onepagelove.com/genre/' + gname)
    slugs = [s for s in dict.fromkeys(re.findall(r'href="https://onepagelove\.com/([a-z0-9-]+)"', t)) if s not in ('genre', 'feed', 'templates', 'inspiration', 'about', 'advertise', 'submit', 'tag', 'blog')]

    def orow(s):
        page = g('https://onepagelove.com/' + s)
        m = re.search(r'href="(https?://[^"]+ref=onepagelove[^"]*)"', page)
        if not m:
            return None
        tt = re.search(r'<title>(.*?)[|\u2013\-]', page)
        return dict(src='onepagelove', srcurl='https://onepagelove.com/' + s, name=html.unescape(tt.group(1)).strip() if tt else s, url=strip(html.unescape(m.group(1))), date='', tags=[gname])
    with ThreadPoolExecutor(10) as ex:
        out += [r for r in ex.map(orow, slugs) if r]
print('with opl', len(out))
json.dump(out, open(os.path.join(W, 'extra_more.json'), 'w'), indent=1)
