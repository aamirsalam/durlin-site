#!/usr/bin/env bash
# Builds index.html from page.html by inlining the Archivo font. Run from this folder.
set -e; cd "$(dirname "$0")"
python3 -c "
import base64
f=base64.b64encode(open('fonts/archivo-latin-wdth-normal.woff2','rb').read()).decode()
open('index.html','w').write(open('page.html').read().replace('__FONT__',f))"
echo "Built index.html"
