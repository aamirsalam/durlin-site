#!/usr/bin/env bash
# Builds index.html from page.html: inlines the fonts and the WhatsApp link. Run from this folder.
set -e; cd "$(dirname "$0")"
PY=$(command -v python3 || command -v python)  # Windows installs only "python"
"$PY" - <<'PY'
import base64
b = lambda p: base64.b64encode(open('fonts/' + p, 'rb').read()).decode()
r = lambda p: open(p, encoding='utf-8', newline='').read()
s = r('page.html')
for k, v in {
    '__F_POP6__': b('poppins-latin-600.woff2'),
    '__F_POP7__': b('poppins-latin-700.woff2'),
    '__F_INSTR__': b('instrument-sans-latin-wght-normal.woff2'),
    '__WA__': 'https://wa.me/919995110466',
}.items():
    assert k in s, k + ' missing from page.html'
    s = s.replace(k, v)
open('index.html', 'w', encoding='utf-8', newline='').write(s)
PY
echo "Built index.html"
