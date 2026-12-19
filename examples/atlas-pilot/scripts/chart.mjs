// Generates the night chart (inline SVG) used as the page ground.
// Deterministic: same seed, same chart. Output: src/chart.svg
import { writeFileSync, mkdirSync } from 'node:fs'

let s = 0x1d5a779f
function rnd() { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296 }
const W = 1600, H = 1000
const f = (n) => Math.round(n * 10) / 10

// smooth 1D noise for coastlines
function noise1(seed) { const pts = Array.from({ length: 64 }, () => rnd()); return (x) => { const i = Math.floor(x) & 63, j = (i + 1) & 63, t = x - Math.floor(x), u = t * t * (3 - 2 * t); return pts[i] * (1 - u) + pts[j] * u } }

// closed blob around a centre (island / headland), radius modulated by noise
function blob(cx, cy, r, rough, n = 140) {
  const nz = noise1(), nz2 = noise1(); const pts = []
  for (let k = 0; k < n; k++) { const a = (k / n) * Math.PI * 2; const rr = r * (1 + rough * (nz(a * 2.2) - 0.5) + rough * 0.5 * (nz2(a * 7) - 0.5)); pts.push([cx + Math.cos(a) * rr, cy + Math.sin(a) * rr * 0.72]) }
  return pts
}
const path = (pts) => 'M' + pts.map(([x, y]) => `${f(x)} ${f(y)}`).join('L') + 'Z'
const scale = (pts, cx, cy, k) => pts.map(([x, y]) => [cx + (x - cx) * k, cy + (y - cy) * k])

const lands = [
  { pts: blob(1330, 140, 330, 0.55), cx: 1330, cy: 140 },   // northern headland (Salt Choir light)
  { pts: blob(170, 900, 330, 0.6), cx: 170, cy: 900 },      // marsh (Fen Lantern)
  { pts: blob(760, 470, 46, 0.5), cx: 760, cy: 470 },       // rock mid-channel
  { pts: blob(560, 120, 120, 0.6), cx: 560, cy: 120 },
]
function onLand(x, y, pad = 1) { return lands.some(({ cx, cy, pts }) => { const r = Math.max(...pts.map(([px, py]) => Math.hypot(px - cx, (py - cy) / 0.72))) ; return Math.hypot(x - cx, (y - cy) / 0.72) < r * 0.82 * pad }) }

let out = `<svg class="chart" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">`
out += `<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M0 0V7" stroke="var(--chart-ink)" stroke-width=".7" opacity=".55"/></pattern></defs>`
// depth contours (outer first), then land
for (const { pts, cx, cy } of lands) {
  ;[1.55, 1.3, 1.12].forEach((k, i) => { out += `<path d="${path(scale(pts, cx, cy, k))}" class="c${i}"/>` })
}
for (const { pts } of lands) out += `<path d="${path(pts)}" class="land"/><path d="${path(pts)}" class="hatch"/>`
// soundings
let snd = ''
for (let k = 0; k < 170; k++) {
  const x = 40 + rnd() * (W - 80), y = 40 + rnd() * (H - 80)
  if (onLand(x, y, 1.25)) continue
  const d = Math.min(...lands.map(({ cx, cy }) => Math.hypot(x - cx, (y - cy) / 0.72)))
  const v = Math.max(2, Math.round(d / 22 + rnd() * 4))
  snd += `<text x="${f(x)}" y="${f(y)}">${v}${rnd() < 0.3 ? `<tspan dy="3" font-size="7">${Math.floor(rnd() * 9)}</tspan>` : ''}</text>`
}
out += `<g class="snd">${snd}</g>`
// ferry track (Undertow Hours): dashed route that never reaches either shore
out += `<path class="track" d="M300 520 C 520 430, 860 640, 1180 560 S 1420 470, 1480 520"/>`
// compass rose
const rx = 1270, ry = 760, R = 150
let rose = `<g class="rose" transform="translate(${rx} ${ry})"><circle r="${R}"/><circle r="${R - 18}"/><circle r="${R * 0.45}"/>`
for (let a = 0; a < 360; a += 5) { const L = a % 30 === 0 ? 14 : a % 10 === 0 ? 9 : 5; const t = (a - 90) * Math.PI / 180; rose += `<line x1="${f(Math.cos(t) * R)}" y1="${f(Math.sin(t) * R)}" x2="${f(Math.cos(t) * (R - L))}" y2="${f(Math.sin(t) * (R - L))}"/>` }
for (let a = 0; a < 360; a += 30) { const t = (a - 90) * Math.PI / 180; rose += `<text x="${f(Math.cos(t) * (R + 14))}" y="${f(Math.sin(t) * (R + 14) + 3)}" text-anchor="middle">${String(a).padStart(3, '0')}</text>` }
rose += `<path d="M0 ${-R + 22} L7 0 L0 ${R - 22} L-7 0Z" class="needle"/><path d="M${-R + 22} 0 L0 5 L${R - 22} 0 L0 -5Z" class="needle2"/><text y="${-R - 26}" text-anchor="middle" class="rose-n">N</text></g>`
out += rose
// graduated border
let bd = `<g class="border"><rect x="14" y="14" width="${W - 28}" height="${H - 28}"/><rect x="24" y="24" width="${W - 48}" height="${H - 48}"/>`
for (let x = 24, i = 0; x < W - 24; x += 40, i++) if (i % 2) bd += `<rect class="bar" x="${x}" y="14" width="40" height="10"/><rect class="bar" x="${x}" y="${H - 24}" width="40" height="10"/>`
for (let y = 24, i = 0; y < H - 24; y += 40, i++) if (i % 2) bd += `<rect class="bar" x="14" y="${y}" width="10" height="40"/><rect class="bar" x="${W - 24}" y="${y}" width="10" height="40"/>`
out += bd + '</g>'
// pencil plotting along the ferry track: fixes and times in the navigator's hand
const fixes = [[420, 487, '2340'], [640, 500, '0010'], [860, 560, '0031'], [1040, 590, '0052'], [1300, 520, '0114 ?']]
for (const [x, y, t] of fixes) out += `<g class="fix" transform="translate(${x} ${y})"><path d="M-5 -5L5 5M5 -5L-5 5"/><circle r="9"/><text x="12" y="-10">${t}</text></g>`
// lights: anchors the page positions markers on (ids used by the page)
const lights = [
  { id: 'l-salt', x: 1150, y: 300, label: 'Fl(3) 20s 24M', f: '88.1' },
  { id: 'l-under', x: 820, y: 770, label: 'Ferry Q(6)+LFl 15s', f: '94.3' },
  { id: 'l-fen', x: 380, y: 760, label: 'Iso 4s 6M', f: '102.7' },
]
for (const L of lights) out += `<g class="light" id="${L.id}" transform="translate(${L.x} ${L.y})"><path class="sector" d="M${f(Math.cos(-2.6) * 70)} ${f(Math.sin(-2.6) * 70)} A70 70 0 0 1 ${f(Math.cos(0.9) * 70)} ${f(Math.sin(0.9) * 70)}"/><path class="sector s2" d="M${f(Math.cos(0.9) * 70)} ${f(Math.sin(0.9) * 70)} A70 70 0 0 1 ${f(Math.cos(2.2) * 70)} ${f(Math.sin(2.2) * 70)}"/><path class="flare" d="M0 0 C 10 -14, 30 -34, 34 -50 C 20 -46, 6 -28, 0 0Z"/><circle r="4"/><circle r="11" class="ring"/><text x="18" y="22">${L.label}</text><text x="18" y="38" class="lf">RC ${L.f}</text></g>`
out += '</svg>'
mkdirSync('src', { recursive: true })
writeFileSync('src/chart.svg', out)
console.log('chart.svg', Math.round(out.length / 1024), 'KB')
