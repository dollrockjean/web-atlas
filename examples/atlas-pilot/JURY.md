# Jury log: Longwave pilot (rubric: ../../rubric.md)

Scored blind by one fresh-eyes juror helper from full-size captures (.impeccable/review), the same juror every round, told to verify each claimed fix. Weighted = 0.4 D + 0.3 U + 0.2 C + 0.1 Ct.

| Round | Commit | Design | Usability | Creativity | Content | Weighted | Developer | Lighthouse mobile (perf/a11y/bp/seo), LCP, CLS |
|---|---|---|---|---|---|---|---|---|
| 1 | 4732117 | 7.0 | 6.4 | 7.5 | 7.4 | 6.96 | 7.6 | 95/100/100/100, 1.7 s, 0 |
| 2 | 7ef09bf | 7.6 | 7.6 | 8.0 | 7.8 | 7.70 | 8.1 | 99/100/100/100, 1.9 s, 0 |
| 3 | 5204688 | 7.8 | 7.8 | 8.0 | 7.8 | 7.84 | 8.2 | 99/100/100/100, 1.9 s, 0 |
| 4 | f2ca287 | 8.0 | 8.0 | 8.0 | 8.0 | 8.00 | 8.3 | 99/100/100/100, 1.8 s, 0.001 |

Before the jury loop (first build, own pass): Lighthouse mobile perf 82 (WebGL static started at load, wordmark axis animated per frame); fixed to 95 before round 1.
Desktop Lighthouse from round 1 on: 100/100/100/100, LCP 0.4-0.5 s.

Hard gates (round 4): perf 99 >= 90, LCP 1.8 s < 2.5, CLS 0.001 < 0.1, console errors 0, failed requests 0, reduced motion (static hidden, stations locked, CTA clear), keyboard (skip link, nav, sound, station log, CTAs, form, credits in order, visible focus), Lighthouse a11y 100 (contrast passes), no horizontal scroll 360-2560 px, no placeholder copy.

impeccable finish review: disposition "fix" after round 1; all 8 material fixes addressed by round 4 (the CTA and sound toggle stay off the dial, recorded in the surface brief with the reason).

Margin left (juror's notes at 8.0): a real contact address instead of the .example pilot address, a 60 fps trace on a real mid-range phone, Markup/Meta verified by a validator.
