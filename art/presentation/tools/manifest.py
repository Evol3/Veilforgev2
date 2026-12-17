"""Write art/presentation/manifest.json, previews/feature-check.png and the status table in README.md.
  python art/presentation/tools/manifest.py      (run last, after animate / fix_assets / fix_glitches / framing)"""
import json, os, sys, glob, re
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from common import *

def size(p):
    try:
        with Image.open(p) as im: return list(im.size)
    except Exception: return None

def feature_check():
    rows = []
    for cid in LIVE_IDS:
        d = os.path.join(PRES, 'animations', cid); j = load_json(os.path.join(d, f'{cid}-story.json'))
        s = Image.open(os.path.join(d, j['image'])).convert('RGBA'); b = j['dialogue_bust']; A = j['animations']
        picks = [('idle', 0)] + ([('blink', 1)] if 'blink' in A else []) + [('talk', 2)]
        tiles = []
        for an, fi in picks:
            r = A[an]['frames'][fi]
            fr = s.crop((r['x'] + b['x'], r['y'] + b['y'], r['x'] + b['x'] + b['w'], r['y'] + b['y'] + b['h']))
            bg = Image.new('RGBA', fr.size, (40, 38, 48, 255)); bg.alpha_composite(fr)
            tiles.append((f'{an}[{fi}]', bg.convert('RGB').resize((150, int(150 * fr.height / fr.width)), Image.NEAREST)))
        rows.append((cid, j['effects'], tiles))
    T = max(t.height for _, _, ts in rows for _, t in ts)
    o = Image.new('RGB', (170 + 3 * 156, len(rows) * (T + 6)), (20, 20, 24)); dr = ImageDraw.Draw(o)
    for i, (cid, e, ts) in enumerate(rows):
        y = i * (T + 6); dr.text((4, y + 4), cid, fill=(240, 220, 140))
        dr.text((4, y + 20), f"blink {e['blink']}  mouth {e['mouth_flap']}", fill=(200, 200, 200))
        for k, (lab, t) in enumerate(ts): o.paste(t, (170 + k * 156, y)); dr.text((172 + k * 156, y + 2), lab, fill=(255, 255, 255))
    o.save(os.path.join(PRES, 'previews', 'feature-check.png'))

def main():
    feature_check()
    F = load_json(os.path.join(PRES, 'framing', 'framing.json'))
    items = []
    def add(path, cid, typ, screen, source, pivot=None, extra=None):
        it = {'path': rel(path), 'character': cid, 'type': typ, 'size': size(path) if path.endswith(('.png', '.jpg', '.gif')) else None,
              'pivot': pivot, 'screen': screen, 'source': source}
        if extra: it.update(extra)
        items.append(it)
    for cid in sorted(os.listdir(os.path.join(PRES, 'animations'))):
        d = os.path.join(PRES, 'animations', cid); j = load_json(os.path.join(d, f'{cid}-story.json'))
        if not j: continue
        pv = [j['pivot']['x'], j['pivot']['y']]
        add(os.path.join(d, j['image']), cid, 'story-sheet', 'story/VN, dialogue', j['source'], pv, {'animations': list(j['animations']), 'effects': j['effects'], 'meta': rel(os.path.join(d, f'{cid}-story.json'))})
        add(os.path.join(d, f'{cid}-story.json'), cid, 'story-meta', 'story/VN, dialogue', j['source'], pv)
        add(os.path.join(d, f'{cid}-preview.gif'), cid, 'preview-gif', 'review only', j['source'])
        add(os.path.join(d, f'{cid}-contact.jpg'), cid, 'contact-sheet', 'review only', j['source'])
    for it in load_json(os.path.join(PRES, 'assets', 'portraits', 'portraits.json'))['items']:
        add(os.path.join(ROOT, it['path']), it['id'], 'portrait-padded', 'every portrait slot (use crops.<screen>.fixed)', it['source'], None, {'pad_top': it['pad_top'], 'redraw': True})
    for it in load_json(os.path.join(PRES, 'assets', 'sprites-defringed', 'report.json'))['items']:
        cid = it['path'].split('/')[-3]
        add(os.path.join(ROOT, it['path']), cid, 'sheet-defringed', 'battle (old sheets, only if still used)', it['source'], None,
            {k: it[k] for k in ('specks_removed_px', 'magenta_edge_before', 'magenta_edge_after')})
    for it in load_json(os.path.join(PRES, 'assets', 'sprite-fixes', 'fixes.json'))['items']:
        for f in it['files']:
            rv = F['revamp'].get(it['id'], {})
            src = f.replace('art/presentation/assets/sprite-fixes/' + it['id'], rv.get('source_dir', ''))
            add(os.path.join(ROOT, f), it['id'], 'sprite-fix', 'battle + story', src, rv.get('pivot_px') if 'frames' in f else None, {'status': it['status'], 'redraw': it['redraw']})
        sp = os.path.join(PRES, 'assets', 'sprite-fixes', it['id'], 'sheet.png')
        if os.path.exists(sp) and not any(i['path'] == rel(sp) for i in items):
            add(sp, it['id'], 'sprite-fix-sheet', 'battle', os.path.join(F['revamp'][it['id']]['source_dir'], 'sheet.png'), F['revamp'][it['id']]['pivot_px'])
    for p in sorted(glob.glob(os.path.join(PRES, 'previews', '*.png'))):
        add(p, None, 'preview', 'review only', None)
    add(os.path.join(PRES, 'framing', 'framing.json'), None, 'framing', 'all', 'tools/framing.py')
    add(os.path.join(PRES, 'framing', 'lineup-fix.css'), None, 'css-proof', 'lineup', 'src/components/veil/lineup.tsx')
    save_json(os.path.join(PRES, 'manifest.json'), {'schema': 'veilforge.presentation-manifest/1', 'generated_by': 'art/presentation/tools/manifest.py', 'count': len(items), 'items': items})
    # status table
    fx = {}
    for it in load_json(os.path.join(PRES, 'assets', 'sprite-fixes', 'fixes.json'))['items']:
        fx.setdefault(it['id'], []).append(it['status'])
    lines = ['| id | live unit | battle framing | story anim | blink | mouth | portrait | sheet fixes | notes |', '|---|---|---|---|---|---|---|---|---|']
    for cid, e in F['revamp'].items():
        st = e.get('story', {}); ef = st.get('effects', {})
        live = cid in LIVE_IDS
        por = ('padded, redraw' if F['characters'][cid]['portrait']['head_top_cut'] else 'crops') if live else '—'
        note = (ef.get('limits') or '')
        if note.startswith('no manual eye/mouth marks'): note = 'no eye/mouth marks yet (breathing, bob, emotes only)'
        if not e.get('pixel_png_face'): note = 'no face box: bust is a guess. ' + note
        lines.append(f"| {cid} | {'yes' if live else 'no'} | done | {'done' if st else 'missing'} | {'yes' if ef.get('blink') else 'no'} | {'yes' if ef.get('mouth_flap') else 'no'} | {por} | {', '.join(fx.get(cid, [])) or '—'} | {note[:120]} |")
    rp = os.path.join(PRES, 'README.md')
    if os.path.exists(rp):
        t = open(rp).read()
        t = re.sub(r'<!-- status:start -->.*<!-- status:end -->', '<!-- status:start -->\n' + '\n'.join(lines) + '\n<!-- status:end -->', t, flags=re.S)
        open(rp, 'w').write(t)
    print('manifest items', len(items))

if __name__ == '__main__':
    main()
