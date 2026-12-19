#!/usr/bin/env python3
"""Run every check for this repo: python tests/run_tests.py  (stdlib only, exit 0 = all pass)."""
import json, os, re, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PY = sys.executable
FAILS = []


def step(name, ok, detail=''):
    print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, (' - ' + detail) if detail and not ok else ''))
    if not ok:
        FAILS.append(name)


def run(*args):
    r = subprocess.run([PY, os.path.join(ROOT, 'tools', 'inspo.py')] + list(args), capture_output=True, text=True,
                       encoding='utf8', errors='replace', cwd=ROOT)
    return r.returncode, (r.stdout + r.stderr).strip()


# 1. the tool's own self test and data check
rc, out = run('selftest'); step('inspo.py selftest', rc == 0, out)
if rc == 0:
    print('     ' + out.splitlines()[-1])
rc, out = run('check'); step('inspo.py check (schema of every row)', rc == 0, out[-300:])
if rc == 0:
    print('     ' + out.splitlines()[-1])
rc, out = run('moodboard', 'local bakery'); step('moodboard runs', rc == 0 and 'why:' in out, out[-200:])
rc, out = run('designmd', 'igloo'); step('designmd runs', rc == 0 and '# DESIGN.md anchor' in out, out[-200:])
rc, out = run('lint', os.path.join(ROOT, 'techniques', 'starters')); step('lint runs on the starters', rc == 0 and 'finding(s)' in out, out[-200:])

# 2. skill file
sk = open(os.path.join(ROOT, 'SKILL.md'), encoding='utf8').read()
m = re.match(r'---\nname: ([\w-]+)\ndescription: (.+?)\n---\n', sk, re.S)
step('SKILL.md has name and description', bool(m) and m.group(1) == 'web-atlas' and len(m.group(2)) > 100)
step('AGENTS.md present', os.path.getsize(os.path.join(ROOT, 'AGENTS.md')) > 500)

# 3. every relative markdown link and backticked repo path in the top-level docs resolves
bad = []
for doc in ('README.md', 'SKILL.md', 'AGENTS.md', 'ATLAS.md', 'playbook.md', 'rubric.md', 'resources.md', 'CREDITS.md'):
    t = open(os.path.join(ROOT, doc), encoding='utf8').read()
    for p in re.findall(r'`((?:techniques|case-studies|inspiration|tools|tests|examples)/[\w./-]+?)`', t):
        if p.endswith(('/', '.')) or '*' in p:
            continue
        if not os.path.exists(os.path.join(ROOT, p)):
            bad.append('%s -> %s' % (doc, p))
step('doc paths resolve', not bad, '; '.join(bad[:5]))

# 4. data licence present and every site row parses
rows = [json.loads(l) for l in open(os.path.join(ROOT, 'inspiration', 'sites.jsonl'), encoding='utf8') if l.strip()]
step('sites.jsonl >= 2000 rows', len(rows) >= 2000, str(len(rows)))
step('DATA-LICENSE and LICENSE present', all(os.path.exists(os.path.join(ROOT, f)) for f in ('LICENSE', 'DATA-LICENSE.md', 'CREDITS.md')))

# 5. privacy scan (patterns are built from pieces so this file does not match itself)
parts = ['doll' + 'r', 'roc' + 'co', 'obsid' + 'ian', 'vau' + 'lt', 'C:/Us' + 'ers', 'C:\\\\Us' + 'ers', '~/.cla' + 'ude',
         '@gm' + 'ail', 'Hand' + 'offs', r'gh[pousr]_[A-Za-z0-9]{20,}', r'sk-[A-Za-z0-9]{20,}', r'AKIA[0-9A-Z]{16}',
         r'AIza[0-9A-Za-z_-]{30,}', r'xox[bap]-[A-Za-z0-9-]{10,}']
rx = re.compile('|'.join(p if p.startswith(('gh', 'sk-', 'AKIA', 'AIza', 'xox')) else re.escape(p) for p in parts), re.I)
# a real, public award site has "obsidian" in its name; that row is allowed
ALLOW = re.compile(r'obsidianassembly|The Obsidian Assembly|the-obsidian-assembly', re.I)
hits = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in ('.git', 'node_modules', '__pycache__')]
    for f in fn:
        p = os.path.join(dp, f)
        if f.endswith(('.png', '.jpg', '.jpeg', '.webp', '.woff2', '.woff', '.ico', '.gif')) or os.path.abspath(p) == os.path.abspath(__file__):
            continue
        try:
            for n, ln in enumerate(open(p, encoding='utf8'), 1):
                for mm in rx.finditer(ln):
                    if ALLOW.search(ln) and mm.group(0).lower() == 'obsidian':
                        continue
                    hits.append('%s:%d %s' % (os.path.relpath(p, ROOT), n, mm.group(0)))
        except (UnicodeDecodeError, OSError):
            pass
step('privacy scan (names, paths, vault terms, keys)', not hits, '; '.join(hits[:5]))

print('\n%s' % ('ALL PASSED' if not FAILS else 'FAILED: ' + ', '.join(FAILS)))
sys.exit(1 if FAILS else 0)
