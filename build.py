"""Builds dist/ for Cloudflare.

site.json picks which folder is live:
  "home"     -> https://durlin.app/
  "products" -> https://durlin.app/products/
Every folder in "previews" is also published at /preview/<name>/ (hidden from search),
so you can compare options on the real domain. To switch, edit site.json and push.
"""
import json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
cfg = json.load(open('site.json', encoding='utf-8'))
bash = shutil.which('bash')

def build(folder):
    if bash and os.path.exists(os.path.join(folder, 'build.sh')):
        subprocess.run([bash, os.path.join(folder, 'build.sh')], check=True)
    if not os.path.exists(os.path.join(folder, 'index.html')):
        sys.exit(f'{folder} has no index.html')

def copy_site(folder, dest):
    os.makedirs(dest, exist_ok=True)
    shutil.copy(os.path.join(folder, 'index.html'), dest)
    for extra in ('img', 'og.png'):
        src = os.path.join(folder, extra)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dest, extra), dirs_exist_ok=True)
        elif os.path.isfile(src):
            shutil.copy(src, dest)

shutil.rmtree('dist', ignore_errors=True)
folders = list(dict.fromkeys([cfg['home'], cfg['products'], *cfg.get('previews', [])]))
for f in folders:
    build(f)

copy_site(cfg['home'], 'dist')
copy_site(cfg['products'], 'dist/products')

links = []
for f in cfg.get('previews', []):
    name = os.path.basename(f)
    copy_site(f, f'dist/preview/{name}')
    tag = ' (live at /)' if f == cfg['home'] else ' (live at /products/)' if f == cfg['products'] else ''
    links.append(f'<li><a href="/preview/{name}/">{name}</a>{tag}</li>')

open('dist/preview/index.html', 'w', encoding='utf-8').write(
    '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex">'
    '<title>Durlin previews</title><body style="font:18px/1.6 system-ui;padding:40px">'
    '<h1>Site options</h1><ul>' + ''.join(links) + '</ul>'
    '<p>Change site.json to choose what is live.</p>')
shutil.copy('_headers', 'dist/_headers')
open('dist/robots.txt', 'w').write('User-agent: *\nDisallow: /preview/\nSitemap: https://durlin.app/sitemap.xml\n')
open('dist/sitemap.xml', 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    '<url><loc>https://durlin.app/</loc></url><url><loc>https://durlin.app/products/</loc></url></urlset>\n')
print(f"dist/ ready: home={cfg['home']}, products={cfg['products']}, {len(links)} previews")
