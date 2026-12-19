"""Gap-filling crawl: more Awwwards category pages, Httpster deep pages (style/type labels), Minimal Gallery tag posts, One Page Love genres.
Writes extra_more2.json (same schema as extra.json) and extends aw_lists.json. Work dir %TEMP%/atlas."""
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
    out += [r for r in ex.map(hrow, hs[1500:]) if r]
print('httpster', len(out))

json.dump(out, open(os.path.join(W, 'extra_more2.json'), 'w'), indent=1)
