import { defineConfig } from 'vite'
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'

// Inline the generated chart SVG wherever a page has <!--CHART-->
const chart = () => ({
  name: 'inline-chart',
  transformIndexHtml: (html) => html.replace('<!--CHART-->', readFileSync('src/chart.svg', 'utf8')),
})

// Inline the (small) stylesheet so nothing blocks first paint
const inlineCss = () => ({
  name: 'inline-css', apply: 'build', enforce: 'post',
  generateBundle(_, bundle) {
    const css = Object.values(bundle).filter((f) => f.fileName.endsWith('.css'))
    for (const f of Object.values(bundle)) {
      if (!f.fileName.endsWith('.html')) continue
      let html = String(f.source)
      for (const c of css) html = html.replace(new RegExp(`<link rel="stylesheet"[^>]*href="/${c.fileName}"[^>]*>`), `<style>${c.source}</style>`)
      f.source = html
    }
  },
})

export default defineConfig({
  plugins: [chart(), inlineCss()],
  build: {
    target: 'es2020',
    rollupOptions: { input: { main: resolve('index.html'), credits: resolve('credits.html'), notfound: resolve('404.html') } },
  },
})
