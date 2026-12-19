import json, os, re, ssl, urllib.request
from concurrent.futures import ThreadPoolExecutor
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
rows = [json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sites.jsonl'), encoding='utf8')]
RX = re.compile(r'(class|id)=["\'][^"\']*(preload|pre-load|page-?loader|loading-?screen|loader|intro-?screen|splash)[^"\']*["\']', re.I)


def f(o):
    if o['alive'] == 'no':
        return o['id'], False
    try:
        h = urllib.request.urlopen(urllib.request.Request(o['url'], headers=UA), timeout=12, context=ctx).read(500000).decode('utf8', 'ignore')
        return o['id'], bool(RX.search(h))
    except Exception:
        return o['id'], False


with ThreadPoolExecutor(32) as ex:
    res = dict(ex.map(f, rows))
json.dump(res, open(os.path.join(os.environ['TEMP'], 'atlas', 'loaders.json'), 'w'))
print(sum(res.values()), len(res))
