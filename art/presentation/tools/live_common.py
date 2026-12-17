"""Helpers for the live game (veilforge-game/). Stagehand only reads veilforge-game/; it never writes there.
Run tools from the repo root:  python art/presentation/tools/<tool>.py"""
import os, re, io, glob, base64, json
from common import ROOT, PRES, rel, load_json, save_json
GAME = os.path.join(ROOT, 'veilforge-game')
ART_JS = os.path.join(GAME, 'dist', 'art')
CACHE = os.environ.get('STAGEHAND_CACHE', '/tmp/stagehand-art')
CODE_ID_MAP = os.path.join(ROOT, 'docs', 'casting', 'code-id-map.md')

def game_src(p):
    return open(os.path.join(GAME, p), encoding='utf-8').read()

def units():
    """Every u(...) line in src/core/data.js: id, name, rarity, element, face [x%,y%] eye line, flip."""
    out = {}
    for line in game_src('src/core/data.js').split('\n'):
        m = re.search(r"u\('([\w]+)','([^']*)','([^']*)','(\w+)','(\w+)'.*?\[([\d.]+),([\d.]+)\](,1|,true)?\)", line)
        if m:
            out[m.group(1)] = dict(name=m.group(2), title=m.group(3), rarity=m.group(4), el=m.group(5),
                                   face=[float(m.group(6)), float(m.group(7))], flip=bool(m.group(8)))
    return out

def hold():
    m = re.search(r"HOLD='([^']+)'", game_src('src/core/data.js'))
    return m.group(1).split() if m else []

def form():
    m = re.search(r"const FORM=(\{.*?\});", game_src('src/view/fight.js'))
    s = re.sub(r'(\d+):', r'"\1":', m.group(1)).replace('[.', '[0.').replace(',.', ',0.')
    return json.loads(s)

def hi_ids():
    m = re.search(r"HI=new Set\('([^']+)'|HI=\[([^\]]+)\]|HI='([^']+)'", game_src('src/view/sprite.js'))
    if not m: return []
    s = next(g for g in m.groups() if g)
    return re.findall(r"[a-z0-9-]+", s)

def folder_map():
    """code id -> folder under art/character-designs/, from Kasting's docs/casting/code-id-map.md (first table)."""
    out = {}
    for line in open(CODE_ID_MAP, encoding='utf-8'):
        if not line.startswith('| `'): continue
        cells = [c.strip() for c in line.split('|')]
        cid = re.match(r"`([\w-]+)`", cells[1])
        fold = re.search(r"`((?:cast-revamp|variety-sprites|concepts)/[^`]+?)/?`", line)
        if cid and cid.group(1) not in out:
            out[cid.group(1)] = fold.group(1) if fold else None
    return out

def decode(name):
    """Decode dist/art/<name>.js (base64 data URLs) into CACHE/<name>.<key>.png. Returns {key: path}."""
    p = os.path.join(ART_JS, name + '.js')
    if not os.path.exists(p): return {}
    from PIL import Image
    os.makedirs(CACHE, exist_ok=True)
    t = open(p).read(); out = {}
    for i, m in enumerate(re.finditer(r'"?(\w+)"?\s*:\s*"data:image/\w+;base64,([A-Za-z0-9+/=]+)"', t)):
        key = m.group(1); dst = os.path.join(CACHE, f'{name}.{key}.png')
        if not os.path.exists(dst):
            Image.open(io.BytesIO(base64.b64decode(m.group(2)))).save(dst)
        out[key] = dst
    if not out:
        m = re.search(r'base64,([A-Za-z0-9+/=]+)', t)
        if m:
            dst = os.path.join(CACHE, f'{name}.png')
            if not os.path.exists(dst): Image.open(io.BytesIO(base64.b64decode(m.group(1)))).save(dst)
            out['img'] = dst
    return out
