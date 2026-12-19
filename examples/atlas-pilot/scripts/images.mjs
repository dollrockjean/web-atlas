// Plates: art-src/*.png -> public/plates/<name>-<w>.avif|webp (synthetic key art, provenance in art-src/GENERATED.md)
import sharp from 'sharp'
import { mkdirSync, existsSync } from 'node:fs'
mkdirSync('public/plates', { recursive: true })
for (const n of ['salt-choir', 'undertow-hours', 'fen-lantern']) {
  for (const w of [720, 1344]) {
    const base = `public/plates/${n}-${w}`
    if (existsSync(base + '.avif')) continue
    const img = sharp(`art-src/${n}.png`).resize({ width: w })
    await img.clone().avif({ quality: 50, effort: 6 }).toFile(base + '.avif')
    await img.clone().webp({ quality: 72 }).toFile(base + '.webp')
  }
}
console.log('plates ok')
