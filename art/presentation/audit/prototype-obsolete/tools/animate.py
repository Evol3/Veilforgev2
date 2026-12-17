"""Stagehand story/VN animation builder.
Builds story-usable animations for a character from its transparent full-body art (cast-revamp/<id>/pixel.png),
packs them into one sprite sheet PNG + one JSON (schema veilforge.anim/1) and renders a preview GIF + contact sheet.

Usage (from repo root):
  python art/presentation/tools/animate.py --ids nyxara            # one character
  python art/presentation/tools/animate.py --live                  # the 19 live characters
  python art/presentation/tools/animate.py --all                   # every cast-revamp + variety-sprites character (44 on 2026-12-17)
Options: --height 384 (content height in px), --full-colour (32-bit PNG instead of the default 256-colour one)

Motion is procedural and honest about its limits:
- idle: upper-body breathing warp (torso rises/falls, feet locked) - works on every character.
- blink: region-based eyelid overlay using eye boxes from feature_overrides.json (manual) or the heuristic in
  features.py (auto). Characters without trusted eye boxes get no blink frames (effects.blink = false).
- talk: mouth-flap overlay (dark ellipse at the marked mouth) + small bob. No mouth mark -> bob only.
- emotes: whole-body motion only (happy hop, surprised jump, angry shake). No face redraws.
- enter/exit: fade + short slide inside the frame; the long stage move is a tween in the JSON.
Read-only on source art; writes only to art/presentation/animations/<id>/."""
import argparse, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from features import find_features

OUT = os.path.join(PRES, 'animations')

# ---------- face edits (done at source resolution) ----------
def _median_skin(arr, x0, x1, y0, y1):
    H, W = arr.shape[:2]
    x0, x1, y0, y1 = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    reg = arr[y0:y1, x0:x1].reshape(-1, 4)
    reg = reg[reg[:, 3] > 220][:, :3].astype(float)
    if len(reg) < 4:
        return None
    lum = reg @ np.array([0.299, 0.587, 0.114])
    return np.median(reg[lum >= np.percentile(lum, 50)], axis=0)

def _ellipse_mask(shape, box, grow=1.12, feather=1.0):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2 * grow, (y1 - y0) / 2 * grow
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]
    d = ((xx - cx) / max(rx, 1)) ** 2 + ((yy - cy) / max(ry, 1)) ** 2
    m = np.clip((1.0 - d) * max(rx, ry) / max(feather, 0.5), 0, 1)
    return m

def close_eyes(arr, eyes, face, amount):
    """amount 0.5 = half lid, 1.0 = closed. Returns new RGBA array."""
    out = arr.astype(float).copy()
    fx, fy, fw, fh = face
    for (x0, y0, x1, y1) in eyes:
        w, h = x1 - x0, y1 - y0
        skin = _median_skin(arr, int(x0), int(x1), int(y1 + 0.04 * fh), int(y1 + 0.16 * fh))
        if skin is None:
            skin = _median_skin(arr, int(fx + 0.3 * fw), int(fx + 0.7 * fw), int(fy + 0.6 * fh), int(fy + 0.8 * fh))
        box = arr[int(y0):int(y1), int(x0):int(x1), :3].reshape(-1, 3).astype(float)
        lum = box @ np.array([0.299, 0.587, 0.114])
        lash = np.median(box[lum <= np.percentile(lum, 12)], axis=0) if len(box) else np.array([40, 30, 30.0])
        m = _ellipse_mask(arr.shape, (x0, y0, x1, y1))
        yy = np.arange(arr.shape[0])[:, None]
        lid_bottom = y0 + (y1 - y0) * (0.62 if amount >= 1 else 0.48)
        cover = m * (yy <= lid_bottom + (1 if amount >= 1 else 0)) if amount < 1 else m
        shade = np.where(yy < y0 + 0.4 * h, 0.93, 1.0)[..., None]
        fill = skin[None, None, :] * shade
        out[..., :3] = out[..., :3] * (1 - cover[..., None]) + fill * cover[..., None]
        # lash line: closed = soft downward arc, half = straight line across the iris
        img = Image.new('L', (arr.shape[1], arr.shape[0]), 0); d = ImageDraw.Draw(img)
        t = max(2, int(round(0.16 * h)))
        if amount >= 1:
            pts = [(x0 - 0.05 * w + k * (1.1 * w) / 12, lid_bottom + 0.22 * h * math.sin(math.pi * k / 12)) for k in range(13)]
        else:
            pts = [(x0 - 0.04 * w, lid_bottom), (x1 + 0.04 * w, lid_bottom)]
        d.line(pts, fill=255, width=t, joint='curve')
        lm = np.asarray(img.filter(ImageFilter.GaussianBlur(0.6)), dtype=float) / 255.0
        out[..., :3] = out[..., :3] * (1 - lm[..., None]) + lash[None, None, :] * lm[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

def open_mouth(arr, mouth, size):
    """size 0.5 = small, 1.0 = open."""
    cx, cy, mw = mouth
    out = arr.copy()
    img = Image.fromarray(out, 'RGBA'); d = ImageDraw.Draw(img)
    w, h = mw * (0.55 + 0.2 * size), mw * (0.18 + 0.30 * size)
    d.ellipse([cx - w / 2, cy - h * 0.35, cx + w / 2, cy + h * 0.65], fill=(70, 22, 30, 255))
    if size >= 1:
        d.ellipse([cx - w * 0.28, cy + h * 0.15, cx + w * 0.28, cy + h * 0.6], fill=(150, 60, 70, 255))
    return np.asarray(img)

# ---------- geometry helpers ----------
def to_premul(im):
    return im.convert('RGBa')

def resize_rgba(im, size):
    return im.convert('RGBa').resize(size, Image.LANCZOS).convert('RGBA')

def breath_warp(im, d, shoulder_y, waist_y):
    """Shift rows above shoulder_y up by d px, stretch rows between shoulder and waist, keep legs fixed."""
    if abs(d) < 1e-3:
        return im
    a = np.asarray(im.convert('RGBa'), dtype=float)
    H, W = a.shape[:2]
    y = np.arange(H, dtype=float)
    # output row y samples source row y + shift(y)
    shift = np.where(y < shoulder_y, d, np.where(y < waist_y, d * (waist_y - y) / max(waist_y - shoulder_y, 1), 0.0))
    src_y = (y + shift)[:, None].repeat(W, 1)
    src_x = np.arange(W, dtype=float)[None, :].repeat(H, 0)
    out = np.stack([ndi.map_coordinates(a[..., c], [src_y, src_x], order=1, mode='constant') for c in range(4)], -1)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBa').convert('RGBA')

def affine(im, pivot, sx=1, sy=1, dx=0, dy=0, shear=0.0, rot=0.0):
    """Scale/shear/rotate about pivot (feet), then translate. Returns same-size RGBA."""
    px, py = pivot
    c, s = math.cos(rot), math.sin(rot)
    # forward: p' = R*S*Sh*(p - pivot) + pivot + t ; PIL wants inverse mapping
    M = np.array([[c, -s], [s, c]]) @ np.array([[sx, 0], [0, sy]]) @ np.array([[1, shear], [0, 1]])
    Mi = np.linalg.inv(M)
    off = np.array([px + dx, py + dy])
    a_, b_ = Mi[0]; d_, e_ = Mi[1]
    cst = np.array([px, py]) - Mi @ off
    out = im.convert('RGBa').transform(im.size, Image.AFFINE, (a_, b_, cst[0], d_, e_, cst[1]), resample=Image.BICUBIC)
    return out.convert('RGBA')

def fade(im, alpha):
    if alpha >= 0.999:
        return im
    a = np.asarray(im).copy(); a[..., 3] = (a[..., 3].astype(float) * max(alpha, 0)).astype(np.uint8)
    return Image.fromarray(a, 'RGBA')

def tint(im, rgb, k):
    if k <= 0:
        return im
    a = np.asarray(im).astype(float); a[..., :3] = a[..., :3] * (1 - k) + np.array(rgb) * k
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')

# ---------- build ----------
def build(cid, Hc=384, quantize=True, verbose=True, auto_features=False):
    src_p = fixed_or_source(cid, 'pixel.png')
    if not os.path.exists(src_p):
        raise SystemExit(f'{cid}: no {rel(src_p)}')
    faces = load_json(os.path.join(PRES, 'framing', 'faces.json'), {}).get('pixel', {})
    face = (faces.get(cid) or {}).get('face')
    src = np.asarray(Image.open(src_p).convert('RGBA'))
    # clean stray alpha so the bbox is honest
    alpha = src[..., 3] > 16
    ys, xs = np.nonzero(alpha)
    bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    ch, cw = by1 - by0, bx1 - bx0

    ovr = load_json(os.path.join(TOOLS, 'feature_overrides.json'), {}).get(cid)
    eyes, mouth, feat_src, why = [], None, 'none', None
    if face and ovr is not None:
        fx, fy, fw, fh = face
        eyes = [(fx + e[0] / 10 * fw, fy + e[1] / 10 * fh, fx + e[2] / 10 * fw, fy + e[3] / 10 * fh) for e in ovr.get('eyes', [])]
        if ovr.get('mouth'):
            m = ovr['mouth']; mouth = (fx + m[0] / 10 * fw, fy + m[1] / 10 * fh, m[2] / 10 * fw)
        feat_src, why = 'manual', ovr.get('why')
    elif face and not auto_features:
        why = 'no manual eye/mouth marks yet: breathing, bob and emotes only (add an entry to tools/feature_overrides.json, or try --auto-features and check the contact sheet)'
    elif face:
        f = find_features(src, face)
        if f['confidence'] == 'auto-pair':
            eyes = [(b[0], b[1], b[0] + b[2], b[1] + b[3]) for b in f['eyes']]
            if f['mouth']:
                b = f['mouth']; mouth = (b[0] + b[2] / 2, b[1] + b[3] / 2, max(b[2], face[2] * 0.06))
            feat_src = 'auto (unverified)'
        else:
            why = 'eyes not found automatically; add a feature_overrides.json entry'

    # face variants at source res
    def variant(eye_amt, mouth_amt):
        a = src
        if eyes and eye_amt > 0:
            a = close_eyes(a, eyes, face, eye_amt)
        if mouth and mouth_amt > 0:
            a = open_mouth(a, mouth, mouth_amt)
        return a
    s = Hc / ch
    cwo = int(round(cw * s))
    padx = int(round(0.07 * Hc)); padt = int(round(0.10 * Hc)); padb = 4
    FW, FH = cwo + 2 * padx, Hc + padt + padb
    def place(a):
        im = Image.fromarray(a[by0:by1, bx0:bx1], 'RGBA')
        im = resize_rgba(im, (cwo, Hc))
        can = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); can.alpha_composite(im, (padx, padt))
        return can
    cache = {}
    def base(e=0, m=0):
        k = (e, m)
        if k not in cache:
            cache[k] = place(variant(e, m))
        return cache[k]
    # pivot = feet: centre of opaque pixels in the bottom 6% rows
    bot = alpha[by1 - max(2, int(0.06 * ch)):by1, bx0:bx1]
    feet_x_src = float(np.median(np.nonzero(bot)[1])) if bot.any() else cw / 2
    pivot = (padx + feet_x_src * s, padt + Hc)
    shoulder = padt + ((face[1] + 1.25 * face[3] - by0) * s if face else 0.25 * Hc)
    waist = max(shoulder + 0.12 * Hc, padt + 0.52 * Hc)
    A = 0.009 * Hc  # breath amplitude (px)

    def frame(e=0, m=0, br=0.0, **kw):
        im = base(e, m)
        im = breath_warp(im, br, shoulder, waist)
        al = kw.pop('alpha', 1.0); tk = kw.pop('tint', 0.0)
        im = affine(im, pivot, **kw) if kw else im
        im = tint(im, (200, 40, 40), tk)
        return fade(im, al)

    anims = {}
    # idle: 8 frames, one breath cycle, eyes open
    br = [A * (1 - math.cos(2 * math.pi * k / 8)) / 2 for k in range(8)]
    anims['idle'] = dict(fps=6, loop=True, frames=[frame(br=b) for b in br],
                         note='one breath cycle; play blink every 2-5 s on frame 0')
    if eyes:
        anims['blink'] = dict(fps=14, loop=False, frames=[frame(e=0.5), frame(e=1), frame(e=1), frame(e=0.5)],
                              note='return to idle frame 0 afterwards')
    mseq = [0, 0.5, 1, 0.5, 0, 1] if mouth else [0] * 6
    anims['talk'] = dict(fps=10, loop=True, frames=[frame(m=mseq[k], br=A * 0.3, dy=-(1.2 if k % 3 == 1 else 0)) for k in range(6)],
                         note='mouth flap + bob' if mouth else 'bob only (no mouth mark)')
    hop = [0, -0.05, -0.08, -0.05, 0, -0.03, -0.045, -0.03, 0, 0]
    sq = [1, 1.02, 1.03, 1.02, 0.96, 1.01, 1.015, 1.01, 0.97, 1]
    anims['emote_happy'] = dict(fps=12, loop=False, frames=[frame(m=(0.5 if mouth else 0), dy=hop[k] * Hc, sy=sq[k], sx=2 - sq[k]) for k in range(10)],
                                note='two hops with squash on landing')
    js = [0, -0.06, -0.075, -0.07, -0.04, -0.015, 0, 0]
    st = [0.95, 1.05, 1.04, 1.02, 1.01, 1.0, 0.98, 1.0]
    anims['emote_surprised'] = dict(fps=12, loop=False, frames=[frame(m=(1 if mouth and k > 0 else 0), dy=js[k] * Hc, sy=st[k], sx=2 - st[k]) for k in range(8)],
                                    note='flinch up and settle')
    sh = [0, 1, -1, 1, -0.8, 0.8, -0.5, 0.5, -0.2, 0]
    anims['emote_angry'] = dict(fps=16, loop=False, frames=[frame(m=(0.5 if mouth else 0), dx=sh[k] * 0.022 * Hc, shear=-0.035 if k < 8 else 0, tint=0.12 * (1 - k / 10)) for k in range(10)],
                                note='lean in + decaying shake + brief red flush')
    anims['enter'] = dict(fps=12, loop=False, frames=[frame(alpha=(k + 1) / 6, dx=-(1 - (k + 1) / 6) ** 2 * padx, dy=-(2 if k % 2 else 0)) for k in range(6)],
                          tween={'from_x': -0.3, 'to_x': 0, 'units': 'stage width', 'duration_ms': 500, 'ease': 'easeOutCubic'},
                          note='fade + step in; slide on stage with the tween')
    anims['exit'] = dict(fps=12, loop=False, frames=[frame(alpha=1 - (k + 1) / 6, dx=((k + 1) / 6) ** 2 * padx, dy=-(2 if k % 2 else 0)) for k in range(6)],
                         tween={'from_x': 0, 'to_x': 0.3, 'units': 'stage width', 'duration_ms': 500, 'ease': 'easeInCubic'},
                         note='fade + step out')

    # pack: one row per animation
    cols = max(len(v['frames']) for v in anims.values())
    sheet = Image.new('RGBA', (cols * FW, len(anims) * FH), (0, 0, 0, 0))
    meta = {}
    for r, (name, v) in enumerate(anims.items()):
        rects = []
        for c, fr in enumerate(v['frames']):
            sheet.alpha_composite(fr, (c * FW, r * FH)); rects.append({'x': c * FW, 'y': r * FH, 'w': FW, 'h': FH})
        m = {'fps': v['fps'], 'loop': v['loop'], 'frames': rects}
        if 'tween' in v: m['tween'] = v['tween']
        m['note'] = v['note']; meta[name] = m
    od = os.path.join(OUT, cid); os.makedirs(od, exist_ok=True)
    png = os.path.join(od, f'{cid}-story.png')
    if quantize:
        sheet.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(png, optimize=True)
    else:
        sheet.save(png, optimize=True)
    fs = [(fx_ - bx0) * s + padx for fx_ in ([face[0]] if face else [])]
    bust = None
    if face:
        fx, fy, fw, fh = face
        bcx = padx + (fx + fw / 2 - bx0) * s; bw = 3.2 * fw * s; bh = 3.4 * fh * s
        bty = padt + (fy - 0.9 * fh - by0) * s
        bust = {'x': int(round(max(0, bcx - bw / 2))), 'y': int(round(max(0, bty))), 'w': int(round(min(bw, FW))), 'h': int(round(bh))}
    else:  # no face box: top 38% of the figure, full frame width
        bust = {'x': 0, 'y': padt, 'w': FW, 'h': int(round(0.38 * Hc)), 'guess': True}
    js_ = {
        'schema': 'veilforge.anim/1', 'character': cid, 'image': os.path.basename(png),
        'frame_size': {'w': FW, 'h': FH}, 'sheet_size': {'w': sheet.width, 'h': sheet.height},
        'pivot': {'x': round(pivot[0], 1), 'y': round(pivot[1], 1), 'what': 'feet on the ground, frame px'},
        'eye_line_y': round(padt + ((face[1] + 0.45 * face[3] - by0) * s), 1) if face else None,
        'dialogue_bust': bust, 'content_height': Hc, 'scale_from_source': round(s, 4),
        'facing': 'as drawn; mirror with scaleX(-1) around pivot.x',
        'effects': {'breathing': True, 'blink': bool(eyes), 'mouth_flap': bool(mouth), 'feature_marks': feat_src, 'limits': why},
        'source': rel(src_p), 'animations': meta,
        'generated_by': 'art/presentation/tools/animate.py',
    }
    save_json(os.path.join(od, f'{cid}-story.json'), js_)
    # preview GIF (dark bg, every animation once, idle twice) + contact sheet
    order = ['idle', 'blink', 'idle', 'talk', 'talk', 'emote_happy', 'emote_surprised', 'emote_angry', 'exit', 'enter', 'idle']
    gif, dur = [], []
    for name in order:
        if name not in anims: continue
        for fr in anims[name]['frames']:
            bg = Image.new('RGBA', (FW, FH), (26, 24, 32, 255)); bg.alpha_composite(fr)
            ImageDraw.Draw(bg).text((6, 6), name, fill=(230, 200, 110, 255))
            gif.append(bg.convert('RGB').resize((int(FW * 0.42), int(FH * 0.42)), Image.LANCZOS))
            dur.append(int(1000 / anims[name]['fps']))
    pal = [g.quantize(128, method=Image.Quantize.MEDIANCUT) for g in gif]
    pal[0].save(os.path.join(od, f'{cid}-preview.gif'), save_all=True, append_images=pal[1:], duration=dur, loop=0, disposal=2)
    th = 160; tw = int(FW * th / FH)
    cs = Image.new('RGB', (cols * tw + 110, len(anims) * th), (30, 30, 36))
    for r, (name, v) in enumerate(anims.items()):
        ImageDraw.Draw(cs).text((4, r * th + 4), name, fill=(240, 220, 140))
        for c, fr in enumerate(v['frames']):
            bg = Image.new('RGBA', (FW, FH), (225, 225, 230, 255) if (r % 2) else (40, 38, 48, 255)); bg.alpha_composite(fr)
            cs.paste(bg.convert('RGB').resize((tw, th)), (110 + c * tw, r * th))
    cs.save(os.path.join(od, f'{cid}-contact.jpg'), quality=85)
    if verbose:
        print(f'{cid}: frame {FW}x{FH}, sheet {sheet.width}x{sheet.height}, {os.path.getsize(png)//1024} KB, blink={bool(eyes)} mouth={bool(mouth)} marks={feat_src}')
    return js_

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ids'); ap.add_argument('--live', action='store_true'); ap.add_argument('--revamp', '--all', dest='revamp', action='store_true', help='every character in cast-revamp/ and variety-sprites/')
    ap.add_argument('--auto-features', action='store_true', help='use the heuristic eye/mouth finder for characters without manual marks (check the contact sheet!)')
    ap.add_argument('--height', type=int, default=384); ap.add_argument('--full-colour', dest='quantize', action='store_false', help='keep 32-bit PNG (default is 256-colour, visually identical, ~4x smaller)')
    a = ap.parse_args()
    ids = a.ids.split(',') if a.ids else (LIVE_IDS if a.live else (revamp_ids() if a.revamp else []))
    for cid in ids:
        build(cid, a.height, a.quantize, auto_features=a.auto_features)

if __name__ == '__main__':
    main()
