"""Locate eyes and mouth inside a known face box on transparent standing art (cast-revamp pixel.png).
Heuristic, not ML: skin colour = median of the cheek/nose area; eyes = the two largest non-skin blobs in the
eye band that sit left/right of the face centre at a similar height; mouth = darkest small blob below the nose.
Every result carries a 'confidence'; animate.py only bakes a blink/mouth when confidence is ok or a manual box exists
in feature_overrides.json. Check tools output contact sheets (previews/feature-check.png) before trusting it."""
import numpy as np
from scipy import ndimage as ndi

def _skin(rgb, a, fx, fy, fw, fh):
    y0, y1 = int(fy + 0.62 * fh), int(fy + 0.82 * fh)
    x0, x1 = int(fx + 0.30 * fw), int(fx + 0.70 * fw)
    reg = rgb[y0:y1, x0:x1].reshape(-1, 3); al = a[y0:y1, x0:x1].reshape(-1)
    reg = reg[al > 200]
    if len(reg) == 0:
        return None
    # skin = the most common bright-ish colour cluster: take median of the upper 60% by luminance
    lum = reg @ np.array([0.299, 0.587, 0.114])
    keep = reg[lum >= np.percentile(lum, 40)]
    return np.median(keep, axis=0)

def find_features(rgba, face):
    rgb = rgba[..., :3].astype(float); a = rgba[..., 3]
    fx, fy, fw, fh = face
    skin = _skin(rgb, a, fx, fy, fw, fh)
    res = {'skin': None if skin is None else [int(v) for v in skin], 'eyes': [], 'mouth': None, 'confidence': 'none'}
    if skin is None:
        return res
    dist = np.sqrt(((rgb - skin) ** 2).sum(-1))
    by0, by1 = int(fy + 0.30 * fh), int(fy + 0.68 * fh)
    bx0, bx1 = int(fx + 0.04 * fw), int(fx + 0.96 * fw)
    band = (dist[by0:by1, bx0:bx1] > 70) & (a[by0:by1, bx0:bx1] > 128)
    band = ndi.binary_opening(band, iterations=1)
    lab, n = ndi.label(band)
    cands = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        ys, xs = sl
        h, w = ys.stop - ys.start, xs.stop - xs.start
        area = int((lab[sl] == i).sum())
        x0, y0 = bx0 + xs.start, by0 + ys.start
        touches = xs.start == 0 or xs.stop == band.shape[1] or ys.start == 0
        if area < 0.004 * fw * fh or w > 0.42 * fw or h > 0.30 * fh or w < 0.06 * fw:
            continue
        cands.append({'box': [int(x0), int(y0), int(w), int(h)], 'area': area, 'cx': x0 + w / 2, 'cy': y0 + h / 2, 'touch': touches})
    fcx = fx + fw / 2
    best, bs = None, -1
    for i in range(len(cands)):
        for j in range(i + 1, len(cands)):
            p, q = sorted([cands[i], cands[j]], key=lambda c: c['cx'])
            sep = q['cx'] - p['cx']
            if abs(p['cy'] - q['cy']) > 0.10 * fh or not (0.22 * fw <= sep <= 0.62 * fw):
                continue
            if not (p['cx'] < fcx + 0.05 * fw and q['cx'] > fcx - 0.05 * fw):
                continue
            ratio = min(p['area'], q['area']) / max(p['area'], q['area'])
            s = ratio * (p['area'] + q['area']) * (0.5 if (p['touch'] or q['touch']) else 1)
            if s > bs:
                bs, best = s, (p, q)
    if best:
        res['eyes'] = [best[0]['box'], best[1]['box']]
        res['confidence'] = 'auto-pair'
        ey = max(b[1] + b[3] for b in res['eyes'])
        # mouth: dark blob between eye bottom + 0.18fh and chin
        my0, my1 = int(ey + 0.16 * fh), int(fy + 0.98 * fh)
        mx0, mx1 = int(fx + 0.30 * fw), int(fx + 0.70 * fw)
        if my1 > my0 + 2:
            reg = rgb[my0:my1, mx0:mx1]; lum = reg @ np.array([0.299, 0.587, 0.114])
            skl = skin @ np.array([0.299, 0.587, 0.114])
            m = (lum < skl - 45) & (a[my0:my1, mx0:mx1] > 200)
            lab2, n2 = ndi.label(m)
            if n2:
                sizes = ndi.sum(m, lab2, range(1, n2 + 1)); k = int(np.argmax(sizes)) + 1
                ys, xs = ndi.find_objects(lab2)[k - 1]
                res['mouth'] = [int(mx0 + xs.start), int(my0 + ys.start), int(xs.stop - xs.start), int(ys.stop - ys.start)]
    return res
