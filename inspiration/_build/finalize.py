import json, os, re
W = os.path.join(os.environ['TEMP'], 'atlas')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sites.jsonl')
rows = json.load(open(os.path.join(W, 'merged.json')))
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
LONG = {'SOTY': 'Site of the Year', 'SOTM': 'Site of the Month', 'SOTD': 'Site of the Day', 'DEV': 'Developer Award', 'HM': 'Honorable Mention', 'NOM': 'Nominee'}
DESC = {'Gestures / Interaction': 'gesture-driven interaction', 'Storytelling': 'story-led scroll', 'Unusual Navigation': 'unconventional navigation', 'Microinteractions': 'microinteractions',
        'Transitions': 'animated page transitions', 'Infinite Scroll': 'infinite scroll', 'Parallax': 'parallax depth', 'Data Visualization': 'data visualisation', 'Sound-Audio': 'sound design',
        'Filters and Effects': 'shader-style effects', '404 pages': 'a designed 404', 'Footer Design': 'a featured footer', 'Gallery': 'gallery layout', 'Typography': 'type-led layout',
        'Illustration': 'custom illustration', 'Video': 'video-led', 'Horizontal Layout': 'horizontal scroll', 'Content architecture': 'clear content architecture', 'Navigation Menu': 'distinct menu',
        'Fullscreen': 'fullscreen scenes', 'Single page': 'single page', 'Experimental': 'experimental interface', 'Clean': 'clean layout', '3D': '3D', 'Big Background Images': 'full-bleed imagery'}
PH = {'webgl-immersive': 'immersive WebGL', 'dark-tech': 'dark tech look', 'dark-luxury': 'dark luxury mood', 'light-minimal': 'light minimal layout', 'minimal-mono': 'restrained palette',
      'maximal-color': 'saturated multi-colour', 'type-led': 'type-led', 'editorial-serif': 'editorial serif type', 'photo-led': 'photography-led', 'video-led': 'video-led', 'scrollytelling': 'scrollytelling',
      'kinetic-type': 'kinetic type', 'illustrative': 'illustrated', 'experimental': 'experimental', 'playful': 'playful', 'organic': 'organic feel', 'brutalist': 'brutalist', 'retro': 'retro',
      'swiss-grid': 'swiss-style grid', 'gallery-grid': 'gallery grid', '3d-product': '3D product views', 'horizontal-scroll': 'horizontal scroll', 'bento': 'bento layout', 'y2k': 'y2k', 'collage': 'collage',
      'gradient-mesh': 'gradient mesh', 'pixel': 'pixel art', 'glass': 'glass surfaces', 'hand-drawn': 'hand-drawn', 'split-screen': 'split screen', 'retro-futurism': 'retro-futurist'}
TN = {'preloader': 'preloader', 'gsap': 'GSAP', 'scrolltrigger': 'ScrollTrigger', 'lenis': 'Lenis', 'three': 'three.js', 'webgl': 'WebGL', 'shaders': 'shaders', 'locomotive-scroll': 'Locomotive Scroll', 'barba': 'Barba',
      'custom-cursor': 'custom cursor', 'variable-fonts': 'variable fonts', 'lottie': 'Lottie', 'rive': 'Rive', 'spline': 'Spline', 'pixi': 'PixiJS', 'view-transitions': 'view transitions',
      'scroll-driven-css': 'scroll-driven CSS', 'svg-morph': 'SVG morph'}
LD = json.load(open(os.path.join(W, 'loaders.json'))) if os.path.exists(os.path.join(W, 'loaders.json')) else {}
out = []
for e in rows:
    if LD.get(e['id']) and 'preloader' not in e['techniques']:
        e['techniques'] = e['techniques'] + ['preloader']
    aw = e['awards']
    if not e['why']:
        if aw and aw[0]['name'] != 'FEATURED':
            names = [LONG.get(a['name'], a['name']) for a in aw]
            d = ''
            if e.get('date'):
                y, m = e['date'].split('-')
                d = ' %s %s' % (MON[int(m) - 1], y)
            head = '%s%s%s.' % (' + '.join(names[:2]), d, (' (jury %s/10)' % e['score']) if e.get('score') else '')
            parts = [head]
            if e['palette_note']:
                parts.append('Palette: %s.' % e['palette_note'])
            sty = [PH[s] for s in e['styles'] if s in PH][:3]
            desc = [DESC[t] for t in e['_tags'] if t in DESC][:3]
            both = list(dict.fromkeys(sty + desc))[:4]
            if both:
                parts.append('Look: %s.' % ', '.join(both))
            tt = [TN[t] for t in e['techniques'] if t in TN][:4]
            if tt:
                parts.append('Built with %s.' % ', '.join(tt))
            e['why'] = ' '.join(parts)
        else:
            parts = ['Featured on %s%s.' % (e.get('_src', 'a gallery'), (' ' + e['date']) if e.get('date') else '')]
            sty = [PH[s] for s in e['styles'] if s in PH][:3]
            if sty:
                parts.append('Look: %s.' % ', '.join(sty))
            if e['type']:
                parts.append('Type: %s.' % ', '.join(e['type'][:2]))
            tt = [TN[t] for t in e['techniques'] if t in TN][:3]
            if tt:
                parts.append('Built with %s.' % ', '.join(tt))
            if len(parts) == 1:
                parts.append('Curated pick, tags: %s.' % (', '.join(e['_tags'][:4]) or 'none'))
            e['why'] = ' '.join(parts)
    for k in [k for k in e if k.startswith('_')]:
        del e[k]
    e['year'] = int(e['year'])
    e['studio'] = e.get('studio') or ''
    e['score'] = e.get('score') or ''
    if not e['palette']:
        e.pop('palette')
        e.pop('palette_note', None)
    if not e['type']:
        e.pop('type')
    if not e['stack']:
        e.pop('stack')
    out.append(e)
# fix duplicate ids
seen = {}
for e in out:
    i = e['id']
    if i in seen:
        seen[i] += 1
        e['id'] = '%s-%d' % (i, seen[i])
    else:
        seen[i] = 1
with open(OUT, 'w', encoding='utf8') as f:
    for e in out:
        f.write(json.dumps(e, ensure_ascii=False, separators=(',', ':')) + '\n')
print(len(out))
