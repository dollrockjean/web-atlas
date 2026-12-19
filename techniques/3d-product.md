# 3D product viewer (GLTF, lighting, scroll camera)

What: a hero product or object shown as a real-time 3D model: load a GLB, light it with an environment plus a 3-point rig, tone-map it, then either let users orbit it or drive the camera from scroll. Three.js r187.

Seen on: Lusion, Active Theory, Immersive Garden, Makemepulse, Igloo Inc (scroll-driven product and object reveals).

## 1. Self-contained test: build, export to GLB, reload (tested)
No GLB ships with this file, so the test builds a `LatheGeometry` bottle, exports it with `GLTFExporter` to a binary GLB in memory, then loads those bytes with `GLTFLoader.parse`. The loaded result is what gets lit and rendered, so the export-import path and the viewer are both exercised. Lighting: `RoomEnvironment` PMREM as image-based light (IBL), plus key / fill / rim, AgX tone mapping, a `ShadowMaterial` floor as a contact shadow.
```js test=product
import * as THREE from 'three'
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'
import { OrbitControls } from 'three/addons/controls/OrbitControls.js'

const renderer = new THREE.WebGLRenderer({ antialias: true })
renderer.setPixelRatio(Math.min(devicePixelRatio, matchMedia('(pointer:coarse)').matches ? 1.5 : 2))
renderer.setSize(innerWidth, innerHeight)
renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure = 1.0
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap
document.body.style.margin = 0; document.body.appendChild(renderer.domElement)

const scene = new THREE.Scene(); scene.background = new THREE.Color('#e8e4dc')
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture
scene.environmentIntensity = 0.6                       // IBL is the fill; lights add direction
const camera = new THREE.PerspectiveCamera(35, innerWidth / innerHeight, 0.1, 100); camera.position.set(3, 1.6, 4.5)

// 3-point rig
const key = new THREE.DirectionalLight('#fff4e6', 2.2); key.position.set(3, 4, 3); key.castShadow = true
key.shadow.mapSize.set(1024, 1024); key.shadow.radius = 6; key.shadow.bias = -0.0005
const fill = new THREE.DirectionalLight('#cfe0ff', 0.6); fill.position.set(-4, 2, 2)
const rim = new THREE.DirectionalLight('#ffffff', 1.6); rim.position.set(-1, 3, -4)
scene.add(key, fill, rim)

// Contact shadow: invisible floor that only draws the shadow
const floor = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), new THREE.ShadowMaterial({ opacity: 0.25 }))
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor)

// Procedural product -> GLB bytes -> back
const pts = [[0, 0], [.55, 0], [.6, .1], [.6, 1.1], [.35, 1.5], [.2, 1.7], [.22, 2.0], [0, 2.0]].map(([x, y]) => new THREE.Vector2(x, y))
const bottle = new THREE.Mesh(new THREE.LatheGeometry(pts, 64), new THREE.MeshStandardMaterial({ color: '#1f6f5c', metalness: 0.1, roughness: 0.25 }))
bottle.name = 'bottle'
const glb = await new GLTFExporter().parseAsync(bottle, { binary: true })       // ArrayBuffer
const gltf = await new GLTFLoader().parseAsync(glb, '')
const product = gltf.scene
product.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true } })
scene.add(product)

const controls = new OrbitControls(camera, renderer.domElement)
controls.enableDamping = true; controls.dampingFactor = 0.06; controls.target.set(0, 1, 0)
controls.minDistance = 3; controls.maxDistance = 9; controls.maxPolarAngle = Math.PI / 2 - 0.05; controls.enablePan = false

let frames = 0
renderer.setAnimationLoop(() => { controls.update(); renderer.render(scene, camera); window.__frames = ++frames })
addEventListener('resize', () => { renderer.setSize(innerWidth, innerHeight); camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix() })
window.__renderer = renderer; window.__glbBytes = glb.byteLength; window.__loaded = product
```
<!-- check test=product: window.__frames > 1 && window.__glbBytes > 1000 && window.__loaded.children.length > 0 && window.__renderer.info.render.triangles > 100 -->

## 2. Scroll-driven camera on a CatmullRomCurve3 (tested)
Replace OrbitControls with a camera that rides a curve while the page scrolls. GSAP ScrollTrigger scrubs a single `progress` number; the render loop reads it. One scroll-owned value, no tweening of the camera itself, so Lenis or native scroll both work.
```html test=product-scroll
<div style="height:400vh"></div>
```
```js test=product-scroll
import * as THREE from 'three'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'
gsap.registerPlugin(ScrollTrigger)

const renderer = new THREE.WebGLRenderer({ antialias: true })
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(innerWidth, innerHeight)
renderer.toneMapping = THREE.ACESFilmicToneMapping
Object.assign(renderer.domElement.style, { position: 'fixed', inset: 0 }); document.body.appendChild(renderer.domElement)
const scene = new THREE.Scene(); scene.background = new THREE.Color('#10131a')
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture
const camera = new THREE.PerspectiveCamera(40, innerWidth / innerHeight, 0.1, 100)
const obj = new THREE.Mesh(new THREE.TorusKnotGeometry(0.8, 0.28, 220, 32), new THREE.MeshStandardMaterial({ color: '#c9a45c', metalness: 1, roughness: 0.22 }))
scene.add(obj)

const path = new THREE.CatmullRomCurve3([[4, 1, 5], [0, 2.5, 5], [-4, 1, 3], [-3, -1, -3], [3, 0, -4], [4, 1, 5]].map(a => new THREE.Vector3(...a)), true, 'centripetal')
const state = { p: 0 }
gsap.to(state, { p: 1, ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: 0.6 } })   // scrub: smoothing seconds

let frames = 0
renderer.setAnimationLoop(() => {
  camera.position.copy(path.getPointAt(state.p % 1)); camera.lookAt(0, 0, 0)
  renderer.render(scene, camera); window.__frames = ++frames
})
window.__state = state; window.__renderer = renderer
```
<!-- check test=product-scroll: (() => { scrollTo(0, 1500); return new Promise(r => setTimeout(() => r(window.__frames > 1 && window.__state.p > 0.05), 900)) })() -->

## 3. Loading a real GLB with Draco, KTX2, meshopt (untested: no GLB or decoders in the lab)
```js
// untested
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js'
import { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'

const draco = new DRACOLoader().setDecoderPath('https://www.gstatic.com/draco/versioned/decoders/1.5.7/')  // or self-host /draco/
const ktx2 = new KTX2Loader().setTranscoderPath('/basis/').detectSupport(renderer)   // copy three/examples/jsm/libs/basis
const loader = new GLTFLoader().setDRACOLoader(draco).setKTX2Loader(ktx2).setMeshoptDecoder(MeshoptDecoder)
const { scene: model } = await loader.loadAsync('/product.glb')
```
Pick one geometry codec: Draco (smallest, slower decode, geometry only) or meshopt (fast decode, good with gzip, also compresses animation). KTX2 (Basis) shrinks textures on the GPU, not just on the wire.

Compress with gltf-transform (CLI, `npm i -g @gltf-transform/cli`; untested here):
```
gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress webp --texture-size 2048
gltf-transform optimize in.glb out.glb --compress draco --texture-compress ktx2
```

## Premium settings
1. Light with the environment first (`environmentIntensity 0.5-1`), then add three directional lights: key (warm, 2-3, casts the shadow), fill (cool, about 25% of key), rim (behind, makes the silhouette pop).
2. Tone mapping: `AgXToneMapping` keeps saturated brand colours from clipping; `ACESFilmicToneMapping` is punchier and shifts hues. Set it on the renderer, and leave `outputColorSpace` at sRGB.
3. Soft contact shadow: `ShadowMaterial` opacity 0.2-0.3 with `shadow.radius 4-8` and `PCFSoftShadowMap`. For a blurred, baked look see the three.js `webgl_shadow_contact` example.
4. OrbitControls: damping 0.05-0.08, clamp polar angle above the floor, `enablePan: false`, set `minDistance` and `maxDistance`.
5. Scroll camera: `getPointAt` (even arc length), not `getPoint` (speed varies with control spacing); scrub 0.5-1 s so it trails the scroll.

## Perf budget
Draw calls under 30 (merge meshes, atlas materials); triangles 100-300k product, under 100k on mobile; textures 2048 (1024 mobile), KTX2 or WebP; one shadow-casting light with a 1024 map. DPR cap 2 (1.5 mobile). GLB under 3 MB after compression for a hero. Library: Three about 170 KB gz, loaders add 5-10 KB, Draco decoder about 70 KB gz (lazy, only when needed), KTX2 transcoder about 200 KB (lazy).

## prefers-reduced-motion
No scroll-scrubbed camera and no autorotate; show one fixed, well-chosen angle and keep orbit as user-driven only:
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
if (reduce) { camera.position.copy(path.getPointAt(0.12)); camera.lookAt(0, 0, 0); renderer.render(scene, camera) }
else { gsap.to(state, { p: 1, ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: 0.6 } }); renderer.setAnimationLoop(tick) }
```

## Mobile
Touch OrbitControls conflicts with page scroll: set `canvas.style.touchAction = 'pan-y'` and enable orbit only inside a "Tap to explore" mode, or limit to rotate on the model's own region. Drop the shadow map and use a baked blob texture; drop DPR to 1.5; load the smaller GLB (`matchMedia`) and the 1024 textures.

## Common mistakes
- Loading with no environment: metals render black.
- Setting `renderer.outputColorSpace` or colour textures wrong: colour maps need `texture.colorSpace = SRGBColorSpace`, data maps (normal, roughness) stay linear. GLTFLoader does this for you; hand-made textures do not.
- Draco and KTX2 decoder paths 404 in production (the loader fails silently into an empty scene).
- Two shadow-casting lights with large maps on a phone.
- Animating the camera in a ScrollTrigger callback and again in the render loop; own it in one place.
- Not disposing on teardown: traverse the model and call `geometry.dispose()`, each `material.dispose()` and every texture's `dispose()`.

Related: [webgl-hero.md](webgl-hero.md), [shaders-cookbook.md](shaders-cookbook.md), [smooth-scroll.md](smooth-scroll.md), [performance-for-wow.md](performance-for-wow.md).

Sources (2026-12-19): https://threejs.org/docs/#examples/en/loaders/GLTFLoader ; https://threejs.org/docs/#examples/en/exporters/GLTFExporter ; https://threejs.org/docs/#api/en/extras/curves/CatmullRomCurve3 ; https://gltf-transform.dev/cli ; https://gsap.com/docs/v3/Plugins/ScrollTrigger/ ; https://github.com/mrdoob/three.js/tree/dev/examples (webgl_shadow_contact).
