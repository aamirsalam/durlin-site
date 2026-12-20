"""Builds dist/ for Cloudflare.

site.json:
  "sites"    every site, each published at https://durlin.app/<key>/ (hidden from search)
  "home"     the key shown at https://durlin.app/
  "products" the key that /products redirects to (the studio site's "Product details" link)

To swap a site, point a key at another folder in "sites", or point "home" or "products"
at another key, then push.
"""
import json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
cfg = json.load(open('site.json', encoding='utf-8'))
sites = cfg['sites']
for key in ('home', 'products'):
    if cfg[key] not in sites:
        sys.exit(f'site.json: "{key}" is "{cfg[key]}", which is not in "sites"')
bash = shutil.which('bash')
BASE = 'https://durlin.app/'

def build(folder):
    if bash and os.path.exists(os.path.join(folder, 'build.sh')):
        # UTF-8 mode: Windows Python otherwise reads the pages as cp1252 and fails.
        subprocess.run([bash, os.path.join(folder, 'build.sh')], check=True, env={**os.environ, 'PYTHONUTF8': '1'})
    if not os.path.exists(os.path.join(folder, 'index.html')):
        sys.exit(f'{folder} has no index.html')

def copy_site(folder, dest, url):
    os.makedirs(dest, exist_ok=True)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    # Each copy names its own address, so share cards and canonicals match where it is served.
    html = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\g<1>' + url, html)
    html = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + url, html)
    html = re.sub(r'(<meta property="og:image" content=")[^"]*og\.png', r'\g<1>' + url + 'og.png', html)
    # Google only shows favicons it can fetch as files, not the inline one used for local previews.
    html = re.sub(r'<link rel="icon" href="data:[^"]*">', '<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
                  '<link rel="icon" href="/favicon.svg" type="image/svg+xml">', html)
    open(os.path.join(dest, 'index.html'), 'w', encoding='utf-8', newline='').write(html)
    for extra in ('img', 'og.png', 'durlin-company-profile.pdf'):
        src = os.path.join(folder, extra)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dest, extra), dirs_exist_ok=True)
        elif os.path.isfile(src):
            shutil.copy(src, dest)

shutil.rmtree('dist', ignore_errors=True)
for folder in dict.fromkeys(sites.values()):
    build(folder)

copy_site(sites[cfg['home']], 'dist', BASE)
for key, folder in sites.items():
    copy_site(folder, f'dist/{key}', f'{BASE}{key}/')

for f in ('brand/favicon.ico', 'brand/favicon.svg', '404.html'):
    shutil.copy(f, 'dist')

# The /siteN copies are options to compare, so search engines index only the home page
# and the live products page.
headers = open('_headers', encoding='utf-8').read().rstrip() + '\n'
headers += ''.join(f'\n/{key}/*\n  X-Robots-Tag: noindex\n' for key in sites if key != cfg['products'])
open('dist/_headers', 'w', encoding='utf-8').write(headers)

redirects = [f'/products /{cfg["products"]}/ 302', f'/products/* /{cfg["products"]}/ 302']
for key, folder in sites.items():  # links shared before the switch to /siteN
    name = os.path.basename(folder)  # Cloudflare's /* needs at least one character, so the bare folder gets its own rule
    redirects += [f'/preview/{name} /{key}/ 301', f'/preview/{name}/ /{key}/ 301', f'/preview/{name}/* /{key}/ 301']
redirects.append('/preview/* / 302')
open('dist/_redirects', 'w').write('\n'.join(redirects) + '\n')

open('dist/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open('dist/sitemap.xml', 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    f'<url><loc>{BASE}</loc></url><url><loc>{BASE}{cfg["products"]}/</loc></url></urlset>\n')
print('dist/ ready: / = ' + cfg['home'] + ', /products -> ' + cfg['products'] + ', '
      + ', '.join(f'/{k} = {v}' for k, v in sites.items()))
