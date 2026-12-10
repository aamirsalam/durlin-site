#!/usr/bin/env bash
# Builds index.html from page.html: inlines tokens.css, base.css, fonts, WhatsApp link and tick icon. Run from this folder.
set -e; cd "$(dirname "$0")"
PY=$(command -v python3 || command -v python)  # Windows installs only "python"
"$PY" - <<'PY'
import base64
b=lambda p: base64.b64encode(open('fonts/'+p,'rb').read()).decode()
s=open('page.html').read()
WA='https://wa.me/919995110466?text=Hi%20Durlin%2C%20I%E2%80%99d%20like%20a%20product%20demo.'
TICK='<svg viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="10" fill="currentColor" opacity="0.14"/><path d="M6.5 11.5l3 3 6-6.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
s=s.replace('__TOKENS__',open('tokens.css').read()).replace('__BASE__',open('base.css').read()).replace('__WA__',WA).replace('__TICK__',TICK)
s=s.replace('__F_SCHIB__',b('schibsted-grotesk-latin-wght-normal.woff2')).replace('__F_INSTR__',b('instrument-sans-latin-wght-normal.woff2'))
open('index.html','w').write(s)
PY
echo "Built index.html"
