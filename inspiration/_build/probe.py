"""Probe live sites: alive?, fonts, stack hints. Input aw_sites.json (+extra.json). Output probe.json."""
import re, os, json, sys, time, ssl
import urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

W = os.path.join(os.environ['TEMP'], 'atlas')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

SIG = {
    'gsap': r'gsap|greensock', 'scrolltrigger': r'ScrollTrigger', 'lenis': r'lenis|@studio-freight', 'locomotive-scroll': r'locomotive',
    'three': r'three(\.module|\.min)?\.js|/three[@/.-]|THREE\.|@react-three|r3f', 'barba': r'barba', 'swup': r'swup',
    'pixi': r'pixi', 'babylon': r'babylon', 'webgpu': r'webgpu|navigator\.gpu', 'lottie': r'lottie', 'rive': r'rive\.app|rive-canvas|\.riv\b',
    'spline': r'spline\.design|splinetool', 'p5': r'p5(\.min)?\.js', 
    'splitting': r'splitting|SplitText|split-type',
    'framer-motion': r'framer-motion|framer\.com', 'webflow': r'webflow', 'nextjs': r'/_next/', 'nuxt': r'/_nuxt/', 'astro': r'astro-',
    'shopify': r'cdn\.shopify|myshopify', 'wordpress': r'wp-content', 'svelte': r'svelte', 'gatsby': r'___gatsby', 'sanity': r'cdn\.sanity\.io',
    'contentful': r'ctfassets', 'prismic': r'prismic', 'squarespace': r'squarespace', 'wix': r'wixstatic', 'cargo': r'cargocollective|cargo\.site',
    'webgl': r'getContext\(.(experimental-)?webgl', 'svg-morph': r'morphsvg|flubber|MorphSVG', 'marquee': r'marquee',
}
CSSSIG = {'custom-cursor': r'cursor\s*:\s*none', 'variable-fonts': r'font-variation-settings|font-weight\s*:\s*\d{3}\s+\d{3}',
          'view-transitions': r'::view-transition|@view-transition', 'scroll-driven-css': r'animation-timeline|scroll-timeline'}


def fetch(url, cap=700000, timeout=14):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,*/*;q=0.8', 'Accept-Language': 'en'})
    r = urllib.request.urlopen(req, timeout=timeout, context=ctx)
    b = r.read(cap)
    return r.status, r.geturl(), b.decode('utf8', 'ignore'), dict(r.headers)


def fonts_from(css):
    fam = []
    for m in re.finditer(r'@font-face\s*\{[^}]*?font-family\s*:\s*[\'"]?([^;\'"}]+)', css, re.I):
        f = m.group(1).strip()
        if f and f not in fam:
            fam.append(f)
    return fam


def probe(o):
    url = o['url']
    r = dict(url=url, alive=False, status=0, final=url, fonts=[], sig=[], title='', gen='')
    try:
        st, final, h, hd = fetch(url)
        r.update(alive=st < 400, status=st, final=final)
    except Exception as e:
        code = getattr(e, 'code', 0)
        r['status'] = code or 0
        r['err'] = str(e)[:80]
        if code in (401, 402, 403, 405, 406, 429, 999):
            r['alive'] = True  # blocks bots, exists
        return r
    mt = re.search(r'<title[^>]*>(.*?)</title>', h, re.S | re.I)
    r['title'] = re.sub(r'\s+', ' ', mt.group(1)).strip()[:90] if mt else ''
    mg = re.search(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']+)', h, re.I)
    r['gen'] = mg.group(1)[:40] if mg else ''
    blob = h
    cssblob = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', h, re.S | re.I))
    fams = fonts_from(h)
    for m in re.finditer(r'fonts\.googleapis\.com/css2?\?[^"\'>\s]*family=([^"\'&>\s]+)', h):
        for f in m.group(1).split('|'):
            n = urllib.parse.unquote(f.split(':')[0]).replace('+', ' ')
            if n and n not in fams:
                fams.append(n)
    if re.search(r'use\.typekit\.net|fonts\.adobe', h):
        fams.append('(adobe fonts)')
    # css + js sources
    base = r['final']
    css = re.findall(r'<link[^>]+href=["\']([^"\']+\.css[^"\']*)["\']', h, re.I)[:4]
    js = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', h, re.I)[:8]
    for u in css:
        try:
            _, _, c, _ = fetch(urllib.parse.urljoin(base, u), cap=300000, timeout=8)
            for f in fonts_from(c):
                if f not in fams:
                    fams.append(f)
            blob += c[:120000]
            cssblob += c[:300000]
        except Exception:
            pass
    for u in js[:5]:
        try:
            _, _, c, _ = fetch(urllib.parse.urljoin(base, u), cap=400000, timeout=8)
            blob += c
        except Exception:
            pass
    sig = [k for k, rx in SIG.items() if re.search(rx, blob, re.I)] + [k for k, rx in CSSSIG.items() if re.search(rx, cssblob, re.I)]
    sig = [s for s in sig if s not in ('view-transitions',) or True]
    junk = re.compile(r'^(fontawesome|font awesome|swiper|icon|material|dashicons|slick|glyphicons|bootstrap|wp-|\(adobe)', re.I)
    r['fonts'] = [f for f in fams if not junk.match(f) and 'icon' not in f.lower()][:5] + (['(adobe fonts)'] if '(adobe fonts)' in fams else [])
    r['sig'] = sig
    return r


def main():
    items = json.load(open(os.path.join(W, sys.argv[1])))
    outp = os.path.join(W, sys.argv[2])
    done = json.load(open(outp)) if os.path.exists(outp) else {}
    todo = [o for o in items if o['url'] not in done]
    t0 = time.time()
    with ThreadPoolExecutor(24) as ex:
        for r in ex.map(probe, todo):
            done[r['url']] = r
    json.dump(done, open(outp, 'w'), indent=0)
    print(len(done), 'alive', sum(1 for v in done.values() if v['alive']), round(time.time() - t0), 's')


main()
