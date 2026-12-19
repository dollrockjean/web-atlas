# WebGL hero (Three.js, OGL, postprocessing)

What: a fullscreen canvas behind or inside the hero: shader gradient, particles, a distorting image, or a glass object. Three.js r187 is the default; OGL when the bundle matters. Every block marked tested ran in headless Firefox with software WebGL2 and zero console errors.

Seen on: Lusion, Active Theory, Immersive Garden, Igloo Inc, Resn, Bruno Simon portfolio, Makemepulse.

## 1. Fullscreen shader gradient hero (Three, tested)
One triangle-quad, no camera maths. Clip-space vertex shader; all the look is in the fragment shader.
```html test=hero-gradient
<section style="position:relative;height:100svh;overflow:hidden;background:#0b0b14">
  <canvas id="gl" style="position:absolute;inset:0;width:100%;height:100%"></canvas>
  <h1 style="position:relative;margin:0;padding:12vh 6vw;color:#fff;font:700 9vw/1 system-ui">Make it move</h1>
</section>
```
```js test=hero-gradient
import * as THREE from 'three'
const canvas = document.getElementById('gl')
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: false, powerPreference: 'high-performance' })
const dprCap = matchMedia('(pointer:coarse)').matches ? 1.5 : 2
const scene = new THREE.Scene(), camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1)
const uniforms = { uTime: { value: 0 }, uResolution: { value: new THREE.Vector2() }, uPointer: { value: new THREE.Vector2(.5, .5) } }
scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({
  uniforms,
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }`,
  fragmentShader: /* glsl */`precision highp float; varying vec2 vUv;
  uniform float uTime; uniform vec2 uResolution, uPointer;
  float h(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
  float n(vec2 p){ vec2 i = floor(p), f = fract(p), u = f * f * (3. - 2. * f);
    return mix(mix(h(i), h(i + vec2(1, 0)), u.x), mix(h(i + vec2(0, 1)), h(i + 1.), u.x), u.y); }
  float fbm(vec2 p){ float s = 0., a = .5; for (int i = 0; i < 4; i++){ s += a * n(p); p *= 2.03; a *= .5; } return s; }
  void main(){
    vec2 p = (vUv - .5) * vec2(uResolution.x / uResolution.y, 1.) * 2.;
    p += (uPointer - .5) * .3;
    vec2 q = vec2(fbm(p + uTime * .05), fbm(p + 3.1 - uTime * .04));
    float f = fbm(p + 2. * q);
    vec3 col = mix(vec3(.04, .05, .14), vec3(.95, .3, .35), smoothstep(.2, .8, f));
    col = mix(col, vec3(1., .85, .6), smoothstep(.55, 1., q.x * q.y * 2.));
    col += (fract(sin(dot(gl_FragCoord.xy + uTime, vec2(12.9898, 78.233))) * 43758.5453) - .5) * .05; // grain
    gl_FragColor = vec4(col, 1.);
  }`,
})))
function resize() {
  const r = canvas.parentElement.getBoundingClientRect()
  renderer.setPixelRatio(Math.min(devicePixelRatio, dprCap)); renderer.setSize(r.width, r.height, false)
  renderer.getDrawingBufferSize(uniforms.uResolution.value)
}
new ResizeObserver(resize).observe(canvas.parentElement); resize()
const target = new THREE.Vector2(.5, .5)
addEventListener('pointermove', e => target.set(e.clientX / innerWidth, 1 - e.clientY / innerHeight))
const clock = new THREE.Clock(); let frames = 0
renderer.setAnimationLoop(() => {
  uniforms.uTime.value = clock.getElapsedTime(); uniforms.uPointer.value.lerp(target, .06)
  renderer.render(scene, camera); window.__frames = ++frames
})
window.__renderer = renderer
```
<!-- check test=hero-gradient: window.__frames > 1 && window.__renderer.info.render.calls > 0 -->

## 2. Particle field (Points + ShaderMaterial, tested)
20k points, positions animated on the GPU; the CPU only updates one uniform.
```js test=hero-particles
import * as THREE from 'three'
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true })
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(innerWidth, innerHeight)
document.body.style.background = '#05060a'; document.body.appendChild(renderer.domElement)
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(55, innerWidth / innerHeight, .1, 100); camera.position.z = 6
const N = 20000, pos = new Float32Array(N * 3), seed = new Float32Array(N)
for (let i = 0; i < N; i++) { const r = 2 + Math.random() * 2.5, a = Math.random() * 6.283, b = Math.acos(2 * Math.random() - 1)
  pos.set([r * Math.sin(b) * Math.cos(a), r * Math.sin(b) * Math.sin(a), r * Math.cos(b)], i * 3); seed[i] = Math.random() }
const geo = new THREE.BufferGeometry()
geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('aSeed', new THREE.BufferAttribute(seed, 1))
const uniforms = { uTime: { value: 0 }, uSize: { value: 28 * renderer.getPixelRatio() } }
const mat = new THREE.ShaderMaterial({ uniforms, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  vertexShader: /* glsl */`attribute float aSeed; uniform float uTime, uSize; varying float vA;
    void main(){ vec3 p = position; float t = uTime * .15 + aSeed * 6.283;
      p += vec3(sin(t + p.y), cos(t * 1.3 + p.x), sin(t * .7 + p.z)) * .25;
      vec4 mv = modelViewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * mv;
      gl_PointSize = uSize * (.4 + aSeed) / -mv.z; vA = .3 + .7 * aSeed; }`,
  fragmentShader: /* glsl */`varying float vA; void main(){ float d = length(gl_PointCoord - .5); if (d > .5) discard;
    gl_FragColor = vec4(vec3(.6, .75, 1.), smoothstep(.5, 0., d) * vA); }` })
const points = new THREE.Points(geo, mat); scene.add(points)
let frames = 0
renderer.setAnimationLoop(t => { uniforms.uTime.value = t / 1000; points.rotation.y = t / 20000; renderer.render(scene, camera); window.__frames = ++frames })
window.__renderer = renderer
```
<!-- check test=hero-particles: window.__frames > 5 && window.__renderer.info.render.points > 0 -->

## 3. Image plane with pointer displacement (tested)
The image is drawn on a canvas, so there is no external file; in production pass a real `TextureLoader` texture. The shader offsets UVs by a radial bump around the smoothed pointer and splits RGB slightly.
```js test=hero-image
import * as THREE from 'three'
const renderer = new THREE.WebGLRenderer({ antialias: true })
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(innerWidth, innerHeight); document.body.appendChild(renderer.domElement)
const c = document.createElement('canvas'); c.width = 1024; c.height = 640; const g = c.getContext('2d')
const grad = g.createLinearGradient(0, 0, 1024, 640); grad.addColorStop(0, '#ff5f6d'); grad.addColorStop(1, '#2b1055'); g.fillStyle = grad; g.fillRect(0, 0, 1024, 640)
g.fillStyle = '#fff'; g.font = '700 220px system-ui'; g.fillText('HERO', 90, 400)
const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4
const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), scene = new THREE.Scene()
const u = { uTex: { value: tex }, uPointer: { value: new THREE.Vector2(.5, .5) }, uVel: { value: 0 }, uAspect: { value: innerWidth / innerHeight } }
scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ uniforms: u,
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }`,
  fragmentShader: /* glsl */`varying vec2 vUv; uniform sampler2D uTex; uniform vec2 uPointer; uniform float uVel, uAspect;
    void main(){ vec2 d = (vUv - uPointer) * vec2(uAspect, 1.); float m = exp(-dot(d, d) * 14.);
      vec2 off = normalize(d + 1e-5) * m * (.02 + uVel * .08);
      vec3 col = vec3(texture2D(uTex, vUv - off * 1.2).r, texture2D(uTex, vUv - off).g, texture2D(uTex, vUv - off * .8).b);
      gl_FragColor = vec4(col, 1.);
      #include <colorspace_fragment>
    }` })))
const target = new THREE.Vector2(.5, .5), prev = new THREE.Vector2(.5, .5)
addEventListener('pointermove', e => target.set(e.clientX / innerWidth, 1 - e.clientY / innerHeight))
let frames = 0
renderer.setAnimationLoop(() => {
  u.uPointer.value.lerp(target, .08); u.uVel.value += (u.uPointer.value.distanceTo(prev) * 20 - u.uVel.value) * .1; prev.copy(u.uPointer.value)
  renderer.render(scene, cam); window.__frames = ++frames
})
window.__renderer = renderer
```
<!-- check test=hero-image: window.__frames > 5 && window.__renderer.info.render.calls > 0 -->

## 4. Glass / transmission object (tested)
`MeshPhysicalMaterial` with `transmission` re-renders the opaque scene into a buffer, so it costs an extra pass. `thickness` and `ior` set the refraction; without an environment map glass looks black.
```js test=hero-glass
import * as THREE from 'three'
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'
const renderer = new THREE.WebGLRenderer({ antialias: true })
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(innerWidth, innerHeight)
renderer.toneMapping = THREE.ACESFilmicToneMapping; document.body.appendChild(renderer.domElement)
const scene = new THREE.Scene(); scene.background = new THREE.Color('#d9d4cc')
const pmrem = new THREE.PMREMGenerator(renderer)
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture
const camera = new THREE.PerspectiveCamera(40, innerWidth / innerHeight, .1, 50); camera.position.set(0, 0, 6)
const glass = new THREE.Mesh(new THREE.TorusKnotGeometry(1, .35, 200, 32), new THREE.MeshPhysicalMaterial({
  transmission: 1, thickness: 1.2, ior: 1.45, roughness: .05, metalness: 0, color: '#ffffff', attenuationColor: '#8fb8ff', attenuationDistance: 2 }))
const back = new THREE.Mesh(new THREE.PlaneGeometry(14, 6), new THREE.MeshBasicMaterial({ color: '#e5483b' })); back.position.z = -2
back.add(new THREE.Mesh(new THREE.PlaneGeometry(1, 6), new THREE.MeshBasicMaterial({ color: '#111' })))
scene.add(back, glass)
let frames = 0
renderer.setAnimationLoop(t => { glass.rotation.set(t / 4000, t / 3000, 0); renderer.render(scene, camera); window.__frames = ++frames })
window.__renderer = renderer
```
<!-- check test=hero-glass: window.__frames > 1 && window.__renderer.info.render.calls > 0 -->

## 5. OGL alternative (tested)
OGL 1.0.11 is about 29 KB gzip against roughly 170 KB for Three core; same fullscreen-gradient result with `Renderer`, `Program`, `Mesh`, and a `Triangle` that covers the screen with 3 vertices.
```js test=hero-ogl
import { Renderer, Program, Mesh, Triangle } from 'ogl'
const renderer = new Renderer({ dpr: Math.min(devicePixelRatio, 2), alpha: false })
const gl = renderer.gl; document.body.appendChild(gl.canvas); gl.canvas.style.cssText = 'display:block;width:100vw;height:100vh'
const program = new Program(gl, {
  vertex: /* glsl */`#version 300 es
  in vec2 position; in vec2 uv; out vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position, 0., 1.); }`,
  fragment: /* glsl */`#version 300 es
  precision highp float; in vec2 vUv; out vec4 o; uniform float uTime; uniform vec2 uRes;
  void main(){ vec2 p = (vUv - .5) * vec2(uRes.x / uRes.y, 1.) * 3.;
    float v = sin(p.x * 2. + uTime) + sin(p.y * 3. - uTime * .7) + sin(length(p) * 4. - uTime);
    o = vec4(.5 + .5 * cos(6.283 * (v * .15 + vec3(0., .1, .2))), 1.); }`,
  uniforms: { uTime: { value: 0 }, uRes: { value: [1, 1] } },
})
const mesh = new Mesh(gl, { geometry: new Triangle(gl), program })
function resize() { renderer.setSize(innerWidth, innerHeight); program.uniforms.uRes.value = [gl.drawingBufferWidth, gl.drawingBufferHeight] }
addEventListener('resize', resize); resize()
let frames = 0
requestAnimationFrame(function loop(t) { program.uniforms.uTime.value = t / 1000; renderer.render({ scene: mesh }); window.__frames = ++frames; requestAnimationFrame(loop) })
window.__gl = gl
```
<!-- check test=hero-ogl: window.__frames > 5 && window.__gl.getError() === 0 -->

## 6. Post-processing (pmndrs `postprocessing` 6.39, tested)
`EffectComposer` replaces `renderer.render`. Merge effects into one `EffectPass` so they share a single fullscreen pass. Use `HalfFloatType` buffers for bloom.
```js test=hero-post
import * as THREE from 'three'
import { EffectComposer, RenderPass, EffectPass, BloomEffect, ChromaticAberrationEffect } from 'postprocessing'
const renderer = new THREE.WebGLRenderer({ powerPreference: 'high-performance', antialias: false, stencil: false, depth: false })
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(innerWidth, innerHeight); document.body.appendChild(renderer.domElement)
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(50, innerWidth / innerHeight, .1, 50); camera.position.z = 5
const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 3), new THREE.MeshBasicMaterial({ color: new THREE.Color(4, 1.2, .6) })); scene.add(m)
const composer = new EffectComposer(renderer, { frameBufferType: THREE.HalfFloatType })
composer.addPass(new RenderPass(scene, camera))
composer.addPass(new EffectPass(camera,
  new BloomEffect({ intensity: 1.2, luminanceThreshold: .8, mipmapBlur: true }),
  new ChromaticAberrationEffect({ offset: new THREE.Vector2(.0012, .0012), radialModulation: true, modulationOffset: .3 })))
const clock = new THREE.Clock(); let frames = 0
renderer.setAnimationLoop(() => { m.rotation.y += .01; composer.render(clock.getDelta()); window.__frames = ++frames })
window.__renderer = renderer
```
<!-- check test=hero-post: window.__frames > 5 && window.__renderer.info.render.calls > 0 -->

## 7. React Three Fiber 9 + drei 10 (untested: not installed)
```jsx
// untested
import { Canvas } from '@react-three/fiber'
import { Environment, MeshTransmissionMaterial, Float } from '@react-three/drei'
export default () => (
  <Canvas dpr={[1, 2]} frameloop="demand" fallback={<img src="/hero.jpg" alt="" />}>
    <Environment preset="studio" />
    <Float><mesh><torusKnotGeometry args={[1, .35, 200, 32]} /><MeshTransmissionMaterial thickness={1.2} ior={1.45} /></mesh></Float>
  </Canvas>)
```
`dpr={[1,2]}` clamps DPR; `frameloop="demand"` renders only on invalidate. Use R3F only when the page is already React.

## 8. Render-loop rules (tested)
Pause offscreen, cap DPR, survive context loss, dispose on teardown, show a static image if WebGL fails.
```html test=hero-loop
<section id="hero" style="height:80vh;position:relative"><canvas id="c" style="width:100%;height:100%;display:block"></canvas><img id="fallback" alt="" hidden style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='4' height='3'%3E%3Crect width='4' height='3' fill='%23e5483b'/%3E%3C/svg%3E"></section>
<div style="height:200vh"></div>
```
```js test=hero-loop
import * as THREE from 'three'
const canvas = document.getElementById('c'), hero = document.getElementById('hero'), fallback = document.getElementById('fallback')
let renderer
try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true }) } catch (e) { fallback.hidden = false; throw e }
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(50, 1, .1, 50); camera.position.z = 4
const mesh = new THREE.Mesh(new THREE.TorusGeometry(1, .3, 32, 64), new THREE.MeshNormalMaterial()); scene.add(mesh)
const dprCap = matchMedia('(pointer:coarse)').matches ? 1.5 : 2
function resize() { const r = hero.getBoundingClientRect(); renderer.setPixelRatio(Math.min(devicePixelRatio, dprCap)); renderer.setSize(r.width, r.height, false); camera.aspect = r.width / r.height; camera.updateProjectionMatrix() }
new ResizeObserver(resize).observe(hero); resize()
let visible = true, frames = 0
new IntersectionObserver(([e]) => { visible = e.isIntersecting; visible ? renderer.setAnimationLoop(tick) : renderer.setAnimationLoop(null) }).observe(hero)
function tick(t) { mesh.rotation.x = t / 1500; renderer.render(scene, camera); window.__frames = ++frames }
renderer.setAnimationLoop(tick)
canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); renderer.setAnimationLoop(null); fallback.hidden = false })
canvas.addEventListener('webglcontextrestored', () => { fallback.hidden = true; if (visible) renderer.setAnimationLoop(tick) })
window.dispose = () => { renderer.setAnimationLoop(null); mesh.geometry.dispose(); mesh.material.dispose(); renderer.dispose() }
window.__renderer = renderer
```
<!-- check test=hero-loop: (() => { const a = window.__frames; scrollTo(0, 3000); return new Promise(r => setTimeout(() => { const b = window.__frames; setTimeout(() => r(a > 3 && window.__frames - b <= 2), 400) }, 300)) })() -->

## Premium settings
1. Pointer: lerp 0.06-0.1 per frame, never raw. Velocity-scaled distortion feels physical.
2. Grain 0.03-0.06 and a vignette on top of any gradient; flat WebGL gradients look like screensavers (recipes in shaders-cookbook.md).
3. Glass: `thickness 0.5-2`, `ior 1.3-1.6`, `roughness <= 0.1`, plus a high-contrast backdrop; transmission on a flat background shows nothing.
4. Tone mapping `ACESFilmicToneMapping` (or `AgXToneMapping`) with `RoomEnvironment` PMREM at blur 0.04; keep emissive colours above 1 only when bloom is on.
5. Intro: fade the canvas from the static fallback image (opacity transition 0.6 s) so first paint is never blank.

## Perf budget
Draw calls under 10 for a hero; particles 20k desktop, 8k mobile, one `Points`. Triangles under 100k. DPR cap 2 (1.5 coarse pointer). Textures 2048 max, 1024 on mobile; use KTX2 for real photos. Transmission and bloom each add a full-screen pass: use one of them on mobile. Library gz: Three about 170 KB (tree-shaken less), OGL about 29 KB, postprocessing adds about 40 KB.

## prefers-reduced-motion
Render one still frame and no loop; freeze pointer response:
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce) { uniforms.uTime.value = 8; renderer.render(scene, camera) }   // one static frame
else renderer.setAnimationLoop(tick)
// or keep motion but slow: uniforms.uTime.value = clock.getElapsedTime() * 0.2
```

## Mobile
Coarse pointer: no pointer effects (use slow auto-drift), DPR 1.5, half the particles, `antialias: false`, skip transmission (swap to a plain physical material with the env map). Use `100svh`. Pause on `visibilitychange` hidden (the browser throttles rAF anyway, but timers and audio do not stop).

## Common mistakes
- Never disposing geometry, materials, textures and render targets on route change; `renderer.dispose()` does not free them.
- Setting DPR to `devicePixelRatio` (3 on phones): 9x the pixels for no visible gain.
- `new WebGLRenderer()` per component mount; keep one and reuse it.
- Glass with no `scene.environment`: renders black.
- Resizing in the `resize` event only; the container can change without a window resize (use ResizeObserver).
- Raw `ShaderMaterial` output looks washed: add `#include <colorspace_fragment>` on its own line after setting `gl_FragColor`.

Related: [shaders-cookbook.md](shaders-cookbook.md), [3d-product.md](3d-product.md), [performance-for-wow.md](performance-for-wow.md).

Sources (2026-12-19): https://threejs.org/docs/ ; https://github.com/oframe/ogl ; https://github.com/pmndrs/postprocessing ; https://r3f.docs.pmnd.rs ; https://github.com/pmndrs/drei ; https://web.dev/articles/webgl-context-loss (general guidance).
