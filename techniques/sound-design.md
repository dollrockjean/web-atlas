# Sound design (optional)

What: small, opt-in audio for immersive sites: a UI tick and a quiet ambient bed. Default OFF, always one click to mute. Audio is garnish; never required to understand the page. Ethics and motion rules: [../../ui-rules.md](../../ui-rules.md).

Seen on: Active Theory, Resn, Immersive Garden (sound toggles on WebGL showcases). Names only.

## Unlock, tick, mute (tested)
Browsers block audio until a user gesture (autoplay policy), so create the `AudioContext` lazily on the first click of the sound toggle and `resume()` it there. Mute state persists in `localStorage`; the default is off.
```html test=snd-basic
<button id="snd" aria-pressed="false">Sound: off</button>
```
```js test=snd-basic
let ctx, master, on = false   // never autostart; a saved '1' only pre-labels the toggle, sound waits for a click
const btn = document.getElementById('snd')
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
function init() {
  if (ctx) return
  ctx = new AudioContext(); master = ctx.createGain(); master.gain.value = 0; master.connect(ctx.destination)
}
export function tick(freq = 1800) {
  if (!ctx || !on) return
  const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime
  o.type = 'sine'; o.frequency.value = freq
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(0.08, t + 0.003); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.06)
  o.connect(g).connect(master); o.start(t); o.stop(t + 0.07)
}
async function set(v) {
  on = v; init(); await ctx.resume()
  master.gain.cancelScheduledValues(ctx.currentTime)
  master.gain.linearRampToValueAtTime(v ? 0.6 : 0, ctx.currentTime + 0.4)   // fade, never click
  btn.setAttribute('aria-pressed', v); btn.textContent = 'Sound: ' + (v ? 'on' : 'off')
  localStorage.setItem('sound', v ? '1' : '0')
}
btn.addEventListener('click', () => set(!on))
document.addEventListener('pointerenter', e => { if (e.target.closest?.('a,button')) tick() }, true)
window.__snd = { set, state: () => on, reduce }
```
<!-- check test=snd-basic: window.__snd.state() === false && document.getElementById('snd').getAttribute('aria-pressed') === 'false' -->

Ambient loop: decode one 30-60 s seamless file into an `AudioBufferSourceNode` with `loop = true`, route through its own `GainNode`, fade in over 2 s only after the toggle is on, and pause with the tab (`visibilitychange` -> `ctx.suspend()`). Saved preference: on a return visit show the toggle state but still wait for a click before sounding.

## Premium settings
1. Tick: sine 1500-2400 Hz, 60 ms, peak gain 0.05-0.1, 3 ms attack.
2. Master gain 0.5-0.6; ambient bed at -24 to -18 dB relative to it; loudness never above -20 LUFS.
3. Fades 0.4 s for mute, 2 s for ambient; never hard-cut.
4. Cap triggers: at most 1 tick per 80 ms (throttle hover storms).
5. Format: Opus/AAC or MP3 128 kbps for loops, under 400 KB; audio sprite (one file, offsets) for several UI sounds.

## Perf budget
Oscillator ticks cost nothing to download; ambient file under 400 KB, lazy-fetched after the first unmute. Close or suspend the context when muted for long periods to save battery.

## prefers-reduced-motion and contrast
Reduced motion does not mean silence, but start with sound off regardless and skip hover ticks when `reduce` is set. Provide a visible, keyboard-reachable toggle with a text state (not icon alone) and `aria-pressed`. No information may be audio-only.

## Mobile
iOS needs the first sound inside a touch handler; the ringer switch may silence Web Audio. Skip hover ticks on touch (no hover); tick on tap only.

## Common mistakes
- Creating `AudioContext` on load: it starts `suspended` and logs a warning.
- Autoplaying with sound: blocked and hostile.
- Persisting "on" and sounding on page load; wait for a gesture.
- Ramping `gain` to exactly 0 with exponential (throws): use 0.0001.

Howler.js (MIT, howlerjs.com) wraps unlock, sprites and fallbacks if you need many sounds or old Safari; for one tick and one loop plain Web Audio is smaller. Related: [smooth-scroll.md](smooth-scroll.md), [scroll-animation.md](scroll-animation.md), [../../ui-rules.md](../../ui-rules.md), [../../color-type.md](../../color-type.md).
Sources (2026-12-19): https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices, https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay, https://github.com/goldfire/howler.js.
