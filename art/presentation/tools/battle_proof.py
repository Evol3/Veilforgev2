"""Battle layout proof for the live game (answer to G5 in docs/messages/to-grok.md).
Draws where FORM (veilforge-game/src/view/fight.js:4) puts each fighter, the typical sprite body box (median of the
256x192 sheets in dist/art), the HP bar + element chip box (fight.js:40 and :65, y - size*62) and the bottom panel,
over real screenshots, and marks every bar that crosses a back-row body in red.
usage: python art/presentation/tools/battle_proof.py <shots dir> <out.png> <W> <H> <before.png> [after.png] [--after-front-dy -25 --after-bars-under-feet]
"""
import os, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from common import PRES, save_json
from live_common import form, decode, hi_ids

MED_W, MED_HEAD, PANEL = 123, 147, {390: 674, 360: 657}   # px in a 256x192 cell; panel top in stage units (measured)

def size(y): return 3.1 + y * .0017                   # fight.js:13
def k(y): return 112 * size(y) / 256                   # stage units per 256-cell pixel

def layout(W, n_me=5, n_foe=3, front_dy=0, under=False):
    F = form(); out = []
    for side, n in ((0, n_me), (1, n_foe)):
        for i, (a, y) in enumerate(F[str(n)]):
            y2 = y + front_dy if y >= 600 else y
            x = (1 - a if side else a) * W; s = size(y2)
            body = [x - MED_W / 2 * k(y2), y2 - MED_HEAD * k(y2), x + MED_W / 2 * k(y2), y2]
            by = (y2 + 18) if (under and y2 >= 575) else y2 - s * 62
            bar = [x - s * 18 - 17 * 900 / 390, by - 4, x + s * 18, by + 9]
            out.append(dict(side=side, i=i, front=y >= 600, x=x, y=y2, body=body, bar=bar))
    return out

def hits(L):
    res = []
    for f in L:
        for b in L:
            if f is b or f['side'] != b['side'] or not f['front'] or b['front']: continue
            r = [max(f['bar'][0], b['body'][0]), max(f['bar'][1], b['body'][1]), min(f['bar'][2], b['body'][2]), min(f['bar'][3], b['body'][3])]
            if r[2] > r[0] and r[3] > r[1]: res.append(r)
    return res

def draw(img, L, H, label, panel):
    im = img.convert('RGB'); d = ImageDraw.Draw(im, 'RGBA'); s = H / 900
    for f in L:
        if not f['front']: d.rectangle([v * s for v in f['body']], outline=(0, 220, 255, 255), width=1)
        d.rectangle([v * s for v in f['bar']], outline=(255, 230, 0, 255), width=1)
    for r in hits(L): d.rectangle([v * s for v in r], fill=(255, 0, 0, 120), outline=(255, 0, 0, 255), width=2)
    d.line([0, panel * s, im.size[0], panel * s], fill=(255, 0, 255, 255), width=1)
    d.rectangle([0, 0, im.size[0], 16], fill=(0, 0, 0, 190)); d.text((4, 2), label, fill=(255, 255, 0))
    return im

def main():
    shots, out, W, H, before = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    after = sys.argv[6] if len(sys.argv) > 6 and not sys.argv[6].startswith('--') else None
    GW = 900 * W / H; panel = PANEL[H]
    Lb = layout(GW); La = layout(GW, front_dy=-25, under=True)
    hb, ha = hits(Lb), hits(La)
    feet_gap = panel - 640
    ims = [draw(Image.open(os.path.join(shots, before)), Lb, H, f'NOW {W}x{H}: {len(hb)} bars cross back-row bodies (red). cyan=back-row body, yellow=bar+chip, magenta=panel top ({feet_gap} units below front feet)', panel)]
    if after:
        ims.append(draw(Image.open(os.path.join(shots, after)), La, H, f'PROPOSED {W}x{H}: front row 25 units up, its bars under the feet: {len(ha)} crossings', panel))
    o = Image.new('RGB', (W, sum(i.size[1] for i in ims) + 4 * (len(ims) - 1)), (0, 0, 0)); y = 0
    for i in ims: o.paste(i, (0, y)); y += i.size[1] + 4
    o.save(out, optimize=True)
    rep = dict(viewport=[W, H], stage_W=round(GW), front_spacing_units=round(.155 * GW), back_to_front_offset_units=round(.075 * GW),
               max_idle_width_px_256_before_touching=round(.155 * GW / k(640)), panel_top_units=panel, front_feet_to_panel_units=feet_gap,
               crossings_now=len(hb), crossings_proposed=len(ha))
    print(json.dumps(rep)); return rep

if __name__ == '__main__':
    main()
