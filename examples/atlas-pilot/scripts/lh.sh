#!/bin/sh
# Lighthouse against an already-running headless Edge on port 9333 (chrome-launcher cannot start Edge on this PC).
# Usage: sh scripts/lh.sh [url] [mobile|desktop]
URL=${1:-http://localhost:4173/}
FF=${2:-mobile}
EXTRA=""
[ "$FF" = desktop ] && EXTRA="--preset=desktop"
npx -y lighthouse@12 "$URL" --port=${PORT:-9334} --form-factor=$FF $EXTRA --only-categories=performance,accessibility,best-practices,seo --output=json --output-path=lh-$FF.json --quiet
node -e "
const r=require('./lh-$FF.json');const c=r.categories;console.log('$FF', Object.keys(c).map(k=>k+' '+Math.round(c[k].score*100)).join(' | '));
for(const a of ['largest-contentful-paint','cumulative-layout-shift','total-blocking-time','first-contentful-paint','speed-index'])console.log(' ',a,r.audits[a].displayValue);
for(const [k,a] of Object.entries(r.audits)) if(a.score!==null&&a.score<0.9&&!['informative','manual','notApplicable'].includes(a.scoreDisplayMode)) console.log('  FAIL',k,a.score,a.displayValue||'')"
