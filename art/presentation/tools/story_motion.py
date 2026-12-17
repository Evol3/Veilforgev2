"""Story motion for paintings (replaces the old pixel-sprite story sheets).
The live game shows only paintings in story scenes (person(), veilforge-game/src/view/places.js:19), so story
animation is a small set of keyframed transforms that person() can apply: dx, dy, scale, alpha, tint, flash.
Writes animations/clips.json, animations/<folder>/<folder>-motion.json for all 44 character folders, and a small
preview GIF on the real in-game painting for every folder whose fighter has one (dist/art/<id>.js 'full').
usage: python art/presentation/tools/story_motion.py [--no-gif] [--ids a,b]
"""
import os, sys, math, json
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from common import PRES, save_json, revamp_ids
from live_common import units, folder_map, decode

# t in seconds; values multiply (s, a, tint) or add (dx, dy in stage units, flash)
CLIPS = {
 'idle_breathe': dict(loop=True, dur=4.0, keys=[dict(t=0, s=1, dy=0), dict(t=2.0, s=1.008, dy=-2), dict(t=4.0, s=1, dy=0)], use='always, every painting on screen; phase-shift each slot'),
 'talk': dict(loop=True, dur=0.6, keys=[dict(t=0, dy=0), dict(t=0.15, dy=-5), dict(t=0.3, dy=0), dict(t=0.45, dy=-2), dict(t=0.6, dy=0)], use='while the line is typing, speaker only'),
 'quiet': dict(loop=False, dur=0.5, keys=[dict(t=0, s=1, tint=[1, 1, 1]), dict(t=0.5, s=0.99, tint=[0.9, 0.9, 0.95])], use='whisper, quietly, barely, low: no talk bob, slightly smaller and dimmer'),
 'happy': dict(loop=False, dur=0.5, keys=[dict(t=0, dy=0), dict(t=0.12, dy=-18, s=1.01), dict(t=0.25, dy=0), dict(t=0.35, dy=-8), dict(t=0.5, dy=0, s=1)], use='delighted, smiling, laughing, cheerful'),
 'surprised': dict(loop=False, dur=0.35, keys=[dict(t=0, dy=0, s=1, flash=0), dict(t=0.06, dy=-14, s=1.025, flash=0.25), dict(t=0.35, dy=-4, s=1.01, flash=0)], use='surprised, startled, shocked; hold the end pose until the line ends'),
 'angry': dict(loop=False, dur=0.45, keys=[dict(t=0, dx=0, tint=[1, 1, 1])] + [dict(t=0.05 * i, dx=(8 if i % 2 else -8) * (1 - i / 9), tint=[1, 0.86, 0.84]) for i in range(1, 9)] + [dict(t=0.45, dx=0, tint=[1, 0.92, 0.9])], use='angry, through her teeth, snapping, shouting'),
 'sad': dict(loop=False, dur=0.8, keys=[dict(t=0, dy=0, tint=[1, 1, 1]), dict(t=0.8, dy=10, s=0.99, tint=[0.85, 0.88, 1])], use='sad, hurt, tired, after a long time; hold'),
 'nod': dict(loop=False, dur=0.5, keys=[dict(t=0, dy=0), dict(t=0.12, dy=7), dict(t=0.25, dy=0), dict(t=0.37, dy=5), dict(t=0.5, dy=0)], use='agreeing, gently, calm'),
 'hit': dict(loop=False, dur=0.3, keys=[dict(t=0, dx=0, flash=0), dict(t=0.04, dx=-14, flash=0.6), dict(t=0.12, dx=6, flash=0.2), dict(t=0.3, dx=0, flash=0)], use='struck, pain, recoil in a scene'),
 'enter': dict(loop=False, dur=0.29, keys=[dict(t=0, dx=-200, a=0), dict(t=0.29, dx=0, a=1)], ease='out', use='already in vn.js (in += dt*3.5, slide 200); listed so the curve is in one place. dx sign: away from centre'),
 'exit': dict(loop=False, dur=0.3, keys=[dict(t=0, dx=0, a=1), dict(t=0.3, dx=-200, a=0)], ease='in', use='leaving the scene; dx sign: away from centre'),
}
MOODS = {
 'happy': ['delighted', 'smiling', 'smile', 'laugh', 'grin', 'cheer', 'bright', 'teasing', 'warm'],
 'surprised': ['surprised', 'startled', 'shock', 'gasp', 'wide-eyed', 'what'],
 'angry': ['angry', 'teeth', 'snap', 'shout', 'furious', 'cold', 'sharp', 'gruff', 'strained'],
 'sad': ['sad', 'hurt', 'tired', 'after a long time', 'very small', 'breaking', 'tears'],
 'quiet': ['whisper', 'quiet', 'barely', 'low', 'very still', 'inner', 'not looking', 'not turning', 'flat'],
 'nod': ['gently', 'calm', 'soft', 'agree'],
}
NOT_DONE = {'blink': 'Not done: paintings are flat 800x1200 images with no eye layer. Blink needs a closed-eye overlay per painting (could be made when the new G1 paintings arrive).',
            'mouth_flap': 'Not done for the same reason; the talk bob stands in for it.'}

def ease(q, kind):
    return 1 - (1 - q) ** 3 if kind == 'out' else q ** 3 if kind == 'in' else q * q * (3 - 2 * q)

def sample(clip, t):
    ks = clip['keys']; t = t % clip['dur'] if clip.get('loop') else min(t, clip['dur'])
    out = dict(dx=0.0, dy=0.0, s=1.0, a=1.0, tint=[1, 1, 1], flash=0.0)
    for key in out:
        pts = [(k['t'], k[key]) for k in ks if key in k]
        if not pts: continue
        if t <= pts[0][0]: out[key] = pts[0][1]; continue
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            if t0 <= t <= t1:
                q = ease((t - t0) / max(1e-6, t1 - t0), clip.get('ease', 'inout'))
                out[key] = [a + (b - a) * q for a, b in zip(v0, v1)] if isinstance(v0, list) else v0 + (v1 - v0) * q
                break
        else: out[key] = pts[-1][1]
    return out

def render(paint, face_y, st, H=140, W=124, stageW=1600):
    """One preview frame: the painting alone in the VN slot (x .5, fy 265, w G.W*.35) on a 640x360-like stage, cropped to W px."""
    k = H / 900; pw = max(stageW * .35 * 1.12, 900 * paint.width / paint.height * 1.02) * st['s']; ph = pw * paint.height / paint.width
    y = min(0, max(900 - ph, 265 - face_y / 100 * ph)) + st['dy']
    x = stageW / 2 + st['dx'] - pw / 2
    img = Image.new('RGB', (W, H), (26, 22, 44))
    pw_px, ph_px = max(1, round(pw * k)), max(1, round(ph * k))
    p = np.asarray(paint.resize((pw_px, ph_px), Image.BILINEAR)).astype(np.float32) / 255
    p = p * np.array(st['tint'], np.float32) + st['flash'] * (1 - p)
    vy = (np.arange(ph_px) / ph_px)[:, None]; sy = (y + vy * ph) / 900
    vx = (np.arange(pw_px) / pw_px)[None, :] + (sy - .5) * .16
    d = np.minimum(vx - .085, 1 - .085 - vx)
    m = np.clip(d / .004, 0, 1)[..., None] * st['a']
    border = (np.abs(d - .012) < .006)[..., None] * .8
    p = p * (1 - border) + border
    ox = round((x - (stageW / 2 - W / k / 2)) * k); oy = round(y * k)
    canvas = np.asarray(img).astype(np.float32) / 255
    x0, y0 = max(0, ox), max(0, oy); x1, y1 = min(W, ox + pw_px), min(H, oy + ph_px)
    if x1 > x0 and y1 > y0:
        sl = (slice(y0 - oy, y1 - oy), slice(x0 - ox, x1 - ox))
        canvas[y0:y1, x0:x1] = canvas[y0:y1, x0:x1] * (1 - m[sl]) + p[sl] * m[sl]
    out = Image.fromarray((np.clip(canvas, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(out); d.rectangle([0, H - 28, W, H], fill=(14, 12, 28)); return out, d

SEQ = ['enter', 'idle_breathe', 'talk', 'happy', 'surprised', 'angry', 'sad', 'nod', 'hit', 'exit']
def gif(paint, face_y, name, dst, fps=6):
    frames = []
    for c in SEQ:
        clip = CLIPS[c]; dur = 1.5 if c == 'idle_breathe' else 1.0 if c == 'talk' else clip['dur'] + 0.25
        for i in range(int(dur * fps)):
            st = sample(clip, i / fps)
            if c == 'idle_breathe':   # exaggerate x3 in the preview so the 4 s breath reads in 2 s
                st['s'] = 1 + (st['s'] - 1) * 3; st['dy'] *= 3
            im, d = render(paint, face_y, st); d.text((4, im.height - 27), name, fill=(255, 220, 120)); d.text((4, im.height - 14), c.replace('_', ' '), fill=(200, 200, 230))
            frames.append(im)
    pal = frames[len(frames) // 3].quantize(64, dither=Image.Dither.NONE)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    q[0].save(dst, save_all=True, append_images=q[1:], duration=int(1000 / fps), loop=0, optimize=True)

def main():
    args = sys.argv[1:]; only = None
    if '--ids' in args: only = set(args[args.index('--ids') + 1].split(','))
    U, FM = units(), folder_map()
    by_folder = {v.split('/')[-1]: k for k, v in FM.items() if v and not v.startswith('concepts/')}
    root = os.path.join(PRES, 'animations')
    save_json(os.path.join(root, 'clips.json'), dict(schema='veilforge.storymotion/1', applies_to='person(id,o) in veilforge-game/src/view/places.js:19',
        fields=dict(dx='stage units added to o.x', dy='stage units added after the clamp (needs (o.dy||0)*0 changed to o.dy||0)', s='multiplies o.w; person() keeps the eye line fixed, so it scales around the eyes', a='multiplies o.alpha', tint='multiplies o.tint', flash='added to o.flash'),
        clips=CLIPS, moods=MOODS, mood_rule='lowercase the (mood) text from **NAME** (mood): words; first clip whose keyword is in it wins; otherwise talk', not_done=NOT_DONE))
    n = g = 0
    for fid in revamp_ids():
        if only and fid not in only: continue
        cid = by_folder.get(fid); u = U.get(cid) if cid else None
        art = decode(cid) if cid else {}
        d = os.path.join(root, fid); os.makedirs(d, exist_ok=True)
        rec = dict(schema='veilforge.storymotion/1', folder=fid, game_id=cid, name=u['name'] if u else None,
                   painting=(cid + '.full') if 'full' in art else None, face=u['face'] if u else None,
                   clips='../clips.json', preview=(fid + '-preview.gif') if 'full' in art else None,
                   status='ready to use with the painting now in the game' if 'full' in art else
                           ('in the game on hold, no painting yet: speaks by name only until a painting exists; clips apply unchanged when it does' if cid else 'no id in the live game yet'),
                   note='The painting in the game is the old look; G1 asks for new paintings. The clips are relative to the eye line, so they carry over.')
        save_json(os.path.join(d, fid + '-motion.json'), rec); n += 1
        if 'full' in art and '--no-gif' not in args:
            dst = os.path.join(d, fid + '-preview.gif')
            gif(Image.open(art['full']).convert('RGB'), u['face'][1], u['name'], dst); g += 1
    print(n, 'motion files,', g, 'GIFs')

if __name__ == '__main__':
    main()
