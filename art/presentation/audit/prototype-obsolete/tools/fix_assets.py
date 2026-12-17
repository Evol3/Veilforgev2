"""Stagehand asset fixes. Never touches the originals; writes copies under art/presentation/assets/.

  python art/presentation/tools/fix_assets.py portraits   # F06: pad + fade the 4 portraits cut at the top edge
  python art/presentation/tools/fix_assets.py defringe    # F09/F10: defringe, despeck and alpha-bleed the old battle sheets
  python art/presentation/tools/fix_assets.py defringe --src art/character-designs/cast-revamp/<id>/frames  # any folder of PNGs

Portrait fix is honest padding, NOT recovered art: the top of the source is extended with a blurred mirror of the
top rows that fades into --color-ink (#07080c). The cut horns/ears/hat stay cut; they now dissolve into the dark
instead of ending on a hard edge. Those four are flagged for a redraw with headroom (framing.json: redraw=true)."""
import argparse, glob, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(__file__))
from common import *

ASSETS = os.path.join(PRES, 'assets')
INK = np.array([7, 8, 12], float)
CUT = ['brine', 'lunette', 'vorr', 'ylva']
PAD_FRAC = 0.12  # 12% of source height added on top

def pad_portrait(cid):
    src = PORTRAIT.format(id=cid)
    im = np.asarray(Image.open(src).convert('RGB')).astype(float)
    H, W = im.shape[:2]; pad = int(round(PAD_FRAC * H))
    strip = im[:pad][::-1]  # mirror of the top rows
    ext = np.asarray(Image.fromarray(strip.astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))).astype(float)
    # fade to ink: 0 at the seam (keeps colour continuity) -> 1 at the very top
    t = (1 - np.arange(pad)[::-1] / pad)[:, None, None]  # row 0 (top) = 1, last row = ~0
    k = np.clip(t ** 0.8 * 1.15, 0, 1)
    ext = ext * (1 - k) + INK * k
    out = np.concatenate([ext, im], 0)
    # soften the seam over 10 rows
    for i in range(10):
        a = (i + 1) / 11; out[pad + i] = out[pad + i] * a + out[pad - 1] * (1 - a)
    os.makedirs(os.path.join(ASSETS, 'portraits'), exist_ok=True)
    dst = os.path.join(ASSETS, 'portraits', f'{cid}.jpg')
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(dst, quality=90, optimize=True)
    print(f'{cid}: {W}x{H} -> {W}x{H + pad} (pad_top {pad}px) {rel(dst)}')
    return {'id': cid, 'path': rel(dst), 'source': rel(src), 'size': [W, H + pad], 'pad_top': pad}

def magenta(rgb):
    # chroma-key leftovers are hot magenta/pink with almost no green. Purple/lilac art (Nyxara's crystals, Lunette's
    # pink dress) keeps much more green, so it is not touched. Checked on previews/defringe-zoom-before-after.png.
    r, g, b = rgb[..., 0].astype(int), rgb[..., 1].astype(int), rgb[..., 2].astype(int)
    return (r > 120) & (b > 90) & (g * 100 < 55 * np.minimum(r, b))

def clean_rgba(a, speck=12):
    """Returns cleaned RGBA uint8 + stats. a = RGBA uint8."""
    a = a.copy(); al = a[..., 3]; rgb = a[..., :3]
    st = {}
    # 1) despeck: opaque islands of <= speck px
    lab, n = ndi.label(al > 16, structure=np.ones((3, 3)))
    sizes = ndi.sum(np.ones_like(al), lab, range(1, n + 1)) if n else np.array([])
    small = np.isin(lab, np.nonzero(sizes <= speck)[0] + 1) if n else np.zeros_like(al, bool)
    st['specks_removed_px'] = int(small.sum()); a[small] = 0
    al = a[..., 3]
    # 2) defringe: magenta pixels in the edge band (semi-transparent, or opaque within 2 px of transparency)
    near_clear = ndi.binary_dilation(al <= 16, iterations=2)
    band = (al > 0) & ((al < 250) | near_clear)
    bad = band & magenta(rgb)
    st['magenta_edge_before'] = int(bad.sum())
    good = (al >= 250) & ~magenta(rgb) & ~bad
    if good.any():
        dist, (iy, ix) = ndi.distance_transform_edt(~good, return_indices=True)
        bad &= dist <= 4  # only recolour from a nearby clean pixel; far-away colours would change the art
        a[..., :3][bad] = rgb[iy[bad], ix[bad]]
        # 3) alpha bleed: give fully transparent pixels the nearest opaque colour (no dark/pink halo when filtered)
        clear = a[..., 3] == 0
        a[..., :3][clear] = a[..., :3][iy[clear], ix[clear]]
    st['magenta_edge_after'] = int((((a[..., 3] > 0) & ((a[..., 3] < 250) | near_clear)) & magenta(a[..., :3])).sum())
    return a, st

def defringe(src_glob, out_root):
    rep = []
    for f in sorted(glob.glob(src_glob)):
        if os.sep + 'fx' + os.sep in f: continue
        a = np.asarray(Image.open(f).convert('RGBA'))
        b, st = clean_rgba(a)
        dst = os.path.join(out_root, os.path.relpath(f, os.path.commonpath([os.path.dirname(src_glob.split('*')[0]) + os.sep, f])))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        Image.fromarray(b, 'RGBA').save(dst, optimize=True)
        st.update({'path': rel(dst), 'source': rel(f), 'size': [a.shape[1], a.shape[0]]}); rep.append(st)
        if st['specks_removed_px'] or st['magenta_edge_before']:
            print(f"{rel(f)}: specks -{st['specks_removed_px']}px, magenta edge {st['magenta_edge_before']} -> {st['magenta_edge_after']}")
    return rep

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('what', choices=['portraits', 'defringe']); ap.add_argument('--src')
    a = ap.parse_args()
    if a.what == 'portraits':
        save_json(os.path.join(ASSETS, 'portraits', 'portraits.json'), {'_note': 'Padded copies of portraits whose art is cut at the top edge (F06). Padding is generated, not recovered art: redraw needed.', 'items': [pad_portrait(c) for c in CUT]})
    else:
        if a.src:
            rep = defringe(os.path.join(ROOT, a.src, '**', '*.png'), os.path.join(ASSETS, 'defringed', os.path.basename(a.src.rstrip('/'))))
        else:
            rep = defringe(os.path.join(OLD_SHEETS, '*', '*', 'sheet-transparent.png'), os.path.join(ASSETS, 'sprites-defringed'))
            save_json(os.path.join(ASSETS, 'sprites-defringed', 'report.json'), {'_note': 'Defringed/despecked copies of public/veilforge/sprites/<id>/<pose>/sheet-transparent.png (F09/F10). Originals untouched.', 'items': rep})

if __name__ == '__main__':
    main()
