# Draws the Durlin icons and link preview images. Needs Pillow, and static Archivo TTFs in /tmp/og made from
# engineering-site/fonts/archivo-latin-wdth-normal.woff2 with fontTools (wght 800/wdth 125, 400, 600).
# Run: python3 brand/make_images.py <out-dir>
import math, sys
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]
F = '/tmp/og/'
INK, PAPER, PAPER3, COBALT, CORAL = '#14161f', '#f6f2ec', '#fffdf8', '#2f49ad', '#e8633c'
BUTTER, MINT, SKY, PEACH, MUTED = '#f6d878', '#bfe5cc', '#c9d8fb', '#f9cdb9', '#555866'

def arc(a0, a1, n=64):
    return [(30 + 24*math.cos(math.radians(a0 + (a1-a0)*i/n)), 30 + 24*math.sin(math.radians(a0 + (a1-a0)*i/n))) for i in range(n+1)]
a1 = math.degrees(math.atan2(-10, 21.8)); a2 = math.degrees(math.atan2(-7, 22.96))
SHAPES = [
    (COBALT, [(8, 6), (30, 6)] + arc(-90, a1)[1:] + [(8, 20)]),
    (CORAL,  [(14, 23)] + arc(a2, -a2) + [(14, 37)]),
    (COBALT, [(8, 40)] + arc(-a1, 90) + [(8, 54)]),
]

def mark(draw, cx, cy, scale):
    for col, pts in SHAPES:
        draw.polygon([(cx + (x-31)*scale, cy + (y-30)*scale) for x, y in pts], fill=col)

def icon(size, bg=PAPER, fill_ratio=0.75):
    ss = 8; S = size*ss
    im = Image.new('RGBA', (S, S), bg or (0, 0, 0, 0))
    mark(ImageDraw.Draw(im), S/2, S/2, S/64*fill_ratio)
    return im.resize((size, size), Image.LANCZOS)

for s in (48, 96, 192, 512):
    icon(s).save(f'{OUT}/icon-{s}.png')
icon(180).save(f'{OUT}/apple-touch-icon.png')
icon(512, fill_ratio=0.85).save(f'{OUT}/logo.png')
icon(512, bg=None, fill_ratio=1.25).save(f'{OUT}/logo-transparent.png')  # email signatures
icon(48).save(f'{OUT}/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])

def font(name, size): return ImageFont.truetype(F + f'archivo-{name}.ttf', size)

def card(d, x, y, w, h, fill, r=22, shadow=10, outline=4):
    d.rounded_rectangle((x+shadow, y+shadow, x+w+shadow, y+h+shadow), r, fill=INK)
    d.rounded_rectangle((x, y, x+w, y+h), r, fill=fill, outline=INK, width=outline)

def wrap(d, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def base(headline, sub):
    im = Image.new('RGB', (1200, 630), PAPER); d = ImageDraw.Draw(im)
    mark(d, 78, 70, 0.9); d.text((116, 70), 'Durlin', font=font('black', 40), fill=INK, anchor='lm')
    d.text((1140, 70), 'durlin.app', font=font('semi', 26), fill=MUTED, anchor='rm')
    d.line((0, 126, 1200, 126), fill=INK, width=4)
    hf = font('black', 66); y = 172
    for line in wrap(d, headline, hf, 600):
        d.text((56, y), line, font=hf, fill=INK); y += 76
    y += 22
    for line in wrap(d, sub, font('reg', 28), 560):
        d.text((56, y), line, font=font('reg', 28), fill='#3a3d4a'); y += 40
    return im, d

im, d = base('We take the manual work out of your operations.',
             'Software that handles invoices, reports and document search, built and run by our engineers.')
card(d, 720, 186, 420, 330, PAPER3)
d.text((752, 224), 'Invoices', font=font('black', 30), fill=INK)
d.rounded_rectangle((1018, 222, 1110, 256), 17, fill=BUTTER, outline=INK, width=3)
d.text((1064, 239), 'Sample', font=font('semi', 18), fill=INK, anchor='mm')
rows = [('Read 42 invoices', 'Done', MINT), ('Matched to orders', '39', SKY), ('Posted to accounts', 'Done', MINT), ('Price gaps found', '3 for review', PEACH)]
y = 282
for label, val, col in rows:
    d.text((752, y+19), label, font=font('reg', 24), fill=INK, anchor='lm')
    tw = d.textlength(val, font=font('semi', 20)) + 28
    d.rounded_rectangle((1108-tw, y+2, 1108, y+36), 17, fill=col, outline=INK, width=3)
    d.text((1108-tw/2, y+19), val, font=font('semi', 20), fill=INK, anchor='mm')
    y += 56
im.save(f'{OUT}/og-home.png', optimize=True)

im, d = base('Products we built and run.',
             'Dashboards with an assistant that answers from your figures, academy management, and a WhatsApp assistant.')
for i, (name, desc, col) in enumerate([('Pulse BI', 'Sales, margin and stock on one screen', BUTTER),
                                       ('ClassHQ', 'Attendance, fees and reminders', MINT),
                                       ('Aisle', 'WhatsApp answers from your catalogue', SKY)]):
    x, y = 700, 176 + i*134
    card(d, x, y, 440, 104, col)
    d.text((x+28, y+34), name, font=font('black', 32), fill=INK, anchor='lm')
    d.text((x+28, y+74), desc, font=font('reg', 21), fill=INK, anchor='lm')
im.save(f'{OUT}/og-products.png', optimize=True)
print('ok')
