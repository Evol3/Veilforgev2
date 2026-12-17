"""Fix known sheet glitches in PRESENTATION COPIES of cast-revamp / variety-sprites art (originals never edited).
Each fix composites the missing/floating item from another frame of the same character with matched position/pivot.
  python art/presentation/tools/fix_glitches.py         # writes assets/sprite-fixes/<id>/... + previews/glitch-<id>.png
Glitches come from art/character-designs/cast-revamp/AUDIT.md ("Small sheet issues") plus Gamer's note on Rin's bell.
Output frames keep the 298x201 cell and the 4 px feet gap, so the framing.json pivots still apply."""
import math, os, sys, shutil
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(__file__))
from common import *

OUTD = os.path.join(PRES, 'assets', 'sprite-fixes')
PREV = os.path.join(PRES, 'previews')
REPORT = []

def L(cid, name):
    return np.asarray(Image.open(os.path.join(char_dir(cid), 'frames', name + '.png')).convert('RGBA')).copy()

def save_frame(cid, name, arr):
    d = os.path.join(OUTD, cid, 'frames'); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name + '.png'); Image.fromarray(arr, 'RGBA').save(p, optimize=True); return rel(p)

def over(dst, src):  # src over dst, both RGBA uint8 same size
    a = Image.fromarray(dst, 'RGBA'); a.alpha_composite(Image.fromarray(src, 'RGBA')); return np.asarray(a).copy()

def shift(arr, dx, dy):
    out = np.zeros_like(arr); H, W = arr.shape[:2]
    ys, yd = (slice(0, H - dy), slice(dy, H)) if dy >= 0 else (slice(-dy, H), slice(0, H + dy))
    xs, xd = (slice(0, W - dx), slice(dx, W)) if dx >= 0 else (slice(-dx, W), slice(0, W + dx))
    out[yd, xd] = arr[ys, xs]; return out

def body_offset(a, b, r=4):
    """(dx, dy) that best moves frame b's alpha onto frame a's alpha (max IoU)."""
    A = a[..., 3] > 16; best, bo = -1, (0, 0)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            B = shift(b, dx, dy)[..., 3] > 16
            s = (A & B).sum() / max((A | B).sum(), 1)
            if s > best: best, bo = s, (dx, dy)
    return bo

def preview(cid, pairs, title, note):
    T = 2; tiles = []
    for lab, arr in pairs:
        for bgc in ((26, 24, 32, 255), (230, 230, 235, 255)):
            bg = Image.new('RGBA', (arr.shape[1], arr.shape[0]), bgc); bg.alpha_composite(Image.fromarray(arr, 'RGBA'))
            tiles.append((lab, bg.convert('RGB').resize((arr.shape[1] * T, arr.shape[0] * T), Image.NEAREST)))
    w = max(t.width for _, t in tiles); h = max(t.height for _, t in tiles)
    cols = 4; rows = math.ceil(len(tiles) / cols)
    o = Image.new('RGB', (cols * (w + 6), 44 + rows * (h + 18)), (16, 16, 20)); d = ImageDraw.Draw(o)
    d.text((6, 6), title, fill=(240, 220, 140)); d.text((6, 22), note, fill=(200, 200, 200))
    for i, (lab, t) in enumerate(tiles):
        x, y = (i % cols) * (w + 6), 44 + (i // cols) * (h + 18)
        d.text((x + 2, y), lab, fill=(230, 230, 230)); o.paste(t, (x, y + 14))
    p = os.path.join(PREV, f'glitch-{cid}.png'); o.save(p); return rel(p)

# ---------- Shirase: idle-1 is missing the odachi (idle-2..4 have it) ----------
def fix_shirase():
    cid = 'shirase-kuren'; a, b = L(cid, 'idle-1'), L(cid, 'idle-2')
    dx, dy = body_offset(a, b, 2); b2 = shift(b, dx, dy)
    # blade path in idle-2 (curved odachi): polyline hilt end -> guard -> mid -> tip, read by eye on a 4x grid
    pts = [np.array(p, float) + (dx, dy) for p in [(48, 95), (117, 124), (175, 151), (256, 183)]]
    H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
    m = np.zeros((H, W), bool)
    for q0, q1 in zip(pts[:-1], pts[1:]):
        v = q1 - q0; Lv = np.linalg.norm(v); u = v / Lv
        t = (xx - q0[0]) * u[0] + (yy - q0[1]) * u[1]
        dist = np.abs((xx - q0[0]) * u[1] - (yy - q0[1]) * u[0])
        m |= (dist <= 4.5) & (t >= -2) & (t <= Lv + 2)
    m &= b2[..., 3] > 16
    sword = b2.copy(); sword[~m] = 0
    out = over(a, sword)
    p = save_frame(cid, 'idle-1', out)
    REPORT.append({'id': cid, 'glitch': 'idle-1 has no odachi (the AUDIT note says hurt frames; on the pushed sheet both hurt frames hold it and idle-1 is the one missing it)',
                   'fix': f'odachi band (curved polyline +-4.5 px, hilt to tip) copied from idle-2, aligned by body offset {dx},{dy}; her hand over the grip comes with it', 'files': [p], 'status': 'fixed (approximate)', 'redraw': False, 'limits': 'her idle-1 hands sit lower than in idle-2, so the grip is beside her hand rather than exactly in it; reads fine at battle size'})
    REPORT[-1]['preview'] = preview(cid, [('BEFORE idle-1', a), ('AFTER idle-1', out), ('idle-2 (source)', b)], 'Shirase Kuren: idle-1 missing odachi', 'blade copied from idle-2 along its axis, body-aligned')

# ---------- Himari: sword floats beside her in idle-1 and idle-4 (attached in idle-2/3) ----------
def fix_himari():
    """Her greatsword is drawn standing beside her and bobs on its own, with a gap to her hand, so it reads as floating.
    Fix: take the clean sword from idle-1 (a separate component there), erase the sword in every idle frame, and put the
    same sword back at ONE fixed spot for all 4 frames: tip on the feet line, guard touching her hand, behind the hand."""
    cid = 'himari-rosa'; names = ['idle-1', 'idle-2', 'idle-3', 'idle-4']
    a1 = L(cid, 'idle-1')
    lab, n = ndi.label(a1[..., 3] > 16, np.ones((3, 3))); sizes = ndi.sum(a1[..., 3] > 16, lab, range(1, n + 1))
    sw_i = int(np.argsort(-sizes)[1]) + 1; ys, xs = ndi.find_objects(lab)[sw_i - 1]
    crop = a1[ys, xs].copy(); crop[lab[ys, xs] != sw_i] = 0
    msk = (crop[..., 3] > 16)
    bodies = []
    for name in names:
        a = L(cid, name)
        res = cv2.matchTemplate(a[..., :3], crop[..., :3], cv2.TM_SQDIFF, mask=np.dstack([msk.astype(np.uint8)] * 3))
        _, _, (mx_, my_), _ = cv2.minMaxLoc(res)
        body = a.copy(); reg = body[my_:my_ + crop.shape[0], mx_:mx_ + crop.shape[1]]
        # erase sword pixels (grown by 1 px) at its matched spot
        er = ndi.binary_dilation(msk, iterations=1)[:reg.shape[0], :reg.shape[1]]
        reg[er] = 0
        # drop leftover specks
        l2, n2 = ndi.label(body[..., 3] > 16, np.ones((3, 3))); sz = ndi.sum(body[..., 3] > 16, l2, range(1, n2 + 1))
        big = int(np.argmax(sz)) + 1; bx1 = ndi.find_objects(l2)[big - 1][1].stop
        for k in range(1, n2 + 1):  # leftover sword pieces sit right of the body or are tiny
            if k == big: continue
            ky, kx = ndi.find_objects(l2)[k - 1]
            if sz[k - 1] < 25 or (kx.start + kx.stop) / 2 > bx1 - 12: body[l2 == k] = 0
        bodies.append((name, a, body))
    # fixed spot: tip on the lowest feet line; x so the sword's left edge overlaps the right-most hand pixel by 3 px
    feet = max(np.nonzero(b[..., 3] > 16)[0].max() for _, _, b in bodies)
    hand_rows = slice(ys.start + int(0.45 * crop.shape[0]), ys.start + int(0.75 * crop.shape[0]))
    hand_x = min(np.nonzero((b[hand_rows, :, 3] > 16).any(0))[0].max() for _, _, b in bodies)
    left_edge = np.nonzero(msk.any(0))[0].min()
    tx = int(hand_x - 3 - left_edge); ty = int(feet - np.nonzero(msk.any(1))[0].max())
    files, pairs = [], []
    for name, a, body in bodies:
        sw = np.zeros_like(a); h, w = crop.shape[:2]; sw[ty:ty + h, tx:tx + w] = crop[:sw.shape[0] - ty, :sw.shape[1] - tx]
        out = over(sw, body)
        files.append(save_frame(cid, name, out)); pairs += [('BEFORE ' + name, a), ('AFTER ' + name, out)]
    REPORT.append({'id': cid, 'glitch': 'idle-1..4: greatsword stands beside her, bobs on its own and has a gap to her hand, so it floats',
                   'fix': f'sword (from idle-1) erased and re-placed at one fixed spot in all idle frames: tip on the feet line, guard against her hand (x {tx}, y {ty}), drawn behind the hand',
                   'files': files, 'status': 'fixed', 'redraw': False})
    REPORT[-1]['preview'] = preview(cid, pairs, 'Himari Rosa: floating sword in idle', 'sword planted at one spot, tip on the ground, touching her hand')

# ---------- Rin: pixel.png staff ring is missing the bell (frames have it) ----------
def fix_rin():
    cid = 'rin-campana'; fr = L(cid, 'idle-1')
    src = np.asarray(Image.open(os.path.join(char_dir(cid), 'pixel.png')).convert('RGBA')).copy()
    fc, fr_r = (80.0, 41.0), (15.0, 18.0)       # frame ring interior (checked by eye on a 6x grid)
    pc, pr = (87.0, 163.0), (66.0, 73.0)        # pixel.png ring interior
    H, W = fr.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
    inside = ((xx - fc[0]) / fr_r[0]) ** 2 + ((yy - fc[1]) / fr_r[1]) ** 2 <= 1
    bell = fr.copy(); bell[~(inside & (fr[..., 3] > 16))] = 0
    y0, y1 = int(fc[1] - fr_r[1]), int(fc[1] + fr_r[1]) + 1; x0, x1 = int(fc[0] - fr_r[0]), int(fc[0] + fr_r[0]) + 1
    crop = Image.fromarray(bell[y0:y1, x0:x1], 'RGBA')
    s = (pr[0] / fr_r[0] + pr[1] / fr_r[1]) / 2
    big = crop.resize((round(crop.width * s), round(crop.height * s)), Image.NEAREST)  # crisp; lanczos looked blurred
    ox = round(pc[0] - (fc[0] - x0) * s); oy = round(pc[1] - (fc[1] - y0) * s)
    canvas = Image.new('RGBA', (src.shape[1], src.shape[0]), (0, 0, 0, 0)); canvas.alpha_composite(big, (max(ox, 0), max(oy, 0)))
    out = over(np.asarray(canvas).copy(), src)  # ring stays on top of the bell
    d = os.path.join(OUTD, cid); os.makedirs(d, exist_ok=True); p = os.path.join(d, 'pixel.png')
    Image.fromarray(out, 'RGBA').save(p, optimize=True)
    REPORT.append({'id': cid, 'glitch': "pixel.png staff ring has no bell (sheet frames have it)",
                   'fix': f'bell copied from frames/idle-1, scaled x{s:.2f} (nearest, stays crisp) to the pixel.png ring and centred in it, drawn behind the ring',
                   'files': [rel(p)], 'status': 'fixed (stopgap)', 'redraw': True,
                   'limits': 'the bell is upscaled from the 298x201 frame, so its pixels are ~4x chunkier than the rest of pixel.png; fine at story size, redraw for close-ups'})
    cb = (0, 40, 260, 300)
    REPORT[-1]['preview'] = preview(cid, [('BEFORE pixel.png (ring)', src[cb[1]:cb[3], cb[0]:cb[2]]), ('AFTER', out[cb[1]:cb[3], cb[0]:cb[2]]), ('frames/idle-1 (source)', fr)], 'Rin Campana: bell missing from pixel.png', 'bell from the sheet frame, scaled into the ring')

# ---------- Gin: no cleaver in idle (only attack-1..3 show it) ----------
def fix_gin():
    cid = 'gin-nekomata'; atk = L(cid, 'attack-1')
    p0, p1 = np.array([72.0, 78.0]), np.array([168.0, 4.0])  # handle end -> blade tip, read on a 4x grid
    ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
    # rotate so the cleaver lies along +x from the handle end
    im = Image.fromarray(atk, 'RGBA').convert('RGBa')
    rot = np.asarray(im.rotate(ang, resample=Image.NEAREST, center=tuple(p0), expand=False).convert('RGBA')).copy()
    length = int(np.linalg.norm(p1 - p0)) + 2
    strip = rot[int(p0[1]) - 11:int(p0[1]) + 12, int(p0[0]) - 2:int(p0[0]) + length].copy()
    # columns 0..28 = bare handle; 29..44 = hand over the grip -> rebuild grip from a clean handle column
    hcol = strip[:, 18:20]
    hmask = hcol[..., 3] > 16
    for x in range(29, 46):
        strip[:, x] = 0
        strip[:, x][hmask[:, x % 2]] = hcol[:, x % 2][hmask[:, x % 2]]
    # keep only the cleaver: the handle is thin (rows near the axis), the blade is wide from col 46
    yy = np.arange(strip.shape[0])[:, None] - 11
    keep = np.where(np.arange(strip.shape[1])[None, :] < 46, np.abs(yy) <= 3, np.abs(yy) <= 11)
    strip[~keep] = 0
    clv = Image.fromarray(strip, 'RGBA').rotate(90, expand=True, resample=Image.NEAREST)  # handle up, tip down
    clv = np.asarray(clv)
    files, pairs = [], []
    for name in ['idle-1', 'idle-2', 'idle-3', 'idle-4']:
        a = L(cid, name)
        al = a[..., 3] > 16; ys, xs = np.nonzero(al); feet = ys.max()
        cx = xs.max() + 4  # just outside her right side (viewer's right)
        lay = np.zeros_like(a); h, w = clv.shape[:2]
        tx, ty = int(cx), int(feet + 1 - h)
        lay[ty:ty + h, tx:tx + w] = clv[:, :min(w, a.shape[1] - tx)] if tx + w > a.shape[1] else clv
        out = over(lay, a)
        files.append(save_frame(cid, name, out)); pairs += [('BEFORE ' + name, a), ('AFTER ' + name, out)]
    REPORT.append({'id': cid, 'glitch': 'idle (and walk/hurt) frames show no cleaver; only attack-1..3 have it',
                   'fix': 'cleaver lifted from attack-1, grip rebuilt where her hand covered it, planted tip-down beside her right side, feet-aligned, in idle-1..4',
                   'files': files, 'status': 'stopgap', 'redraw': True,
                   'limits': 'she does not hold it (her idle hands are open claws), so this is a "rests planted beside her" pose, not the intended hold. Walk/hurt still have no cleaver. Ask for an idle/walk redraw with the cleaver held.'})
    REPORT[-1]['preview'] = preview(cid, pairs[:4] + [('attack-1 (source)', atk)], 'Gin Nekomata: cleaver missing in idle', 'stopgap: cleaver from attack-1 planted beside her (not held) - redraw flagged')

# ---------- Shizuku: hurt-1 has no swords ----------
def check_shizuku():
    cid = 'shizuku-rei'; a = L(cid, 'hurt-1'); b = L(cid, 'hurt-2'); i = L(cid, 'idle-1')
    REPORT.append({'id': cid, 'glitch': 'hurt-1 shows neither ice sword (hurt-2 and idle hold them); attack-2 also shows only ice FX',
                   'fix': 'none: no frame has her arms in the hurt-1 pose, so a composited blade would float or cut through the arm',
                   'files': [], 'status': 'not fixed - redraw', 'redraw': True})
    REPORT[-1]['preview'] = preview(cid, [('hurt-1 (no sword)', a), ('hurt-2', b), ('idle-1', i)], 'Shizuku Rei: hurt-1 drops both swords', 'not fixed: no matching pose to borrow from - flagged for redraw')

def rebuild_sheets():
    """Rebuild a 4x4 sheet copy for every character with fixed frames: original cells, fixed frames swapped in by exact match."""
    for cid in sorted(os.listdir(OUTD)):
        fd = os.path.join(OUTD, cid, 'frames')
        if not os.path.isdir(fd): continue
        sheet = np.asarray(Image.open(os.path.join(char_dir(cid), 'sheet.png')).convert('RGBA')).copy()
        for f in os.listdir(fd):
            orig = L(cid, f[:-4]); h, w = orig.shape[:2]
            for r in range(sheet.shape[0] // h):
                for c in range(sheet.shape[1] // w):
                    if np.array_equal(sheet[r * h:(r + 1) * h, c * w:(c + 1) * w], orig):
                        sheet[r * h:(r + 1) * h, c * w:(c + 1) * w] = np.asarray(Image.open(os.path.join(fd, f)).convert('RGBA'))
                        break
        Image.fromarray(sheet, 'RGBA').save(os.path.join(OUTD, cid, 'sheet.png'), optimize=True)

def main():
    os.makedirs(OUTD, exist_ok=True); os.makedirs(PREV, exist_ok=True)
    fix_shirase(); fix_himari(); fix_rin(); fix_gin(); check_shizuku(); rebuild_sheets()
    save_json(os.path.join(OUTD, 'fixes.json'), {'_note': 'Presentation copies only; originals in art/character-designs/ untouched. Use these files instead of the originals for the listed frames.', 'items': REPORT})
    for r in REPORT: print(r['id'], '|', r['status'], '|', r['fix'][:110])

if __name__ == '__main__':
    main()
