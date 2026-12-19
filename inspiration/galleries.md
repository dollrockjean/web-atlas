# Galleries and award sites

Checked 2026-12-19 by fetching each home page. "Free" = browsing needs no account. URL patterns are the ones that
worked in a plain HTTP fetch; use them to search a gallery from a script instead of a browser.

## Award programs (a jury scores the site)

| Gallery | Good for | Search / URL patterns | Free |
|---|---|---|---|
| Awwwards https://www.awwwards.com | The reference list of what the scene rewards. Every entry shows jury scores (Design 40%, Usability 30%, Creativity 20%, Content 10%), colour palette, tech tags, category tags, studio. Tiers: Honorable Mention, Nominee, Site of the Day (SOTD), Site of the Month (SOTM), Site of the Year (SOTY), Developer Award. | `/websites/sites_of_the_year/`, `/websites/sites_of_the_month/`, `/websites/sites_of_the_day/?page=N`, `/websites/developer/`, `/websites/<tag>/` (food-drink, games-entertainment, luxury, e-commerce, startups, webgl, gsap, three-js, webflow, retro, typography...), `/sites/<slug>` (detail + outbound link), `/annual-awards/` | Browsing free; courses and collections paid (Creative Pass) |
| The FWA https://thefwa.com | Older, craft-first awards (since 2000). Jury-awarded, with "FWAi" written critique per entry; filters for Jury Awarded, Unanimous, Golden Ticket, The Year. Strong on immersive WebGL and campaign sites. | Home is JS-rendered (list loads after page load); use a browser or the site's Latest / Live judging views. Plain fetch returns an empty shell. | Free to browse |
| CSS Design Awards https://www.cssdesignawards.com | Website of the Day (WOTD) with separate UI / UX / Innovation scores; good for developer-leaning, CSS-heavy builds. | `/wotd/`, `/websites/`. Scripts get HTTP 502, but it loads in a browser: `/wotd-award-winners?page=N` lists winners, `/sites/<slug>/<id>/` shows studio, tags, category, scores and the outbound link. 57 winners were read this way. Reachable by browser only. | Free to browse |
| Webby Awards https://www.webbyawards.com | Broad industry recognition (websites, apps, AI, social) judged by IADAS; more corporate and campaign than craft. Winner gallery at winners.webbyawards.com. | The Webby Gallery + Index asks for a free registration, so it cannot be scripted. Browse winners by category in a browser. | Winners list free; Gallery + Index needs free sign-up |

## Curated galleries (an editor picks, no formal jury)

| Gallery | Good for | Search / URL patterns | Free |
|---|---|---|---|
| Land-book https://land-book.com | SaaS and startup landing pages, fresh daily; filter by style, tech, colour. | `/websites/<id>-<slug>` detail pages; `/design/<style>`; category filters in the UI | Free; paid tier for full filters |
| Lapa Ninja https://www.lapa.ninja | 7,500+ landing pages grouped by category (AI, business, design, e-commerce); also has a font and UI-section section. | `/category/<name>/`, `/post/<slug>/` | Free |
| SiteInspire https://www.siteinspire.com | Curated site gallery with category, style and platform tags (could not be fetched by script on 2026-12-19). | `/websites?categories=...`; rate-limited (HTTP 429 to scripts on 2026-12-19), so browse by hand | Free |
| One Page Love https://onepagelove.com | Single-page sites, portfolios, product pages, plus templates; clear genre tags. | `/genre/<name>` (portfolio, landing-page, product, app, event, music-related, experimental, restaurant...), `/feed`, post page `/<slug>` | Free; templates paid |
| Minimal Gallery https://minimal.gallery | Restrained, typographic, whitespace-heavy sites; tags by industry (agency, branding, saas, photography, fashion...). | WordPress API: `/wp-json/wp/v2/posts?per_page=100&page=N`; tag pages `/tag/<name>/`; each post links out with `?ref=minimal.gallery` | Free; premium templates paid |
| Httpster https://httpster.net | Typographic, brutalist, minimal, odd-layout sites. 3,100+ featured. Each entry has Style and Type labels and a publish date. | `/websites.json` (all titles, newest first), `/website/<slug>/`, `/style/<brutalist|typographic|retro|monotone|grid|dark...>/`, `/type/<application-or-software|art-and-photography|...>/` | Free |
| Hoverstat.es https://www.hoverstat.es | "Alternative web design": experimental, anti-template, artist and studio sites. Small and opinionated. | `/archive/`, `/rss.xml`, `/features/<slug>/` | Free |
| Brutalist Websites https://brutalistwebsites.com | Raw, anti-design and hand-coded sites; the best source for the brutalist style (60 listed in the db). | Home page links out to hundreds of sites; `/<domain>` detail pages | Free |
| Recent (formerly Godly) https://recent.design | Design inspiration gallery whose own tagline is "the best design inspiration on the Internet"; godly.website redirected here on 2026-12-19. | Home page; filter UI; `/go/<id>` outbound links | Free; paid tier |
| Bestfolios https://www.bestfolios.com | Portfolios of designers and developers. Client-rendered (no static HTML), so use a browser. | Browser only | Free |
| Savee https://savee.it | Curated visual references chosen by designers (its own description); good for mood beyond web. | Browser | Free; account to save |
| Designspiration https://www.designspiration.com | Image and colour search for mood boards. | Colour search in the UI; login for some views | Free; account |
| DesignMunk https://www.designmunk.com | Curated landing page examples. | Browser | Free |

## App UI pattern libraries (screens, flows, not marketing sites)

| Library | Good for | Notes | Free |
|---|---|---|---|
| Mobbin https://mobbin.com | 600,000+ screenshots of real mobile and web apps, searchable by pattern, screen type, flow (onboarding, checkout, paywall). Use for dashboards, settings, empty states. | Full library behind a paid plan; free tier is limited. | Partly |
| Refero https://refero.design | Tens of thousands of web and iOS UI references with strong search; good for SaaS landing and app screens. | Gated beyond the free allowance. | Partly |

## Showcase networks (case studies, not sites)

Dribbble https://dribbble.com and Behance https://www.behance.net: use only for a top case study or a type/colour reference.
Both block plain scripted fetches (Behance returned 403, Dribbble an empty shell on 2026-12-19). They show shots and mock-ups, not shipped sites, so never treat a shot as proof of a working site.

## GitHub collections (verified via the GitHub API, 2026-12-19)

Stars are a rough size signal only. "Last push" shows whether the list is maintained.

| Repo | What it is | Stars | Last push |
|---|---|---|---|
| gztchan/awesome-design | Broad curated list of design resources and inspiration sites | ~17.9k | 2024-07 |
| bradtraversy/design-resources-for-developers | Design and UI resources for developers (fonts, colour, inspiration, templates) | ~67.6k | 2026-11 |
| terkelg/awesome-creative-coding | Generative art, data visualisation, interaction, WebGL tools | ~15.7k | 2026-07 |
| sergey-pimenov/awesome-web-animation | Web animation libraries, books, apps | ~1.6k | 2026-09 |
| awesome-css-group/awesome-css | Modern CSS techniques and examples | ~5.7k | 2026-12 |
| alexpate/awesome-design-systems | Public design systems to study | ~26.6k | 2026-11 |
| Evavic44/portfolio-ideas | Curated portfolio-site ideas and examples | ~6.5k | 2026-08 |
| AxiomeCG/awesome-threejs | Three.js resources | ~1.1k | 2026-07 |
| sjfricke/awesome-webgl | WebGL libraries and resources | ~1.6k | 2026-12 |
| emmabostian/design-inspiration | Small list of inspiration sites | ~1.2k | 2021-02 (stale) |
| thirstyeggplant/awesome-ui | UI and UX resource list | ~0.3k | 2026-11 |

Open-source sites and tools that come from studios and award winners:

| Repo | What it is | Last push |
|---|---|---|
| brunosimon/folio-2025 | Bruno Simon's current portfolio (his 2019 version won Awwwards SOTY); a drivable 3D world | 2026-11 |
| brunosimon/folio-2019 | The 2019 SOTY portfolio source | 2024-05 |
| darkroomengineering/lenis | Smooth-scroll library from the studio behind many winners (formerly Studio Freight) | 2026-12 |
| darkroomengineering/satus | Their Next.js starter | 2026-12 |
| darkroomengineering/tempus, hamo | Single rAF loop; math hooks used in their builds | 2026-12 |
| locomotivemtl/locomotive-scroll | Locomotive's scroll library | 2026-12 |
| 14islands/r3f-scroll-rig | Sync three.js meshes with DOM scroll | 2026-12 |
| pmndrs/react-three-fiber | React renderer for three.js (the base of most R3F winners) | 2026-12 |
| mrdoob/three.js | The 3D library behind most WebGL winners | 2026-12 |
| greensock/GSAP | The animation engine behind most winners | 2026-11 |
| codrops/ScrollBasedLayoutAnimations | Codrops scroll layout experiments | 2026-12 |
| ykob/sketch-threejs | Interactive three.js sketches by a well-known Japanese creative coder | 2025-04 |

Datasets of UI screenshots exist for research, not for taste (Google's screen_annotation, screen_qa, clay on GitHub; they cover Android app screens, not award sites). Not used here.
