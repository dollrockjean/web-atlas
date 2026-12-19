"""Capture key frames desktop + mobile, console errors, reduced motion, keyboard focus.
Usage: python scripts/shots.py [url] [outdir]"""
import sys, json, os
from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:4173/'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'shots'
os.makedirs(OUT, exist_ok=True)
report = {'errors': [], 'failed': []}

def frames(page, tag):
    # y positions: hero, each station lock centre, between 1 and 2, boathouse, letter, footer
    ys = page.evaluate("""() => {
      const st=[...document.querySelectorAll('.station')]; const vh=innerHeight;
      const mid=s=>s.offsetTop+(s.offsetHeight-vh)/2;
      return {hero:0, s1:mid(st[0]), gap12:(mid(st[0])+mid(st[1]))/2, s2:mid(st[1]), s3:mid(st[2]),
              boat:document.getElementById('boathouse').offsetTop, letter:document.getElementById('letter').offsetTop,
              end:document.body.scrollHeight-vh}}""")
    for name, y in ys.items():
        page.evaluate(f"window.scrollTo(0,{y}); window.dispatchEvent(new Event('scroll'))")
        page.evaluate("() => window.__lenis && window.__lenis.scrollTo(%d,{immediate:true})" % y)
        page.wait_for_timeout(900)
        page.screenshot(path=f'{OUT}/{tag}-{name}.png')

with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge', headless=True)
    for tag, vp, mob in [('desktop', {'width': 1440, 'height': 900}, False), ('mobile', {'width': 390, 'height': 844}, True)]:
        ctx = b.new_context(viewport=vp, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
        page = ctx.new_page()
        page.on('console', lambda m: m.type == 'error' and report['errors'].append(m.text))
        page.on('pageerror', lambda e: report['errors'].append(str(e)))
        page.on('requestfailed', lambda r: report['failed'].append(r.url))
        page.goto(URL, wait_until='networkidle'); page.wait_for_timeout(1500)
        frames(page, tag)
        ctx.close()
    # reduced motion
    ctx = b.new_context(viewport={'width': 1440, 'height': 900}, reduced_motion='reduce')
    page = ctx.new_page(); page.goto(URL, wait_until='networkidle'); page.wait_for_timeout(800)
    page.evaluate("document.getElementById('salt-choir').scrollIntoView()"); page.wait_for_timeout(500)
    page.screenshot(path=f'{OUT}/reduced-s1.png')
    report['reduced_static_hidden'] = page.evaluate("getComputedStyle(document.querySelector('.static')).display") == 'none'
    # keyboard: tab order
    page.goto(URL, wait_until='networkidle'); page.wait_for_timeout(500)
    order = []
    for i in range(16):
        page.keyboard.press('Tab')
        order.append(page.evaluate("(()=>{const e=document.activeElement;return (e.tagName+' '+(e.textContent||e.getAttribute('aria-label')||'').trim()).slice(0,40)})()"))
        if i == 1: page.screenshot(path=f'{OUT}/focus.png')
    report['tab_order'] = order
    # 404 and credits render
    for path in ['credits.html', '404.html']:
        page.goto(URL + path, wait_until='networkidle'); page.wait_for_timeout(300)
        page.screenshot(path=f'{OUT}/page-{path.split(".")[0]}.png')
    b.close()
print(json.dumps(report, indent=1))
