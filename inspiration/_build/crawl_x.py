"""Crawl non-Awwwards galleries into extra.json: minimal.gallery, httpster, onepagelove, land-book, hoverstat.es."""
import re, os, json, html, time
import urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

W = os.path.join(os.environ['TEMP'], 'atlas')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}


def g(u, t=25):
    for i in range(2):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t).read().decode('utf8', 'ignore')
        except Exception:
            time.sleep(1)
    return ''


def ext(t, skip):
    for m in re.finditer(r'href="(https?://[^"]+)"', t):
        u = m.group(1)
        h = urllib.parse.urlparse(u).netloc.lower()
        if any(s in h for s in skip):
            continue
        return u
    return ''


def strip(u):
    u = re.sub(r'[?&]ref=[^&]*', '', u)
    u = re.sub(r'[?&]utm_[^&]*', '', u)
    return u.rstrip('?&')


SOCIAL = ('x.com', 'twitter', 'pinterest', 'instagram', 'bsky', 'linkedin', 'gmpg.org', 'facebook', 'youtube', 'w.org', 'wordpress', 'cloudflare', 'google', 'rocketcdn', 'tiktok', 'webflow.com', 'framer', 'readymag', 'gstatic', 'wp.com')
out = []

# minimal.gallery
mg = []
for p in range(1, 5):
    try:
        mg += json.loads(g('https://minimal.gallery/wp-json/wp/v2/posts?per_page=100&page=%d' % p))
    except Exception:
        break


def mrow(p):
    page = g(p['link'])
    u = ''
    for m in re.finditer(r'href="(https?://[^"]+ref=minimal\.gallery[^"]*)"', page):
        u = strip(html.unescape(m.group(1)))
        break
    tags = [c[4:] for c in p['class_list'] if c.startswith('tag-')]
    return dict(src='minimal.gallery', srcurl=p['link'], name=html.unescape(p['title']['rendered']), url=u, date=p['date'][:7], tags=tags)


with ThreadPoolExecutor(12) as ex:
    out += [r for r in ex.map(mrow, mg) if r['url']]
print('minimal', len(out))

# httpster
hs = json.loads(g('https://httpster.net/websites.json'))['websites'][:160]


def hrow(w):
    page = g('https://httpster.net' + w['url'])
    m = re.search(r'href="(https?://[^"]+ref=httpster\.net[^"]*)"', page)
    if not m:
        return None
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', page))
    d = re.search(r'Published (\d+) (\w+) (\d{4})', txt)
    mon = 'January February March April May June July August September October November December'.split()
    date = '%s-%02d' % (d.group(3), mon.index(d.group(2)) + 1) if d and d.group(2) in mon else ''
    st = re.search(r'Style\s+(.*?)\s+Type\s+(.*?)\s+(Credits|Prev)', txt)
    return dict(src='httpster', srcurl='https://httpster.net' + w['url'], name=w['title'], url=strip(html.unescape(m.group(1))), date=date,
                tags=[x.strip().lower() for x in re.split(r'\s{2,}|,', (st.group(1) + ' ' + st.group(2))) if x.strip()] if st else [])


with ThreadPoolExecutor(12) as ex:
    n0 = len(out)
    out += [r for r in ex.map(hrow, hs) if r]
print('httpster', len(out) - n0)

# onepagelove
t = g('https://onepagelove.com/')
slugs = [s for s in dict.fromkeys(re.findall(r'href="https://onepagelove\.com/([a-z0-9-]+)"', t)) if s not in ('genre', 'feed', 'templates', 'inspiration', 'about', 'advertise', 'submit', 'tag', 'blog')]


def orow(s):
    page = g('https://onepagelove.com/' + s)
    m = re.search(r'href="(https?://[^"]+ref=onepagelove[^"]*)"', page)
    if not m:
        return None
    tt = re.search(r'<title>(.*?)[|\u2013\-]', page)
    tags = re.findall(r'onepagelove\.com/(?:tag|genre|style)/([a-z0-9-]+)', page)
    return dict(src='onepagelove', srcurl='https://onepagelove.com/' + s, name=html.unescape(tt.group(1)).strip() if tt else s, url=strip(html.unescape(m.group(1))), date='', tags=list(dict.fromkeys(tags))[:8])


with ThreadPoolExecutor(12) as ex:
    n0 = len(out)
    out += [r for r in ex.map(orow, slugs) if r]
print('opl', len(out) - n0)

# hoverstat.es
rss = g('https://www.hoverstat.es/rss.xml')
n0 = len(out)
for it in re.findall(r'<item>(.*?)</item>', rss, re.S):
    ti = re.search(r'<title><!\[CDATA\[(.*?)\]\]>', it)
    ln = re.search(r'<link>(.*?)</link>', it)
    if ti and ln:
        page = g(ln.group(1))
        u = ext(page.split('<main')[-1] if '<main' in page else page, SOCIAL + ('hoverstat',))
        if u:
            out.append(dict(src='hoverstat.es', srcurl=ln.group(1), name=html.unescape(ti.group(1)), url=strip(u), date='', tags=[]))
print('hover', len(out) - n0)

# land-book
t = g('https://land-book.com/')
ids = list(dict.fromkeys(re.findall(r'href="(/websites/[0-9]+-[^"#]+)"', t)))


def lrow(p):
    page = g('https://land-book.com' + p)
    m = re.search(r'href="(https?://[^"]+(?:ref=land-book|utm_source=land-book|ref=landbook)[^"]*)"', page)
    if not m:
        return None
    ti = re.search(r'<title>(.*?)</title>', page, re.S)
    return dict(src='land-book', srcurl='https://land-book.com' + p, name=html.unescape(ti.group(1)).split('|')[0].split(' - ')[0].strip() if ti else p, url=strip(html.unescape(m.group(1))), date='', tags=[])


with ThreadPoolExecutor(12) as ex:
    n0 = len(out)
    out += [r for r in ex.map(lrow, ids) if r]
print('landbook', len(out) - n0)
seen = set()
res = []
for r in out:
    k = urllib.parse.urlparse(r['url']).netloc.lower().replace('www.', '')
    if k in seen:
        continue
    seen.add(k)
    res.append(r)
json.dump(res, open(os.path.join(W, 'extra.json'), 'w'), indent=1)
print('total', len(res))
