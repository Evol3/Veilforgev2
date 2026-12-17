"""Write art/presentation/manifest.json and the status table in README.md (live game version).
  python art/presentation/tools/manifest.py      (run last, after live_framing.py and story_motion.py)"""
import os, sys, glob, re
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from common import PRES, rel, load_json, save_json

def size(p):
    try:
        with Image.open(p) as im: return list(im.size)
    except Exception: return None

def kind(r):
    if '/prototype-obsolete/' in r: return 'obsolete'
    if r.endswith('-motion.json'): return 'story-motion'
    if r.endswith('-preview.gif'): return 'motion-preview-gif'
    if r.endswith('clips.json'): return 'story-clips'
    if '/sprite-fixes/' in r: return 'sprite-fix (4x4 revamp layout, reference for redraws)'
    if '/previews/' in r: return 'preview'
    if '/audit/' in r: return 'audit'
    if '/framing/' in r: return 'framing'
    if '/tools/' in r: return 'tool'
    return 'doc'

def main():
    F = load_json(os.path.join(PRES, 'framing', 'framing.json'))
    items = []
    for p in sorted(glob.glob(os.path.join(PRES, '**', '*'), recursive=True)):
        if os.path.isdir(p) or '__pycache__' in p: continue
        r = rel(p); k = kind(r)
        if k == 'obsolete': continue
        it = dict(path=r, type=k, bytes=os.path.getsize(p))
        if p.endswith(('.png', '.gif', '.jpg')): it['size'] = size(p)
        m = re.search(r'/animations/([^/]+)/', r) or re.search(r'/sprite-fixes/([^/]+)/', r)
        if m: it['folder'] = m.group(1)
        items.append(it)
    items.append(dict(path='art/presentation/audit/prototype-obsolete/', type='obsolete', note='prototype audit, kept for history'))
    save_json(os.path.join(PRES, 'manifest.json'), dict(schema='veilforge.presentation-manifest/2', target='veilforge-game 0.10.1 (13fd501)',
              generated_by='art/presentation/tools/manifest.py', count=len(items), items=items))
    fixes = {it['id']: it['status'] for it in load_json(os.path.join(PRES, 'assets', 'sprite-fixes', 'fixes.json'))['items']}
    lines = ['| game id | name | folder | painting in game | story motion | preview | battle sheet now | idle too wide at 640x360 | sheet fix |', '|---|---|---|---|---|---|---|---|---|']
    for cid, e in F['characters'].items():
        fold = (e.get('presentation_folder') or '').split('/')[-1]
        if not fold: continue
        b = e.get('battle') or {}
        lines.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            cid if not cid.startswith('(none)') else '—', e['name'], fold,
            'yes (old look)' if e.get('painting') else 'no',
            'yes' if os.path.exists(os.path.join(PRES, 'animations', fold, fold + '-motion.json')) else 'no',
            'yes' if os.path.exists(os.path.join(PRES, 'animations', fold, fold + '-preview.gif')) else '—',
            ('%dx%d' % tuple(b['cell'])) if b else ('on hold' if e.get('on_hold') else '—'),
            'yes' if b.get('crowding_640x360') else '', fixes.get(fold, '')))
    rp = os.path.join(PRES, 'README.md'); s = open(rp).read()
    s = re.sub(r'<!-- status:start -->.*<!-- status:end -->', '<!-- status:start -->\n' + '\n'.join(lines) + '\n<!-- status:end -->', s, flags=re.S)
    open(rp, 'w').write(s)
    print(len(items), 'manifest items;', len(lines) - 2, 'status rows')

if __name__ == '__main__':
    main()
