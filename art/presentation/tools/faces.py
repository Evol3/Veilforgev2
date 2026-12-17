"""Find faces in live portraits and in cast-revamp pixel.png standing art.
Detector: lbpcascade_animeface (MIT, nagadomi), then manual overrides from face_overrides.json.
Writes art/presentation/framing/faces.json. Read-only on all source art.
Usage: python art/presentation/tools/faces.py [--ids a,b,c]"""
import argparse, os, sys
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from common import *

CASC = cv2.CascadeClassifier(os.path.join(TOOLS, 'lbpcascade_animeface.xml'))

def detect(rgb, minsz):
    g = cv2.equalizeHist(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY))
    f = CASC.detectMultiScale(g, scaleFactor=1.05, minNeighbors=4, minSize=(minsz, minsz))
    return sorted([list(map(int, b)) for b in f], key=lambda b: -b[2])

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--ids'); a = ap.parse_args()
    ov = load_json(os.path.join(TOOLS, 'face_overrides.json'), {})
    out_p = os.path.join(PRES, 'framing', 'faces.json')
    out = load_json(out_p, {'portraits': {}, 'pixel': {}})
    want = set(a.ids.split(',')) if a.ids else None
    for cid in LIVE_IDS:
        if want and cid not in want: continue
        p = PORTRAIT.format(id=cid)
        rgb = np.array(Image.open(p).convert('RGB'))
        if cid in ov.get('portraits', {}):
            box, src = ov['portraits'][cid], 'manual'
        else:
            d = detect(rgb, 120); box, src = (d[0], 'detector') if d else (None, 'none')
        out['portraits'][cid] = {'file': rel(p), 'size': [rgb.shape[1], rgb.shape[0]], 'face': box, 'source': src}
    for cid in revamp_ids():
        if want and cid not in want: continue
        p = os.path.join(REVAMP, cid, 'pixel.png')
        im = Image.open(p).convert('RGBA')
        bg = Image.new('RGBA', im.size, (200, 200, 200, 255)); bg.alpha_composite(im)
        if cid in ov.get('pixel', {}):
            box, src = ov['pixel'][cid], 'manual'
        else:
            d = detect(np.array(bg.convert('RGB')), 30); box, src = (d[0], 'detector') if d else (None, 'none')
        out['pixel'][cid] = {'file': rel(p), 'size': list(im.size), 'face': box, 'source': src}
    save_json(out_p, out)
    miss = [k for k, v in list(out['portraits'].items()) + list(out['pixel'].items()) if not v['face']]
    print('faces.json written;', len(out['portraits']), 'portraits,', len(out['pixel']), 'revamp; missing:', miss)

if __name__ == '__main__':
    main()
