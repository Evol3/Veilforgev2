"""Transparent 1344x768 name-card overlay for the intro card reveal.
usage: python make_namecard.py "SAEKA DE COLMILLO" "Moonfang Huntress" UR "#2ee6c8" out.png [fontdir]"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
name, title, rarity, col, out = sys.argv[1:6]
fd = sys.argv[6] if len(sys.argv) > 6 else None
W, H = 1344, 768
def font(cands, size):
    for c in cands:
        for d in ([fd] if fd else []) + ['/usr/share/fonts/truetype/google-fonts/ofl/montserrat', '/usr/share/fonts/truetype/google-fonts/ofl/cardo', 'C:/Windows/Fonts']:
            p = os.path.join(d, c)
            if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
FN = font(['Montserrat[wght].ttf', 'Montserrat-ExtraBold.ttf', 'arialbd.ttf'], 74)
try: FN.set_variation_by_name('ExtraBold')
except Exception: pass
FT = font(['Cardo-Italic.ttf', 'Cardo-Regular.ttf', 'georgiai.ttf'], 34)
FR = font(['Montserrat[wght].ttf', 'arialbd.ttf'], 40)
try: FR.set_variation_by_name('Black')
except Exception: pass
c = tuple(int(col.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
gold = (226, 190, 110)
img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
# dark band, lower left, fading right
band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
for x in range(W):
    a = int(185 * max(0, 1 - x / 980) ** 1.2)
    bd.line([(x, 520), (x, 700)], fill=(6, 8, 18, a))
img = Image.alpha_composite(img, band.filter(ImageFilter.GaussianBlur(6)))
d = ImageDraw.Draw(img)
# glow name
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
gd.text((86, 560), name, font=FN, fill=c + (230,))
img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(img)
d.text((86, 560), name, font=FN, fill=(248, 246, 240, 255))
d.line([(88, 648), (88 + d.textlength(name, font=FN), 648)], fill=gold + (255,), width=3)
d.text((90, 658), title, font=FT, fill=gold + (255,))
# rarity badge
bx, by = 88, 496
d.rounded_rectangle([bx, by, bx + 96, by + 52], radius=10, fill=(10, 12, 24, 220), outline=gold + (255,), width=3)
d.text((bx + 48, by + 26), rarity, font=FR, fill=c + (255,), anchor='mm')
stars = {'R': 3, 'SR': 4, 'SSR': 5, 'UR': 6, 'LR': 7}.get(rarity.upper(), 5)
for i in range(stars):
    x0 = bx + 116 + i * 30; cy = by + 26
    pts = []
    import math
    for k in range(10):
        r = 12 if k % 2 == 0 else 5
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((x0 + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=gold + (255,))
img.save(out)
print('saved', out)
