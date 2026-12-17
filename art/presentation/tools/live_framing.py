"""Build framing/framing.json (v2, live game) and framing/eyeline-check.json.
Reads veilforge-game/ (data.js, fight.js FORM, sprite.js HI, dist/art/*.js), docs/casting/code-id-map.md,
the cast-revamp / variety-sprites folders and the old revamp sheet measurements. Writes only under art/presentation/."""
import os, sys, json
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from common import PRES, ROOT, load_json, save_json
from live_common import units, hold, form, hi_ids, folder_map, decode

OLD = load_json(os.path.join(PRES, 'audit', 'prototype-obsolete', 'framing.json'), {}).get('revamp', {})
CASCADE = cv2.CascadeClassifier(os.path.join(PRES, 'tools', 'lbpcascade_animeface.xml'))
# Eye line checked by eye where the detector found no face (Stagehand, 17 Dec, on the decoded full paintings)
MANUAL_OK = {'emiri', 'himari', 'kotone', 'mao', 'mio', 'shirase', 'ylva', 'yoru', 'halden'}

def eyeline(path):
    a = np.array(Image.open(path).convert('RGB'))
    g = cv2.equalizeHist(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY))
    f = sorted(CASCADE.detectMultiScale(g, 1.05, 4, minSize=(70, 70)), key=lambda b: -b[2])
    if not len(f): return None
    x, y, w, h = [int(v) for v in f[0]]
    H, W = a.shape[:2]
    return dict(box=[x, y, w, h], eye=[round((x + w / 2) / W * 100, 1), round((y + .45 * h) / H * 100, 1)])

def main():
    U, HOLD, FORM, HI, FM = units(), hold(), form(), set(hi_ids()), folder_map()
    sheets = {}
    chars, checks = {}, {}
    for cid, u in U.items():
        folder = FM.get(cid)
        fid = folder.split('/')[-1] if folder and not folder.startswith('concepts/') else None
        art = decode(cid); spr = decode('s-' + cid)
        e = dict(name=u['name'], rarity=u['rarity'], element=u['el'], on_hold=cid in HOLD,
                 folder=('art/character-designs/' + folder) if folder else None,
                 presentation_folder=('art/presentation/animations/' + fid) if fid else None,
                 painting=None, battle=None)
        if 'full' in art:
            im = Image.open(art['full'])
            det = eyeline(art['full'])
            dy = round(det['eye'][1] - u['face'][1], 1) if det else None
            ok = cid in MANUAL_OK or (det is not None and abs(dy) <= 3)
            checks[cid] = dict(game_face=u['face'], detected=det, dy_pct=dy, verdict='ok' if ok else 'check')
            e['painting'] = dict(texture=cid + '.full', size=list(im.size), face=u['face'], flip=u['flip'],
                                 eyeline_check=checks[cid]['verdict'], also=[k for k in art if k != 'full'])
        if 'img' in spr:
            im = Image.open(spr['img']); W, H = im.size; fw, fh = W // 8, H // 8
            a = np.array(im.convert('RGBA'))[:fh, :fw, 3]
            ys, xs = np.nonzero(a > 40)
            big = fw == 256
            feet = [105, 173] if big else [46, 76]
            bb = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None
            e['battle'] = dict(sheet='s-%s' % cid, cell=[fw, fh], feet=feet, in_HI=cid in HI, idle0_bbox=bb,
                               idle_width_px=(bb[2] - bb[0]) if bb else None,
                               head_above_feet_px=(feet[1] - bb[1]) if bb else None,
                               crowding_640x360=bool(bb and big and (bb[2] - bb[0]) > 135))
        if fid and fid in OLD:
            o = OLD[fid]
            e['revamp_4x4'] = dict(frame=o['frame'], idle_bbox=o['idle_bbox'], pivot_px=o['pivot_px'],
                                   to_game_cell=dict(cell=[512, 384], feet=[210, 346],
                                                     scale_note='one scale per fighter (SPEC v3/G7); place pivot_px on feet'))
        chars[cid] = e
    # Folders with no code id yet
    for fid in ('gin-nekomata', 'sumire-hai'):
        chars['(none):' + fid] = dict(name=fid, folder='art/character-designs/cast-revamp/' + fid,
                                      presentation_folder='art/presentation/animations/' + fid, painting=None, battle=None,
                                      note='No id in the live game. ART-REQUESTS 1 asks for both sheets to be redone.')
    fj = load_json(os.path.join(PRES, 'framing', 'framing.base.json'))
    fj['battle']['FORM_read_from_code'] = FORM
    fj['characters'] = chars
    save_json(os.path.join(PRES, 'framing', 'framing.json'), fj)
    save_json(os.path.join(PRES, 'framing', 'eyeline-check.json'), checks)
    print(len(chars), 'characters;', sum(1 for c in checks.values() if c['verdict'] != 'ok'), 'eye lines to check')

if __name__ == '__main__':
    main()
