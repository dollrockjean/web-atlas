import json, os
from collections import Counter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + os.sep
rows = [json.loads(l) for l in open(D + 'sites.jsonl', encoding='utf8')]
# (match, display, hand note). Notes only state what the entries below show or what repos verify.
S = [
    ('lusion', 'Lusion', 'UK 3D studio. Portfolio v3 was Site of the Year 2023; heavy real-time 3D and shader play as the interface.'),
    ('active theory', 'Active Theory', 'LA WebGL studio, a Site of the Year winner in 2016, 2018 and 2021; builds large interactive worlds for tech and entertainment brands.'),
    ('locomotive', 'Locomotive', 'Montreal studio. Publishes the Locomotive Scroll library (github.com/locomotivemtl/locomotive-scroll). Type-first brand sites with smooth scroll.'),
    ('resn', 'Resn', 'Wellington studio with two Sites of the Year (2020, 2022); illustrated, game-like worlds that sell serious subjects.'),
    ('immersive garden', 'Immersive Garden', 'Paris studio with Sites of the Year in 2012, 2017, 2018; cinematic, luxury-grade interactive films and fashion/editorial experiences.'),
    ('studio freight', 'Studio Freight (now darkroom engineering)', 'Authors of Lenis (github.com/darkroomengineering/lenis, 17k+ stars), the smooth-scroll lib behind hundreds of winners here; polished scroll feel is their signature.'),
    ('abeto', 'abeto', 'Small studio with two consecutive Sites of the Year (2024, 2025); illustrated 3D worlds with game feel.'),
    ('unseen', 'Unseen Studio', 'Studio with awards from 2019 to 2023 (Superlist, its own site, a year-in-review).'),
    ('obys', 'Obys', 'Ukrainian agency; special projects such as FORMAT and AIM, plus its own work, SOTM-level typography-led layouts.'),
    ('dogstudio', 'Dogstudio', 'Belgian studio; cultural and spectacle sites with 3D and illustration, SOTY 2014 and 2016.'),
    ('makemepulse', 'makemepulse', 'French studio; art-directed WebGL, SOTY 2019 (Nomadic Tribe), recent luxury work for Cartier.'),
    ('monks', 'Monks', 'Global production studio; story-led WebGL for institutions and media (Getty, Netflix, Webbys), SOTY 2021 and 2022.'),
    ('merci michel', 'Merci Michel', 'Paris studio; playful brand experiences and 3D, SOTY 2017 and 2020.'),
    ('first the last', 'The First The Last', 'Studio with SOTY 2024; graphic colour systems and storytelling scroll for unlikely categories (pet care, real estate, wine).'),
    ('off+brand', 'OFF+BRAND', 'Team behind the Lando Norris site (SOTY 2025): celebrity and sport brands as high-energy 3D and gesture interfaces on Webflow.'),
    ('hello monday', 'Hello Monday', 'Long-running Danish studio; SOTY 2013 (Greenpeace) and 2021 (Star Atlas); campaign and game-world sites.'),
    ('build in amsterdam', 'Build in Amsterdam', 'Amsterdam studio with four Sites of the Year (2016-2020); commerce and culture sites with editorial polish.'),
    ('monogrid', 'MONOGRID', 'Milan studio; fashion campaigns for Gucci, Max Mara, Dolce.'),
    ('b\u00fcrocratik', 'B\u00fcrocratik', 'Portuguese studio; story-first brand sites for food, furniture and AI security.'),
    ('holographik', 'HOLOGRAPHIK', 'Studio with several 2026 Developer Awards; fintech and corporate sites with strong data-visualisation and design systems.'),
    ('malvah', 'Malvah', 'Studio with a run of 2025-26 Sites of the Day; see its entries for brand and architecture work.'),
    ('vide infra', 'Vide Infra', 'Studio with a run of 2026 Sites of the Day across art and product clients.'),
    ('et studio', 'ET Studio', 'Studio with several 2025-26 Sites of the Day for product companies.'),
    ('toyfight', 'ToyFight', 'Studio with 2025-26 awards, including a Developer Award for the Butter video-editor site.'),
    ('beaucoup', 'Beaucoup.', 'Studio with 2025-26 awards, including a Developer Award for Kiss Branding.'),
    ('jam3', 'Jam3', 'Toronto studio; pioneered film and game web experiences (Dunkirk WebVR, SOTY 2017).'),
    ('noomo', 'Noomo Agency', 'LA interactive agency; SOTY 2023 for its own site, with several later Sites of the Day.'),
    ('adoratorio', 'Adoratorio Studio', 'Italian studio; wine, fashion and community projects.'),
    ('exo ape', 'Exo Ape', 'Studio with awards from 2020 to 2026 (Ali Ali, Exo Ape, Fluid Glass).'),
    ('rejouice', 'REJOUICE', 'Studio with Site of the Month for Terminal Industries (2025).'),
    ('60fps', '60fps', 'French studio; 3D luxury product sites (watches, fashion).'),
    ('nightjar', 'NIGHTJAR', 'Studio with two 2026 Developer Awards; luxury automotive and bespoke sites.'),
    ('hobro', 'Hobro Digital', 'Studio with a 2026 Developer Award for Continuance and its own site.'),
    ('14islands', '14islands', 'Studio behind the r3f-scroll-rig library (github.com/14islands/r3f-scroll-rig) that syncs three.js meshes to DOM scroll.'),
]
out = ['# Studios that win repeatedly', '',
       'Counts and "best 3" come from sites.jsonl (Awwwards jury results as of 2026-12-19). Signature notes name only what the entries or the verified GitHub repos show.',
       'Hire-by-reference shortcut: when the brief matches a studio\'s lane, pull their best 3 and borrow structure, not pixels.', '']
for key, disp, note in S:
    m = [r for r in rows if key in (r.get('studio') or '').lower()]
    if not m:
        continue
    m.sort(key=lambda r: (-(3 * ('SOTY' in [a['name'] for a in r['awards']]) + 2 * ('SOTM' in [a['name'] for a in r['awards']]) + ('DEV' in [a['name'] for a in r['awards']])), -r['year']))
    st = Counter(s for r in m for s in r['styles']).most_common(3)
    te = Counter(t for r in m for t in r['techniques'] if t in ('gsap', 'three', 'webgl', 'lenis', 'locomotive-scroll', 'scrolltrigger', 'barba', 'webflow', 'nextjs', 'nuxt', 'custom-cursor', 'variable-fonts', 'lottie')).most_common(4)
    out.append('## %s  (%d sites in db)' % (disp, len(m)))
    out.append(note)
    out.append('- Recurring styles: %s. Recurring tech: %s.' % (', '.join(k for k, _ in st) or '-', ', '.join(k for k, _ in te) or '-'))
    for r in m[:3]:
        out.append('- %s (%d, %s) %s' % (r['name'], r['year'], '+'.join(a['name'] for a in r['awards']), r['url']))
    out.append('')
out.append('Not verified in the dataset (known names, check before citing): Basement Studio, Buttermax, Dogstudio-adjacent labs. Run `inspo.py search --studio <name>` to see what is actually stored.')
open(D + 'studios.md', 'w', encoding='utf8').write('\n'.join(out) + '\n')
print(len([l for l in out if l.startswith('## ')]))
