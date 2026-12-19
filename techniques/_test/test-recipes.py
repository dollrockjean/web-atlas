"""Re-run every tested recipe in techniques/*.md.
Blocks fenced like ```js test=ID are grouped by ID (html -> body, css -> style, js -> module).
Optional hidden assertion: <!-- check test=ID: JS expression -->  (must be truthy after 1.5 s).
Usage: python test-recipes.py LAB_DIR [PORT] [only1.md only2.md ...]  (PORT default 5199; give each parallel run its own port)   (LAB_DIR = a folder with `npm i gsap lenis three ogl motion splitting @barba/core vite`)
Starts vite itself on :5199, opens each page in Playwright Firefox (WebGL2 works headless), fails on console error/pageerror."""
import re, sys, pathlib, subprocess, time, shutil, glob, os
lab = pathlib.Path(sys.argv[1]).resolve(); PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 5199; only = sys.argv[3:]; here = pathlib.Path(__file__).resolve().parent.parent
pages = lab/f'pages-{PORT}'; shutil.rmtree(pages, ignore_errors=True); pages.mkdir()
groups, checks = {}, {}
for md in sorted(here.glob('*.md')):
    if only and md.name not in only: continue
    t = md.read_text(encoding='utf-8')
    for m in re.finditer(r'```(\w+) test=([\w-]+)\n(.*?)```', t, re.S):
        groups.setdefault(m[2], {}).setdefault(m[1], []).append(m[3])
    for m in re.finditer(r'<!-- check test=([\w-]+): (.*?) -->', t):
        checks[m[1]] = m[2]
T = '<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>html,body{margin:0}</style><style>%s</style></head><body>%s<script type=module>%s</script></body></html>'
for k, g in groups.items():
    (pages/f'{k}.html').write_text(T % ('\n'.join(g.get('css', [])), '\n'.join(g.get('html', [])), '\n'.join(g.get('js', []))), encoding='utf-8')
(lab/f'vite.{PORT}.js').write_text('export default {server:{port:%d,strictPort:true}}' % PORT)
srv = subprocess.Popen(f'npx vite --config vite.{PORT}.js', cwd=lab, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(5)
from playwright.sync_api import sync_playwright
ff = (glob.glob(os.path.expanduser('~/AppData/Local/ms-playwright/firefox-*/firefox/firefox.exe')) or [None])[-1]
bad = 0
try:
    with sync_playwright() as p:
        b = p.firefox.launch(executable_path=ff) if ff else p.firefox.launch()
        for k in groups:
            pg = b.new_page(viewport={'width': 1280, 'height': 800}); errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(f'http://localhost:{PORT}/pages-{PORT}/{k}.html'); pg.wait_for_timeout(1500)
            ok = True
            if k in checks:
                try: ok = bool(pg.evaluate(checks[k]))
                except Exception as e: errs.append('check threw: ' + str(e)); ok = False
            status = 'PASS' if ok and not errs else 'FAIL'; bad += status == 'FAIL'
            print(status, k, errs[:2]); pg.close()
        b.close()
finally:
    subprocess.run(f'taskkill /F /T /PID {srv.pid}', shell=True, capture_output=True)
print('blocks tested:', len(groups), 'failed:', bad); sys.exit(bad > 0)
