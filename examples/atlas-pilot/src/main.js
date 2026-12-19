// Longwave: scrolling turns the dial. Stations lock, static clears, the lamp turns to colour.
import Lenis from 'lenis'

const root = document.documentElement
root.classList.add('js')
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce) root.classList.add('reduce')

const F_MIN = 76, F_MAX = 108
const stations = [...document.querySelectorAll('.station')].map((el) => ({
  el, f: parseFloat(el.dataset.f), lamp: el.dataset.lamp, light: document.getElementById(el.dataset.light), name: el.querySelector('.st-title').textContent.replace(/^[\d.]+:\s*/, ''),
}))
const logBtns = [...document.querySelectorAll('.log button')]
const needle = document.querySelector('.dial .needle')
const scaleEl = document.querySelector('.dial-scale')
const roF = document.querySelector('.ro-f'), roS = document.querySelector('.ro-s')
const tunedLive = document.getElementById('tuned')
const bearing = document.querySelector('.bearing'), bLine = bearing.querySelector('line')
const chartWrap = document.querySelector('.chart-wrap')
const wordmark = document.querySelector('.wordmark')

// ---- dial scale (decorative) ----
let scaleW = 0
function buildScale() {
  scaleW = scaleEl.clientWidth
  let h = ''
  for (let f = F_MIN; f <= F_MAX; f += 1) {
    const x = ((f - F_MIN) / (F_MAX - F_MIN)) * scaleW
    h += `<i class="${f % 4 === 0 ? 'mj' : ''}" style="left:${x}px"></i>`
    if (f % 4 === 0 && scaleW > 500) h += `<b style="left:${x}px">${f}</b>`
  }
  for (const s of stations) h += `<em style="left:${((s.f - F_MIN) / (F_MAX - F_MIN)) * scaleW}px"></em>`
  scaleEl.innerHTML = h
  stations.forEach((s, i) => (s.mark = scaleEl.querySelectorAll('em')[i]))
}

// ---- scroll -> frequency keyframes ----
let keys = []
function measure() {
  const vh = innerHeight, mobile = innerWidth < 900
  keys = [[0, F_MIN]]
  for (const s of stations) {
    const top = s.el.offsetTop, h = s.el.offsetHeight
    const mid = top + (h - vh) / 2
    const L = Math.max(vh * 0.22, mobile ? 0 : (h - vh) * 0.3)
    s.lockA = mid - L; s.lockB = mid + L
    keys.push([s.lockA, s.f], [s.lockB, s.f])
  }
  keys.push([document.getElementById('boathouse').offsetTop, F_MAX])
  buildScale()
}
function freqAt(y) {
  if (y <= keys[0][0]) return keys[0][1]
  for (let i = 1; i < keys.length; i++) {
    const [y0, f0] = keys[i - 1], [y1, f1] = keys[i]
    if (y <= y1) { const t = (y - y0) / Math.max(1, y1 - y0); const e = t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; return f0 + (f1 - f0) * e }
  }
  return F_MAX
}

// ---- persistent log ----
const heard = new Set(JSON.parse(localStorage.getItem('lw-heard') || '[]'))
function markHeard(i) {
  if (heard.has(i)) return
  heard.add(i); localStorage.setItem('lw-heard', JSON.stringify([...heard]))
  logBtns[i].classList.add('heard')
}
heard.forEach((i) => logBtns[i] && logBtns[i].classList.add('heard'))

// ---- static (WebGL, lazy) ----
let gl, prog, uT, uA, uR, uS, glCanvas = document.querySelector('.static'), staticAmt = .35
function startStatic() {
  if (reduce) return
  gl = glCanvas.getContext('webgl', { alpha: false, antialias: false, powerPreference: 'low-power' })
  if (!gl) return
  const vs = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'
  const fs = `precision mediump float;uniform float t,a,s;uniform vec2 r;
  float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+s)*43758.5453);}
  void main(){vec2 uv=gl_FragCoord.xy/r;float n=h(floor(gl_FragCoord.xy)+fract(t*7.)*91.);
  float scan=.78+.22*sin(gl_FragCoord.y*2.2);float band=1.-smoothstep(0.,.06,abs(fract(uv.y*.6-t*.19)-.5));
  float v=n*scan*(.55+.9*band)*a;gl_FragColor=vec4(vec3(1.,.42,.5)*v,1.);}`
  const sh = (type, src) => { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); return o }
  prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(prog); gl.useProgram(prog)
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW)
  const loc = gl.getAttribLocation(prog, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0)
  uT = gl.getUniformLocation(prog, 't'); uA = gl.getUniformLocation(prog, 'a'); uR = gl.getUniformLocation(prog, 'r'); uS = gl.getUniformLocation(prog, 's')
  sizeStatic(); glCanvas.classList.add('ready')
}
function sizeStatic() { if (!gl) return; const k = innerWidth < 900 ? 0.34 : 0.5; glCanvas.width = Math.ceil(innerWidth * k); glCanvas.height = Math.ceil(innerHeight * k); gl.viewport(0, 0, glCanvas.width, glCanvas.height) }
let lastDraw = 0
function drawStatic(t) {
  if (!gl || document.hidden || t - lastDraw < 33) return
  lastDraw = t
  gl.uniform1f(uT, t / 1000); gl.uniform1f(uA, 1); gl.uniform2f(uR, glCanvas.width, glCanvas.height); gl.uniform1f(uS, curF * 0.37)
  gl.drawArrays(gl.TRIANGLES, 0, 3)
}

// ---- sound (opt-in, WebAudio, no files) ----
let ac, noiseGain, toneGain, tones = []
const soundBtn = document.querySelector('.sound')
function initAudio() {
  ac = new (window.AudioContext || window.webkitAudioContext)()
  const buf = ac.createBuffer(1, ac.sampleRate * 2, ac.sampleRate), d = buf.getChannelData(0)
  for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1
  const src = ac.createBufferSource(); src.buffer = buf; src.loop = true
  const bp = ac.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 1800; bp.Q.value = .6
  noiseGain = ac.createGain(); noiseGain.gain.value = 0
  src.connect(bp).connect(noiseGain).connect(ac.destination); src.start()
  toneGain = ac.createGain(); toneGain.gain.value = 0; toneGain.connect(ac.destination)
  // one slow chord per station
  const chords = [[110, 164.8, 220.5], [98, 146.8, 196.4], [130.8, 196, 261.9]]
  tones = chords.map((ch) => { const g = ac.createGain(); g.gain.value = 0; g.connect(toneGain); ch.forEach((hz) => { const o = ac.createOscillator(); o.type = 'sine'; o.frequency.value = hz; const lfo = ac.createOscillator(); lfo.frequency.value = .07 + Math.random() * .05; const lg = ac.createGain(); lg.gain.value = 1.5; lfo.connect(lg).connect(o.frequency); o.connect(g); o.start(); lfo.start() }); return g })
}
soundBtn.addEventListener('click', async () => {
  const on = soundBtn.getAttribute('aria-pressed') !== 'true'
  if (on && !ac) initAudio()
  if (ac) on ? await ac.resume() : await ac.suspend()
  soundBtn.setAttribute('aria-pressed', String(on))
  soundBtn.querySelector('.sound-label').textContent = on ? 'Sound on' : 'Sound off'
})

// ---- the tuning loop ----
let curF = F_MIN, lockedIdx = -1
function nearest(f) { let best = 0, d = 1e9; stations.forEach((s, i) => { const dd = Math.abs(f - s.f); if (dd < d) { d = dd; best = i } }); return [best, d] }
const lampglow = document.querySelector('.lampglow')
function reducedFreq() {
  // reduced motion: the station on screen is the station tuned
  const mid = innerHeight / 2
  for (const s of stations) { const r = s.el.getBoundingClientRect(); if (r.top <= mid && r.bottom >= mid) return s.f }
  return null
}
function update(y) {
  const f = (reduce && reducedFreq()) || freqAt(y); curF = f
  const [i, d] = nearest(f)
  const sig = Math.max(0, Math.min(1, 1 - d / 1.4))
  const sigE = sig * sig * (3 - 2 * sig)
  stations.forEach((s, k) => s.el.style.setProperty('--sig', reduce ? 1 : (k === i ? sigE.toFixed(3) : 0)))
  roF.textContent = f.toFixed(1)
  const nx = ((f - F_MIN) / (F_MAX - F_MIN)) * scaleW
  needle.style.setProperty('--nx', nx.toFixed(1) + 'px')
  const inStations = y > keys[1][0] - innerHeight && y < keys[keys.length - 1][0]
  const locked = sig > .82 && inStations ? i : -1
  roS.textContent = locked >= 0 ? stations[i].name : (y < keys[1][0] - innerHeight * .2 ? 'static' : f >= F_MAX - .05 ? 'off air' : 'searching')
  if (locked !== lockedIdx) {
    if (lockedIdx >= 0) { stations[lockedIdx].light.classList.remove('on'); stations[lockedIdx].mark?.classList.remove('on'); logBtns[lockedIdx].classList.remove('now') }
    lockedIdx = locked
    if (locked >= 0) { stations[locked].light.classList.add('on'); stations[locked].mark?.classList.add('on'); logBtns[locked].classList.add('now'); markHeard(locked); tunedLive.textContent = `Tuned to ${stations[locked].f}, ${stations[locked].name}` }
  }
  // static: thick between stations, thin when locked, light in the hero
  staticAmt = !inStations ? (y < innerHeight ? .3 : .12) : .14 + .62 * (1 - sigE)
  glCanvas.style.setProperty('--static', staticAmt.toFixed(3))
  root.classList.toggle('in-st', y > keys[1][0] - innerHeight * .6)
  root.classList.toggle('past', y > keys[keys.length - 1][0] - innerHeight * .5)
  // bearing line from the needle to the charted light; weight is signal strength
  const L = stations[i].light
  if (L && inStations) {
    const r = L.getBoundingClientRect(), nr = needle.getBoundingClientRect()
    bLine.setAttribute('x1', nr.left + 1); bLine.setAttribute('y1', nr.top); bLine.setAttribute('x2', r.left + r.width / 2); bLine.setAttribute('y2', r.top + r.height / 2)
    bearing.style.setProperty('--bw', (0.6 + 2.6 * sigE).toFixed(2)); bearing.style.setProperty('--bo', (0.25 + 0.65 * sigE).toFixed(2))
  } else bearing.style.setProperty('--bo', 0)
  // the lamp: light from the charted light takes the plate's colour as the station locks
  if (L && inStations && !reduce) {
    const r = L.getBoundingClientRect()
    lampglow.style.setProperty('--lx', (r.left + r.width / 2).toFixed(0) + 'px'); lampglow.style.setProperty('--ly', (r.top + r.height / 2).toFixed(0) + 'px')
    lampglow.style.setProperty('--lamp-c', stations[i].lamp); lampglow.style.setProperty('--lamp-o', sigE.toFixed(3))
  } else lampglow.style.setProperty('--lamp-o', 0)
  chartWrap.style.setProperty('--chart-y', (-y * 0.025).toFixed(1) + 'px')
  if (ac && ac.state === 'running') {
    const t = ac.currentTime
    noiseGain.gain.setTargetAtTime(inStations ? .05 * (1 - sigE) + .004 : .012, t, .08)
    toneGain.gain.setTargetAtTime(.06, t, .2)
    tones.forEach((g, k) => g.gain.setTargetAtTime(k === i && inStations ? sigE * .5 : 0, t, .25))
  }
}

// ---- scrolling ----
let lenis = null
if (!reduce) {
  lenis = new Lenis({ lerp: 0.1, anchors: { offset: 0 } })
  lenis.on('scroll', ({ scroll }) => update(scroll)); window.__lenis = lenis
}
function frame(t) {
  lenis?.raf(t)
  drawStatic(t)
  if (!reduce && wordmark && scrollY < innerHeight) wordmark.style.transform = `scaleX(${(1 + Math.sin(t / 1400) * .012 + (Math.random() < .03 ? .01 : 0)).toFixed(4)})`
  requestAnimationFrame(frame)
}
if (reduce) addEventListener('scroll', () => update(scrollY), { passive: true })

function goTo(i) {
  const s = stations[i]; const y = (s.lockA + s.lockB) / 2
  if (lenis) lenis.scrollTo(y, { duration: 1.6 }); else scrollTo(0, y)
}
logBtns.forEach((b) => b.addEventListener('click', () => goTo(+b.dataset.go)))
document.querySelectorAll('a[href="#salt-choir"]').forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); goTo(0) }))
addEventListener('keydown', (e) => {
  if (e.target.closest('input, textarea')) return
  if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return
  const y = lenis ? lenis.scroll : scrollY
  let i = stations.findIndex((s) => s.lockA > y + 4)
  if (e.key === 'ArrowLeft') { i = [...stations].reverse().findIndex((s) => s.lockB < y - 4); i = i < 0 ? -1 : stations.length - 1 - i }
  if (i >= 0) { e.preventDefault(); goTo(i) }
})

// ---- signup (demo) ----
const form = document.querySelector('.signup'), email = form.querySelector('input'), msg = form.querySelector('.signup-msg')
form.addEventListener('submit', (e) => {
  e.preventDefault()
  if (!email.checkValidity()) { email.setAttribute('aria-invalid', 'true'); msg.textContent = 'That address will not reach us. Check it and try again.'; email.focus(); return }
  email.removeAttribute('aria-invalid'); msg.textContent = 'Logged. This is a design pilot, so nothing was sent.'; form.reset()
})

// ---- fit the wordmark to the measure ----
function fitWordmark() {
  const avail = wordmark.parentElement.clientWidth - 2 * parseFloat(getComputedStyle(wordmark.parentElement).paddingLeft)
  wordmark.style.setProperty('--wm-size', '100px')
  wordmark.style.width = 'max-content'
  const w = wordmark.getBoundingClientRect().width
  wordmark.style.width = ''
  wordmark.style.setProperty('--wm-size', Math.floor(100 * avail / w / 1.025) + 'px')
}
document.fonts?.ready.then(() => { fitWordmark(); measure() })

// ---- boot ----
measure(); update(scrollY)
let rz; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { fitWordmark(); measure(); sizeStatic(); update(lenis ? lenis.scroll : scrollY) }, 120) })
// The static and the render loop wait for the visitor: first input, or 3.5 s of quiet after load.
// Content is already painted and readable, so nothing waits on them.
let booted = false
function bootFx() { if (booted) return; booted = true; ['pointermove', 'wheel', 'touchstart', 'keydown', 'scroll'].forEach((e) => removeEventListener(e, bootFx)); startStatic(); requestAnimationFrame(frame) }
addEventListener('load', () => { measure(); update(scrollY); setTimeout(bootFx, 3500) })
;['pointermove', 'wheel', 'touchstart', 'keydown', 'scroll'].forEach((e) => addEventListener(e, bootFx, { passive: true, once: true }))
