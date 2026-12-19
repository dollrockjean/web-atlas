# Shaders cookbook (GLSL for Three.js / OGL)

What: small fragment-shader functions that carry most "award" WebGL looks: noise, fbm, domain-warped gradients, grain, vignette, pointer ripple, chromatic aberration, SDF shapes, cosine palettes, halftone, dither. Every snippet below compiles and renders in one test page (a contact sheet, one tile per snippet) on Three r187.

Seen on: Lusion, Active Theory, Resn, Immersive Garden (gradient, grain and distortion layers are standard in their hero work).

## Harness (tested)
Uniforms used everywhere: `uTime` (seconds), `uResolution` (drawing-buffer px), `uPointer` (0..1, y up, smoothed in JS), `uTex` (optional image). Each chunk is a GLSL function in a JS template string; `tile()` wraps it with a `main` and draws it into its own scissor tile.
```js test=shaders
import * as THREE from 'three'
const renderer = new THREE.WebGLRenderer({ antialias: false })
renderer.setPixelRatio(Math.min(devicePixelRatio, 2))
renderer.setSize(innerWidth, innerHeight)
document.body.appendChild(renderer.domElement)
renderer.setScissorTest(true)
renderer.autoClear = false

// Tiny canvas image so no external file is needed
const c = document.createElement('canvas'); c.width = c.height = 256
const g = c.getContext('2d')
g.fillStyle = '#123'; g.fillRect(0, 0, 256, 256)
for (let i = 0; i < 12; i++) { g.fillStyle = `hsl(${i * 30} 80% 60%)`; g.fillRect(i * 20 + 8, 40 + (i % 3) * 50, 18, 120) }
const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace

const uniforms = {
  uTime: { value: 0 }, uResolution: { value: new THREE.Vector2() },
  uPointer: { value: new THREE.Vector2(0.5, 0.5) }, uTex: { value: tex },
}
const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1)
const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2))
const scene = new THREE.Scene(); scene.add(quad)
const VERT = /* glsl */`varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }`
const HEAD = /* glsl */`precision highp float; varying vec2 vUv;
uniform float uTime; uniform vec2 uResolution; uniform vec2 uPointer; uniform sampler2D uTex;
float aspect(){ return uResolution.x / uResolution.y; }
`
const tiles = []
function tile(name, chunk, body) {
  const material = new THREE.ShaderMaterial({ uniforms, vertexShader: VERT, fragmentShader: HEAD + chunk + `\nvoid main(){ vec2 uv = vUv; vec3 col; ${body}\n gl_FragColor = vec4(col, 1.); }` })
  tiles.push({ name, material })
}
```

## Noise: value, simplex
Value noise is cheapest; simplex (Ashima / Ian McEwan, MIT) is smoother and has no grid artefacts.
```js test=shaders
const NOISE = /* glsl */`
float hash21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float vnoise(vec2 p){
  vec2 i = floor(p), f = fract(p); vec2 u = f * f * (3. - 2. * f);
  return mix(mix(hash21(i), hash21(i + vec2(1,0)), u.x), mix(hash21(i + vec2(0,1)), hash21(i + vec2(1,1)), u.x), u.y);
}
vec3 mod289(vec3 x){ return x - floor(x * (1. / 289.)) * 289.; }
vec2 mod289(vec2 x){ return x - floor(x * (1. / 289.)) * 289.; }
vec3 permute(vec3 x){ return mod289(((x * 34.) + 10.) * x); }
float snoise(vec2 v){ // Ashima Arts / Ian McEwan, MIT
  const vec4 C = vec4(0.211324865405187, 0.366025403784439, -0.577350269189626, 0.024390243902439);
  vec2 i = floor(v + dot(v, C.yy)); vec2 x0 = v - i + dot(i, C.xx);
  vec2 i1 = (x0.x > x0.y) ? vec2(1., 0.) : vec2(0., 1.);
  vec4 x12 = x0.xyxy + C.xxzz; x12.xy -= i1; i = mod289(i);
  vec3 p = permute(permute(i.y + vec3(0., i1.y, 1.)) + i.x + vec3(0., i1.x, 1.));
  vec3 m = max(0.5 - vec3(dot(x0, x0), dot(x12.xy, x12.xy), dot(x12.zw, x12.zw)), 0.); m = m * m; m = m * m;
  vec3 x = 2. * fract(p * C.www) - 1.; vec3 h = abs(x) - 0.5; vec3 ox = floor(x + 0.5); vec3 a0 = x - ox;
  m *= 1.79284291400159 - 0.85373472095314 * (a0 * a0 + h * h);
  vec3 gr; gr.x = a0.x * x0.x + h.x * x0.y; gr.yz = a0.yz * x12.xz + h.yz * x12.yw;
  return 130. * dot(m, gr);
}`
tile('value', NOISE, 'col = vec3(vnoise(uv * 8. + uTime * .2));')
tile('simplex', NOISE, 'col = vec3(snoise(uv * 4. + uTime * .1) * .5 + .5);')
```

## fbm and domain-warped gradient
fbm sums octaves (4-5 is enough; each is a full noise call per pixel). Warping the lookup by another fbm gives the liquid "mesh gradient" look of agency heroes.
```js test=shaders
const FBM = NOISE + /* glsl */`
float fbm(vec2 p){ float a = .5, s = 0.; mat2 r = mat2(.8, .6, -.6, .8); for (int i = 0; i < 5; i++){ s += a * snoise(p); p = r * p * 2.02; a *= .5; } return s; }
vec3 warpGradient(vec2 uv, float t){
  vec2 p = (uv - .5) * vec2(aspect(), 1.) * 1.6;
  vec2 q = vec2(fbm(p + t * .05), fbm(p + vec2(5.2, 1.3) - t * .04));
  float f = fbm(p + 2. * q);
  vec3 a = vec3(.05, .06, .16), b = vec3(.95, .35, .25), c = vec3(.98, .85, .6);
  return mix(mix(a, b, smoothstep(-.4, .6, f)), c, smoothstep(.3, 1., length(q)));
}`
tile('fbm', FBM, 'col = vec3(fbm(uv * 3. + uTime * .05) * .5 + .5);')
tile('warp', FBM, 'col = warpGradient(uv, uTime);')
```

## Finishing: grain, vignette
Grain must change per frame (seed with `uTime`) and be added after tone mapping, with amplitude 0.03-0.06.
```js test=shaders
const FINISH = /* glsl */`
float rnd(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
vec3 grain(vec3 c, vec2 fragCoord, float t, float amt){ return c + (rnd(fragCoord + fract(t) * 100.) - .5) * amt; }
vec3 vignette(vec3 c, vec2 uv, float strength){ float d = distance(uv, vec2(.5)); return c * (1. - smoothstep(.35, .95, d) * strength); }`
tile('grain+vignette', FINISH, 'col = vignette(grain(vec3(.5, .6, .8), gl_FragCoord.xy, uTime, .08), uv, .7);')
```

## Pointer UV displacement and ripple
Displace the UV lookup, not the geometry. `uPointer` is smoothed in JS (lerp 0.08) so the effect trails the cursor.
```js test=shaders
const RIPPLE = /* glsl */`
vec2 ripple(vec2 uv, vec2 p, float t){
  vec2 d = (uv - p) * vec2(aspect(), 1.); float r = length(d);
  float wave = sin(r * 40. - t * 4.) * exp(-r * 6.);
  return uv + normalize(d + 1e-5) * wave * .03;
}`
tile('ripple', RIPPLE, 'col = texture2D(uTex, ripple(uv, uPointer, uTime)).rgb;')
```

## Chromatic aberration
Sample R, G, B at slightly different offsets along the direction from centre; strength grows toward the edges.
```js test=shaders
const CHROMA = /* glsl */`
vec3 chroma(sampler2D t, vec2 uv, float amt){
  vec2 dir = (uv - .5); float k = amt * dot(dir, dir);
  return vec3(texture2D(t, uv + dir * k).r, texture2D(t, uv).g, texture2D(t, uv - dir * k).b);
}`
tile('chroma', CHROMA, 'col = chroma(uTex, uv, .15);')
```

## SDF: circle, rounded box
Anti-alias with `fwidth` or a fixed `smoothstep` width; lengths are in the aspect-corrected space.
```js test=shaders
const SDF = /* glsl */`
float sdCircle(vec2 p, float r){ return length(p) - r; }
float sdRoundBox(vec2 p, vec2 b, float r){ vec2 q = abs(p) - b + r; return length(max(q, 0.)) + min(max(q.x, q.y), 0.) - r; }
float fill(float d){ float w = fwidth(d); return 1. - smoothstep(-w, w, d); }`
tile('sdf', SDF, `vec2 p = (uv - .5) * vec2(aspect(), 1.); float m = max(fill(sdCircle(p - vec2(-.25, 0.), .2)), fill(sdRoundBox(p - vec2(.25, 0.), vec2(.2, .12), .06 + .05 * sin(uTime)))); col = mix(vec3(.08), vec3(.95, .9, .8), m);`)
```

## Palette: Inigo Quilez cosine palette
`color(t) = a + b * cos(2pi * (c * t + d))`. Four vec3s describe any smooth palette; animate `t` with time or noise. Presets at iquilezles.org/articles/palettes.
```js test=shaders
const PALETTE = /* glsl */`
vec3 palette(float t, vec3 a, vec3 b, vec3 c, vec3 d){ return a + b * cos(6.28318 * (c * t + d)); }
vec3 sunset(float t){ return palette(t, vec3(.5), vec3(.5), vec3(1.), vec3(0., .1, .2)); }`
tile('palette', PALETTE, 'col = sunset(uv.x + uTime * .1);')
```

## Halftone and ordered dither
Halftone: dot radius follows luminance on a rotated grid. Dither: 4x4 Bayer threshold gives a crisp print look with no texture.
```js test=shaders
const PRINT = /* glsl */`
float luma(vec3 c){ return dot(c, vec3(.299, .587, .114)); }
float halftone(vec2 fragCoord, float l, float cell){
  mat2 r = mat2(.707, -.707, .707, .707); vec2 p = r * fragCoord / cell; vec2 f = fract(p) - .5;
  float rad = sqrt(1. - l) * .6; return smoothstep(rad + .05, rad - .05, length(f));
}
float bayer4(vec2 p){ ivec2 i = ivec2(mod(p, 4.)); int idx = i.x + i.y * 4;
  float m[16] = float[16](0.,8.,2.,10., 12.,4.,14.,6., 3.,11.,1.,9., 15.,7.,13.,5.); return (m[idx] + .5) / 16.; }`
tile('halftone', PRINT, 'col = vec3(1. - halftone(gl_FragCoord.xy, luma(texture2D(uTex, uv).rgb), 8.));')
tile('dither', PRINT, 'col = vec3(step(bayer4(gl_FragCoord.xy), luma(texture2D(uTex, uv).rgb)));')
```

## Render the contact sheet
```js test=shaders
const cols = 4, rows = Math.ceil(tiles.length / cols)
let frames = 0
const clock = new THREE.Clock()
function resize() { renderer.setSize(innerWidth, innerHeight); renderer.getDrawingBufferSize(uniforms.uResolution.value) }
addEventListener('resize', resize); resize()
addEventListener('pointermove', e => uniforms.uPointer.value.lerp(new THREE.Vector2(e.clientX / innerWidth, 1 - e.clientY / innerHeight), 0.5))
renderer.setAnimationLoop(() => {
  uniforms.uTime.value = clock.getElapsedTime()
  const w = innerWidth / cols, h = innerHeight / rows
  tiles.forEach((t, i) => {
    renderer.setViewport((i % cols) * w, innerHeight - (Math.floor(i / cols) + 1) * h, w, h)
    renderer.setScissor((i % cols) * w, innerHeight - (Math.floor(i / cols) + 1) * h, w, h)
    quad.material = t.material; renderer.render(scene, camera)
  })
  window.__frames = ++frames
})
window.__renderer = renderer; window.__tiles = tiles
```
<!-- check test=shaders: window.__frames > 5 && window.__renderer.info.programs.length >= window.__tiles.length -->

Note: in the harness `uResolution` is the full buffer, so `aspect()` is the window aspect, not the tile's. In a real fullscreen quad it is exact.

## Premium settings
1. Grain 0.03-0.06, animated per frame, applied last. Heavier reads as dirty, not filmic.
2. fbm: 4 octaves, lacunarity 2.0, gain 0.5; rotate between octaves to hide axis alignment.
3. Motion speed: `uTime * 0.03-0.08` for backgrounds. Fast noise looks like TV static.
4. Smooth the pointer in JS (`lerp 0.06-0.1` per frame) before it reaches the shader.
5. Work in linear colour; set `renderer.outputColorSpace` (default sRGB) and let `ShaderMaterial` output be converted by adding `#include <colorspace_fragment>` at the end of `main` if colours look washed.

## Perf budget
Cost is per pixel: fbm x warp = about 15 simplex calls (heavy on phones). Budget: one fullscreen pass at DPR <= 1.5 with at most 2 nested fbm levels on mobile; render the noise at half resolution into a render target and upscale if it still drops under 50 fps. Avoid dynamic loops with non-constant bounds. Precision: `highp` in fragment is fine on all current phones.

## prefers-reduced-motion
Freeze time and render once:
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce) { uniforms.uTime.value = 12.0; renderer.render(scene, camera) } else renderer.setAnimationLoop(tick)
```

## Mobile
Use `precision mediump float` only for colour-only chunks; keep noise and hash at `highp` (mediump hash breaks into bands). Lower fbm octaves with a `#define OCTAVES 3`. Check `fwidth` needs no extension in WebGL2 (it does in WebGL1).

## Common mistakes
- `sin`-hash noise at large coordinates (above ~1000) turns to stripes; keep inputs small or use the `fract` hash above.
- Grain seeded by `uv` only: it is frozen. Seed with `gl_FragCoord` plus time.
- Sampling a texture with `texture2D` inside non-uniform control flow; sample first, branch after.
- Forgetting `uResolution` aspect: circles become ovals.
- Copying lygia into a commercial site: its license is Prosperity 3.0 (noncommercial; 30-day commercial trial). Read it, do not paste.

Related: [webgl-hero.md](webgl-hero.md), [3d-product.md](3d-product.md), [performance-for-wow.md](performance-for-wow.md).

Sources (2026-12-19): The Book of Shaders https://thebookofshaders.com ; Inigo Quilez palettes https://iquilezles.org/articles/palettes/ and 2D SDFs https://iquilezles.org/articles/distfunctions2d/ ; Ashima/McEwan webgl-noise (MIT) https://github.com/ashima/webgl-noise ; lygia (reference only, Prosperity license) https://github.com/patriciogonzalezvivo/lygia ; Three.js ShaderMaterial https://threejs.org/docs/#api/en/materials/ShaderMaterial .
