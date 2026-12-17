"""Shared paths and helpers for Stagehand's presentation tools.
Run every tool from the repo root:  python art/presentation/tools/<tool>.py
Needs: pillow, numpy, scipy, opencv-python-headless<5 (see requirements.txt)."""
import json, os, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
PRES = os.path.join(ROOT, 'art', 'presentation')
TOOLS = os.path.join(PRES, 'tools')
REVAMP = os.path.join(ROOT, 'art', 'character-designs', 'cast-revamp')
VARIETY = os.path.join(ROOT, 'art', 'character-designs', 'variety-sprites')
PORTRAIT = os.path.join(ROOT, 'public', 'veilforge', '{id}.jpg')
OLD_SHEETS = os.path.join(ROOT, 'public', 'veilforge', 'sprites')

# Live roster, in src/game/data.ts UNITS order (id, display name)
LIVE = [('nyxara','Nyxara Mikazuki'),('kael','Homura Infernum'),('seraphine','Seraphine Shion'),('vorr','Vorr'),
        ('mira','Mizuki'),('rook','Shiden'),('lunette','Kohaku'),('jin','Jin Kurogane'),('halden','Garan'),
        ('brine','Kairi'),('ylva','Fuyuka'),('ivyne','Seiran'),('puck','Tetsu'),('aoi','Aoi Ren'),('pell','Tsubame'),
        ('sable','Kuroha'),('dren','Kaien'),('toma','Toma Arata'),('wynn','Akari')]
LIVE_IDS = [i for i, _ in LIVE]

def rel(p):
    return os.path.relpath(p, ROOT).replace(os.sep, '/')

def revamp_ids():
    """Every character with pixel.png + frames/ in cast-revamp/ and variety-sprites/ (snapshot of the folders at run time)."""
    out = []
    for root in (REVAMP, VARIETY):
        for d in sorted(glob.glob(os.path.join(root, '*'))):
            if os.path.isfile(os.path.join(d, 'pixel.png')) and os.path.isdir(os.path.join(d, 'frames')):
                out.append(os.path.basename(d))
    return out

def char_dir(cid):
    """Source folder for a character id (cast-revamp first, then variety-sprites)."""
    for root in (REVAMP, VARIETY):
        d = os.path.join(root, cid)
        if os.path.isdir(d):
            return d
    return os.path.join(REVAMP, cid)

def fixed_or_source(cid, relname):
    """Prefer Stagehand's fixed presentation copy (assets/sprite-fixes/<id>/<relname>) over the original."""
    p = os.path.join(PRES, 'assets', 'sprite-fixes', cid, relname)
    return p if os.path.exists(p) else os.path.join(char_dir(cid), relname)

def load_json(p, default=None):
    if not os.path.exists(p):
        return default
    with open(p) as f:
        return json.load(f)

def save_json(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write('\n')
