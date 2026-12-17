#!/usr/bin/env bash
# Builds index.html from page.html: inlines the fonts, the Instagram QR code and the WhatsApp link. Run from this folder.
set -e; cd "$(dirname "$0")"
PY=$(command -v python3 || command -v python)  # Windows installs only "python"
"$PY" - <<'PY'
import base64
b = lambda p: base64.b64encode(open('fonts/' + p, 'rb').read()).decode()
s = open('page.html', encoding='utf-8', newline='').read()
for k, v in {
    '__F_SG__': b('space-grotesk-latin-wght.woff2'),
    '__F_MR__': b('manrope-latin-wght.woff2'),
    '__F_AR__': b('archivo-latin-wdth-normal.woff2'),
    '__QR__': open('qr-path.txt', encoding='utf-8').read().strip(),  # https://www.instagram.com/durlinhq/, made with segno
    '__WA__': 'https://wa.me/919995110466',
}.items():
    assert k in s, k + ' missing from page.html'
    s = s.replace(k, v)
open('index.html', 'w', encoding='utf-8', newline='').write(s)
PY
echo "Built index.html"
