"""Build art/presentation/framing/framing.json: per-screen layout system + per-character crops/offsets.
Reads (never writes) public/veilforge/<id>.jpg, art/character-designs/cast-revamp/<id>/{pixel.png,frames/*.png},
framing/faces.json (run faces.py first) and animations/<id>/<id>-story.json when present.
  python art/presentation/tools/faces.py && python art/presentation/tools/framing.py
Re-run whenever cast-revamp gains characters: the 'revamp' block is a snapshot of that folder at run time."""
import json, os, sys, glob, datetime
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from common import *

OUT = os.path.join(PRES, 'framing', 'framing.json')
VIEWPORTS = {'390x844': (390, 844), '360x640': (360, 640)}

# ---- screens that crop the portrait JPG (1152x1728). slot = css px at 390 wide; aspect drives the crop ----
# eye_y = where the eye line sits in the slot (0 top..1 bottom); face_h = face box height / slot height;
# face_x = horizontal focal point. Rules in FRAMING_SPEC.md.
PORTRAIT_SCREENS = {
    'banner_hero':    {'slot': [390, 320], 'eye_y': 0.36, 'face_h': 0.22, 'face_x': 0.5,  'code': 'src/components/veil/bits.tsx:80 (h-80 header, object-top)'},
    'detail_header':  {'slot': [390, 320], 'eye_y': 0.36, 'face_h': 0.26, 'face_x': 0.5,  'code': 'detail route header (h-80, object-top)'},
    'lineup_leader':  {'slot': [124, 144], 'eye_y': 0.30, 'face_h': 0.30, 'face_x': 0.5,  'code': 'src/components/veil/lineup.tsx:75 (slot 0)'},
    'lineup_member':  {'slot': [124, 176], 'eye_y': 0.28, 'face_h': 0.24, 'face_x': 0.5,  'code': 'src/components/veil/lineup.tsx:75 (slots 1-4)'},
    'roster_card':    {'slot': [120, 160], 'eye_y': 0.30, 'face_h': 0.28, 'face_x': 0.5,  'code': 'roster / codex grid cards'},
    'codex_card':     {'slot': [120, 160], 'eye_y': 0.30, 'face_h': 0.28, 'face_x': 0.5,  'code': 'codex grid cards'},
    'reveal_focus':   {'slot': [390, 520], 'eye_y': 0.32, 'face_h': 0.20, 'face_x': 0.5,  'code': 'summon reveal focus (object-[center_18%])'},
    'dialogue_portrait': {'slot': [96, 96], 'eye_y': 0.42, 'face_h': 0.50, 'face_x': 0.5, 'code': 'future dialogue box bust'},
}

def portrait_crop(W, H, face, sc, pad_top=0):
    """Crop box in source px with the slot aspect, face scaled to sc['face_h'] of slot height, eye line at sc['eye_y'].
    Clamped inside the image (pad_top px at the top are generated padding: allowed but kept minimal)."""
    sw, sh = sc['slot']; asp = sw / sh
    fx, fy, fw, fh = face; fy += pad_top
    ch = fh / sc['face_h']; cw = ch * asp
    Ht = H + pad_top
    if cw > W: cw = W; ch = cw / asp
    if ch > Ht: ch = Ht; cw = ch * asp
    eye = fy + 0.45 * fh; cx = fx + fw / 2
    x0 = cx - sc['face_x'] * cw; y0 = eye - sc['eye_y'] * ch
    clamped = []
    if x0 < 0: x0 = 0; clamped.append('left')
    if x0 + cw > W: x0 = W - cw; clamped.append('right')
    if y0 < 0: y0 = 0; clamped.append('top')
    if y0 + ch > Ht: y0 = Ht - ch; clamped.append('bottom')
    box = [round(x0), round(y0), round(cw), round(ch)]
    return {'px': box, 'norm': [round(box[0] / W, 4), round(box[1] / Ht, 4), round(box[2] / W, 4), round(box[3] / Ht, 4)],
            'object_position': [round(x0 / (W - cw) * 100, 1) if W - cw > 1 else 50.0, round(y0 / (Ht - ch) * 100, 1) if Ht - ch > 1 else 0.0],
            'zoom': round(W / cw, 3), 'clamped': clamped}

def alpha_bbox(a, thr=16):
    ys, xs = np.nonzero(a > thr)
    return (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1) if len(xs) else None

def battle_entry(cid):
    fr = os.path.join(char_dir(cid), 'frames')
    files = sorted(glob.glob(os.path.join(fr, '*.png')))
    idle = [f for f in files if os.path.basename(f).startswith('idle')] or files[:1]
    a0 = np.asarray(Image.open(idle[0]).convert('RGBA'))[..., 3]
    H, W = a0.shape
    bb = alpha_bbox(a0)
    feet_rows = a0[bb[3] - 4:bb[3]] > 16
    feet_x = float(np.median(np.nonzero(feet_rows)[1])) if feet_rows.any() else (bb[0] + bb[2]) / 2
    # widest extent over every frame (weapons, attacks) relative to feet x
    ext = [bb[0], bb[1], bb[2], bb[3]]
    for f in files:
        b = alpha_bbox(np.asarray(Image.open(f).convert('RGBA'))[..., 3])
        if b: ext = [min(ext[0], b[0]), min(ext[1], b[1]), max(ext[2], b[2]), max(ext[3], b[3])]
    # core width = median opaque row width in the torso band of idle-1
    band = a0[bb[1] + int(0.25 * (bb[3] - bb[1])): bb[1] + int(0.6 * (bb[3] - bb[1]))] > 16
    rows = [np.nonzero(r)[0] for r in band if r.any()]
    core = float(np.median([r[-1] - r[0] + 1 for r in rows])) if rows else bb[2] - bb[0]
    return {'frame': [W, H], 'frames': len(files), 'idle_bbox': list(bb), 'all_frames_bbox': ext,
            'pivot_px': [round(feet_x, 1), bb[3]], 'pivot_norm': [round(feet_x / W, 4), round(bb[3] / H, 4)],
            'feet_gap_px': H - bb[3], 'content_h': bb[3] - bb[1], 'core_w': round(core, 1),
            'face_px': None}

def battle_layout(Vw, Hv, content_h_ref, core_ratio):
    # stage box measured in the live build (Playwright, 2026-12-17): mx-3 => x 12, width = viewport - 24; h-[48dvh]
    Wv = Vw - 24
    Hs = round(0.48 * Hv, 1)                     # stage = 48dvh
    m = 8 if Wv >= 375 else 6; gc = 24 if Wv >= 375 else 20
    S = (Wv - 2 * m - gc) / 2; c = S / 5
    front_y = round(Hs * 0.78, 1); back_y = round(front_y - 0.11 * Hs, 1)  # ground line = bottom-[22%]; back row 11% higher
    # figure height: 40% of the stage, capped so same-row neighbours (2 columns apart) keep >= 6 px between torsos
    fig_front = round(min(0.40 * Hs, (2 * c - 6) / core_ratio), 1); fig_back = round(0.9 * fig_front, 1)
    scale = round(fig_front / content_h_ref, 4)
    centre_out = [4, 3, 2, 1, 0]                 # party index 0 (leader) sits nearest the centre
    rows = ['front', 'back', 'front', 'back', 'front']
    allies, enemies = [], []
    for k in range(5):
        col = centre_out[k]
        ax = m + col * c; ex = Wv - m - S + (4 - col) * c
        for side, x in (('ally', ax), ('enemy', ex)):
            row = rows[k]
            (allies if side == 'ally' else enemies).append({
                'party_index': k, 'row': row, 'box': [round(x, 1), round((front_y if row == 'front' else back_y) - (fig_front if row == 'front' else fig_back), 1), round(c, 1), fig_front if row == 'front' else fig_back],
                'feet': [round(x + c / 2, 1), front_y if row == 'front' else back_y],
                'sprite_scale': scale if row == 'front' else round(scale * 0.9, 4),
                'z': 20 if row == 'front' else 10})
    core_px = round(core_ratio * fig_front, 1)
    return {'viewport': [Vw, Hv], 'stage': [Wv, Hs], 'stage_origin_in_viewport': [12, 'below header'], 'margin': m, 'centre_gap': gc, 'side_width': round(S, 2), 'column_width': round(c, 2),
            'front_feet_y': front_y, 'back_feet_y': back_y, 'figure_h_front': fig_front, 'figure_h_back': fig_back,
            'sprite_scale_front': scale, 'median_core_w_px': core_px, 'same_row_pitch': round(2 * c, 2),
            'same_row_clearance_px': round(2 * c - core_px, 1), 'allies': allies, 'enemies': enemies}

def main():
    faces = load_json(os.path.join(PRES, 'framing', 'faces.json'))
    pads = {i['id']: i for i in (load_json(os.path.join(PRES, 'assets', 'portraits', 'portraits.json'), {'items': []})['items'])}
    out = {'schema': 'veilforge.framing/1', 'generated': datetime.date.today().isoformat(), 'generated_by': 'art/presentation/tools/framing.py',
           'spec': 'art/presentation/framing/FRAMING_SPEC.md', 'snapshot_note': 'revamp block = snapshot of cast-revamp/ + variety-sprites/ at generation time; re-run faces.py then framing.py when folders change', 'screens': {}, 'battle': {}, 'characters': {}, 'revamp': {}}
    for k, v in PORTRAIT_SCREENS.items():
        out['screens'][k] = dict(v, anchor='eye line', source='portrait jpg')
    out['screens']['vn_stage'] = {'stage': 'full screen 390x844 / 360x640', 'anchor': 'feet (animation JSON pivot)', 'figure_h': '0.62 of viewport height', 'feet_y': '0.94 of viewport height (behind the dialogue box)', 'eye_line_max_y': 0.34, 'positions_x': {'left': 0.27, 'centre': 0.5, 'right': 0.73}, 'max_on_stage': 3, 'speaker_z': 'speaker above listeners; listeners dim to 70% brightness'}
    out['screens']['battle'] = {'source': 'cast-revamp frames (298x201, feet 4 px above bottom)', 'anchor': 'feet'}
    out['z_bands'] = {'background': [0, 9], 'battle_back_row': [10, 19], 'battle_front_row': [20, 29], 'acting_unit': [30, 39], 'vfx_and_damage_numbers': [40, 49], 'hud': [50, 59], 'vn_listeners': [10, 19], 'vn_speaker': [20, 29], 'dialogue_box': [50, 59], 'modal': [90, 99]}
    # revamp snapshot
    for cid in revamp_ids():
        e = battle_entry(cid)
        pf = faces['pixel'].get(cid, {})
        e['pixel_png_face'] = pf.get('face'); e['pixel_png_size'] = pf.get('size')
        e['source_dir'] = rel(char_dir(cid)); e['live_unit'] = cid in LIVE_IDS
        fx = os.path.join(PRES, 'assets', 'sprite-fixes', cid)
        if os.path.isdir(fx):
            e['fixed_copies'] = sorted(rel(os.path.join(dp, f)) for dp, _, fs in os.walk(fx) for f in fs if f.endswith('.png'))
        aj = os.path.join(PRES, 'animations', cid, f'{cid}-story.json')
        if os.path.exists(aj):
            j = load_json(aj)
            e['story'] = {'anim': rel(aj), 'frame': [j['frame_size']['w'], j['frame_size']['h']], 'pivot': [j['pivot']['x'], j['pivot']['y']],
                          'eye_line_y': j['eye_line_y'], 'dialogue_bust': j['dialogue_bust'], 'effects': j['effects']}
        out['revamp'][cid] = e
    ch = [e['content_h'] for e in out['revamp'].values()]
    cr = [e['core_w'] / e['content_h'] for e in out['revamp'].values()]
    ref = float(np.median(ch)); crm = float(np.median(cr))
    out['battle'] = {'rule': 'columns never overlap; same-row neighbours are 2 columns apart; leader nearest the centre; names off the figures',
                     'content_h_ref_px': ref, 'median_core_ratio': round(crm, 3), 'max_core_ratio': round(float(max(cr)), 3),
                     'layouts': {k: battle_layout(w, h, ref, crm) for k, (w, h) in VIEWPORTS.items()}}
    for cid, name in LIVE:
        pf = faces['portraits'][cid]
        W, H = pf['size']; pad = pads.get(cid, {}).get('pad_top', 0)
        c = {'name': name, 'portrait': {'file': pf['file'], 'size': [W, H], 'face': pf['face'], 'face_source': pf['source'],
             'head_top_cut': cid in pads, 'redraw': cid in pads,
             'fixed_file': pads[cid]['path'] if cid in pads else None, 'fixed_pad_top': pad}, 'crops': {}}
        for k, sc in PORTRAIT_SCREENS.items():
            c['crops'][k] = portrait_crop(W, H, pf['face'], sc)
            if cid in pads:
                c['crops'][k]['fixed'] = portrait_crop(W, H, pf['face'], sc, pad)
        rv = out['revamp'].get(cid)
        if rv:
            sc = out['battle']['layouts']['390x844']['sprite_scale_front']
            c['battle'] = {'frames_dir': rel(os.path.join(char_dir(cid), 'frames')), 'pivot_px': rv['pivot_px'], 'scale_390': sc,
                           'scale_360': out['battle']['layouts']['360x640']['sprite_scale_front'],
                           'offset_px': [round(rv['frame'][0] / 2 - rv['pivot_px'][0], 1), 0],
                           'note': 'offset = shift that puts the feet on the slot centre when the frame is centred'}
        aj = os.path.join(PRES, 'animations', cid, f'{cid}-story.json')
        if os.path.exists(aj):
            j = load_json(aj)
            c['story'] = {'anim': rel(aj), 'frame': [j['frame_size']['w'], j['frame_size']['h']], 'pivot': [j['pivot']['x'], j['pivot']['y']],
                          'eye_line_y': j['eye_line_y'], 'dialogue_bust': j['dialogue_bust'], 'effects': j['effects']}
        out['characters'][cid] = c
    save_json(OUT, out)
    L = out['battle']['layouts']
    for k, v in L.items():
        print(k, {kk: v[kk] for kk in ['stage', 'side_width', 'column_width', 'front_feet_y', 'back_feet_y', 'figure_h_front', 'sprite_scale_front', 'median_core_w_px', 'same_row_clearance_px']})
    print('revamp', len(out['revamp']), 'ref h', ref, 'core', round(crm, 3), 'max', out['battle']['max_core_ratio'])
    print('clamped:', {cid: {k: v['clamped'] for k, v in c['crops'].items() if v['clamped']} for cid, c in out['characters'].items() if any(v['clamped'] for v in c['crops'].values())})

if __name__ == '__main__':
    main()
