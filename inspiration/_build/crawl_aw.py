"""Crawl Awwwards listings + site pages into a cache dir. Stdlib only."""
import re, os, sys, json, time, html, hashlib
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

W = os.path.join(os.environ['TEMP'], 'atlas')
C = os.path.join(W, 'cache')
os.makedirs(C, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'


def get(url, timeout=25):
    p = os.path.join(C, hashlib.md5(url.encode()).hexdigest() + '.html')
    if os.path.exists(p) and os.path.getsize(p) > 2000:
        return open(p, encoding='utf8', errors='ignore').read()
    for i in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=timeout)
            b = r.read().decode('utf8', 'ignore')
            open(p, 'w', encoding='utf8').write(b)
            return b
        except Exception as e:
            time.sleep(1.5)
    return ''


def slugs(t):
    seen = []
    for m in re.finditer(r'href="/sites/([a-z0-9][a-z0-9_-]*)"', t):
        if m.group(1) not in seen:
            seen.append(m.group(1))
    return seen


LISTS = {
    'soty': 'https://www.awwwards.com/websites/sites_of_the_year/',
    'sotm': 'https://www.awwwards.com/websites/sites_of_the_month/',
    'dev': 'https://www.awwwards.com/websites/developer/',
    'sotd': 'https://www.awwwards.com/websites/sites_of_the_day/',
    'hm': 'https://www.awwwards.com/websites/honorable_mention/',
}
CATS = 'food-drink games-entertainment hotel-restaurant e-commerce startups technology luxury fashion music-sound sports real-estate social-responsibility events culture-education mobile-apps ui-design magazine-newspaper-blog photography architecture retro typography film-tv app-style single-page horizontal-layout 404-pages footer-design minimal'.split()
for c in CATS:
    LISTS['cat:' + c] = 'https://www.awwwards.com/websites/%s/' % c
PAGES = {'soty': 2, 'sotm': 8, 'dev': 3, 'sotd': 30, 'hm': 3}
for c in CATS:
    PAGES['cat:' + c] = 3


def main():
    out = {}
    jobs = []
    for k, u in LISTS.items():
        for p in range(1, PAGES[k] + 1):
            jobs.append((k, u if p == 1 else u + '?page=%d' % p))
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(lambda j: (j[0], slugs(get(j[1]))), jobs))
    for k, s in res:
        out.setdefault(k, [])
        for x in s:
            if x not in out[k]:
                out[k].append(x)
    json.dump(out, open(os.path.join(W, 'aw_lists.json'), 'w'), indent=1)
    allslugs = []
    for k in out:
        for x in out[k]:
            if x not in allslugs:
                allslugs.append(x)
    print({k: len(v) for k, v in out.items()}, 'unique', len(allslugs))
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda s: get('https://www.awwwards.com/sites/' + s), allslugs))
    print('done')


main()
