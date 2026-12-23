"""Build 'Veilforge Saeka v9 - fast cut (DaSiWa Ref2VA)' from the TEST 1 workflow.
Usage: python -I build_v9.py <TEST1.json> <object_info_all.json> <out.json>
"""
import json, sys, copy

T1 = json.load(open(sys.argv[1]))
OI = json.load(open(sys.argv[2]))
OUT = sys.argv[3]
EX = {}
for n in T1['nodes']:
    EX.setdefault(n['type'], n)
BYID = {n['id']: n for n in T1['nodes']}

nodes, links = [], []
nid = [0]; lid = [0]

def widget_names(t):
    spec = OI[t]['i']; names = []
    for sect in ('required', 'optional'):
        for k, v in spec.get(sect, {}).items():
            typ = v[0]
            if isinstance(typ, list) or typ in ('INT', 'FLOAT', 'STRING', 'BOOLEAN', 'COMBO'):
                names.append(k)
    return names

def fresh(t, title, pos, widgets=None, mode=0, size=None):
    nid[0] += 1
    if t in EX:
        n = copy.deepcopy(EX[t])
        for i in n.get('inputs', []): i['link'] = None
        for o in n.get('outputs', []): o['links'] = []
    else:
        spec = OI[t]; ins = []
        for sect in ('required', 'optional'):
            for k, v in spec['i'].get(sect, {}).items():
                typ = v[0]
                if isinstance(typ, list) or typ in ('INT', 'FLOAT', 'STRING', 'BOOLEAN', 'COMBO'):
                    ins.append({'localized_name': k, 'name': k, 'type': 'COMBO' if isinstance(typ, list) else typ, 'link': None, 'widget': {'name': k}})
                else:
                    d = {'localized_name': k, 'name': k, 'type': typ, 'link': None}
                    if sect == 'optional': d['shape'] = 7
                    ins.append(d)
        outs = [{'localized_name': nm, 'name': nm, 'type': ty, 'links': []} for ty, nm in zip(spec['o'], spec['on'])]
        n = {'type': t, 'flags': {}, 'inputs': ins, 'outputs': outs,
             'properties': {'cnr_id': 'comfy-core', 'Node name for S&R': t}, 'size': [300, 110]}
    n['id'] = nid[0]; n['pos'] = list(pos); n['mode'] = mode; n['order'] = nid[0]
    if title is not None: n['title'] = title
    elif 'title' in n: del n['title']
    if widgets is not None: n['widgets_values'] = widgets
    if size: n['size'] = size
    nodes.append(n)
    return n

def link(a, ao, b, bname):
    lid[0] += 1
    inp = next(i for i in b['inputs'] if i['name'] == bname)
    inp['link'] = lid[0]
    a['outputs'][ao]['links'].append(lid[0])
    links.append([lid[0], a['id'], ao, b['id'], b['inputs'].index(inp), a['outputs'][ao]['type']])

# ---------------- shared loaders (copied 1:1 from TEST 1, same ids order) ----------------
keep_ids = list(range(1, 20))  # UNET, LoRAs, CLIP, VAEs, noise, sampler, scheduler, NAG, neg, shift
old2new = {}
for oid in keep_ids:
    o = BYID[oid]
    n = fresh(o['type'], o.get('title'), o['pos'], copy.deepcopy(o.get('widgets_values')), o.get('mode', 0), o.get('size'))
    old2new[oid] = n
for l in T1['links']:
    _, a, ao, b, bi, ty = l
    if a in old2new and b in old2new:
        bn = old2new[b]; link(old2new[a], ao, bn, BYID[b]['inputs'][bi]['name'])
UNET, CLIP, VAE, AVAE = old2new[1], old2new[11], old2new[12], old2new[13]
NOISE, SAMP, SCHED, NAG, NEG = old2new[14], old2new[15], old2new[16], old2new[18], old2new[19]
# negative: also ban slow motion / long static holds
NEG['widgets_values'][0] += ', slow motion, floaty motion, sluggish, long static hold'
import os
HQ = os.environ.get('V9_HQ') == '1'
if HQ:
    UNET['widgets_values'][0] = 'dasiwa_minimax_h3_ref2va_v4_pruned_int8.safetensors'
    UNET['title'] = 'VIDEO MODEL: DaSiWa Ref2VA v4 NORMAL int8 (not turbo, 20 steps)'
    SCHED['widgets_values'] = ['simple', 20, 1]; SCHED['title'] = 'Steps: 20 (normal DaSiWa)'

# identity references: her MossMyth key art instead of the concept design
REF1 = fresh('LoadImage', 'IDENTITY REF 1: MossMyth card key (her current look)', [0, 2670], ['saeka_key_card.png', 'image'])
REF2 = fresh('LoadImage', 'IDENTITY REF 2: MossMyth ult key (armour + gauntlets)', [0, 3060], ['saeka_shot3_ult_x.png', 'image'])

STYLE = ("2d anime style, sakuga_style, kinetic_sakuga2. Dark fantasy 2D anime feature-film key animation in a highly detailed "
         "ink-illustration style, dense black ink linework, deep navy and black palette with glowing teal spirit fire, warm orange "
         "town lights. Never 3D, never CGI.\nShe is Saeka de Colmillo, an adult wolf girl warrior; she looks exactly like the "
         "reference images: dark brown skin, long black hair, wolf ears, gold eyes, black scale armour with gold trim, black "
         "armoured claw gauntlets with silver-steel claws, no face markings. Soft bounce on her chest and hips as she moves.\nSHOT: ")
TAIL = ("\nVery fast, snappy, high-energy anime action timing like a top-tier fight scene: sharp anticipation, explosive release, "
        "smear frames and speed lines on the fastest moment, hair, cape and tail follow through. Her mouth only ever shows a "
        "closed-lip smirk, a toothy grin or clenched fangs; her tongue always stays inside her mouth. No morphing, no flicker, "
        "no other characters, no text.\nAudio: sound effects only: {sfx}. No human vocal sounds of any kind: no moaning, no "
        "breathing, no panting, no grunts, no voices, no music.")

# (label, render_len, keep_from, keep_n, impact, start_key_file, shot text, sfx, ult_part)
SHOTS = [
 ("01 ESTABLISH", 56, 0, 30, False, 'saeka_shot1_pillar_back.png',
  "Wide moonlit gothic town at night, huge full moon. She stands on the cracked top of a tall broken stone column with her back to the camera, cape and tail whipping hard in the wind, teal spirit fire flickering on her claws. Fast push-in.",
  "howling night wind, cloth snapping", False),
 ("02 EYE SNAP", 39, 4, 16, False, None,
  "Extreme close-up of her face in profile against the night sky: her gold eye snaps open and the iris flares with light, a strand of black hair whips across.",
  "a sharp sting of energy, wind", False),
 ("03 GRIN", 39, 6, 24, False, None,
  "Tight close-up of her face, dark brown skin, wolf ears up: she turns to the viewer and her smirk breaks into a wide feral toothy grin, fangs bared, hair whipping around her face.",
  "low rumble, wind", False),
 ("04 GAUNTLET", 39, 4, 20, True, None,
  "Extreme close-up insert of her black armoured claw gauntlet clenching into a fist, then the silver-steel claws snap open and teal spirit fire ignites along every claw in one burst.",
  "metal claws snapping open, a whoosh of spirit fire igniting", False),
 ("05 CROUCH", 39, 0, 22, False, 'saeka_shot2_pillar_crouch.png',
  "Medium shot: she drops into a low feral crouch on the column top, both armoured claws gripping the edge, grinning down at the viewer, cape flaring.",
  "heavy thud, cloth and wind", False),
 ("06 CRACKS", 39, 6, 16, False, None,
  "Extreme close-up insert: her silver claws dig into the stone and glowing teal cracks race outward through the column top.",
  "stone cracking and grinding", False),
 ("07 LAUNCH", 39, 8, 20, True, None,
  "Low angle looking up: the column top explodes into rocks and dust as she launches straight up past the camera in a blur, teal fire trailing.",
  "explosive crunch, rocks shattering, powerful whoosh", False),
 ("08 MOON LEAP", 39, 4, 24, False, None,
  "Wide shot: her silhouette flies across the giant full moon high above the gothic town, cape and hair streaming, body arcing.",
  "rushing wind", False),
 ("09 DIVE", 39, 6, 18, False, None,
  "She dives straight down toward the camera, both armoured claws thrust forward wreathed in teal fire, speed lines, the town rushing up behind her.",
  "roaring rush of air, fire crackle", True),
 ("10 LANDING", 39, 8, 22, True, None,
  "She slams into the wet stone plaza in a low crouch, a ring shockwave of water and teal fire blasts outward, stones jumping.",
  "deep bass impact, water splash, stone cracking", True),
 ("11 SNARL", 39, 6, 14, False, None,
  "Tight close-up of her face: fangs clenched in a fierce snarl, gold eyes glowing, water droplets and embers flying past.",
  "low growl-like rumble of fire (not a voice)", True),
 ("12 ULT X", 56, 6, 40, True, 'saeka_shot3_ult_x.png',
  "Ultimate: she rakes both armoured claws forward in a huge X. Her attacks are claw-mark scratches: ragged torn gashes of three parallel claw marks ripped through the air with burning teal spirit-fire edges; never straight beams, never lasers, never swords or blades. The giant X claw marks blaze behind her.",
  "two vicious claw-rip slashes, a deep bass impact", True),
 ("13 SCREEN TEAR", 39, 4, 16, True, None,
  "Full-screen insert: three giant glowing teal claw marks tear diagonally across the whole frame toward the camera, the image ripping open.",
  "a huge tearing slash", True),
 ("14 BURST", 39, 4, 30, False, None,
  "Wide shot of the plaza: the X claw marks burst into a storm of teal spirit fire and a shockwave of water and stone rolls across the plaza, she stands in the middle of it.",
  "roaring fire burst, shockwave, debris", True),
 ("15 FINISHER", 39, 0, 30, False, 'saeka_shot4_x_finisher.png',
  "She holds a low wide stance with both armoured claws crossed in front of her, staring the viewer down while the teal claw trails behind her break apart into embers.",
  "hiss of fading spirit fire, embers", True),
 ("16 CARD", 73, 0, 73, False, 'saeka_key_card.png',
  "Character card: she stands confident and smug toward the camera as teal fire swirls around her raised claw; small hair and cape movement only.",
  "a soft magical shimmer and a low resonant hit", False),
]

X0, COLW = 420, 560
main_v = main_a = None; ult_v = ult_a = None; card_v = card_a = None
groups = []
t_cursor = 0
starts = {}
for i, (lab, L, kf, kn, imp, key, txt, sfx, ult) in enumerate(SHOTS):
    x = X0 + i * COLW; y = 0
    starts[lab] = t_cursor / 24.0
    if lab != "16 CARD": t_cursor += kn
    title = f"{lab} | render {L} fr | keep {kn} fr from {kf} ({kn/24:.2f}s)" + (" | IMPACT FRAMES" if imp else "")
    r2v = fresh('MiniMaxH3ReferenceToVideo', title, [x, y + 40], [STYLE + txt + TAIL.format(sfx=sfx), 1344, 768, L, 'match'], size=[520, 520])
    # add second identity ref slot
    idx = next(j for j, inp in enumerate(r2v['inputs']) if inp['name'] == 'ref_images.ref_image_0')
    r2v['inputs'].insert(idx + 1, {'localized_name': 'ref_image_1', 'name': 'ref_images.ref_image_1', 'type': 'IMAGE', 'link': None, 'shape': 7})
    link(CLIP, 0, r2v, 'clip'); link(VAE, 0, r2v, 'vae'); link(AVAE, 0, r2v, 'audio_vae')
    link(REF1, 0, r2v, 'ref_images.ref_image_0'); link(REF2, 0, r2v, 'ref_images.ref_image_1')
    pos_src = (r2v, 0)
    if key:
        ki = fresh('LoadImage', f'{lab}: start key', [x, y + 600], [key, 'image'])
        ag = fresh('MiniMaxH3AddGuide', f'{lab}: start on the key', [x + 270, y + 600], [0])
        link(r2v, 0, ag, 'positive'); link(r2v, 1, ag, 'latent'); link(VAE, 0, ag, 'vae'); link(ki, 0, ag, 'image')
        pos_src = (ag, 0)
    g = fresh('CFGGuider', 'guider (cfg 1 + NAG negative)', [x, y + 900], [1.0])
    link(NAG, 0, g, 'model'); link(pos_src[0], pos_src[1], g, 'positive'); link(NEG, 0, g, 'negative')
    s = fresh('SamplerCustomAdvanced', None, [x, y + 1040])
    link(NOISE, 0, s, 'noise'); link(g, 0, s, 'guider'); link(SAMP, 0, s, 'sampler'); link(SCHED, 0, s, 'sigmas'); link(r2v, 1, s, 'latent_image')
    vd = fresh('VAEDecode', None, [x, y + 1230]); link(s, 0, vd, 'samples'); link(VAE, 0, vd, 'vae')
    ad = fresh('VAEDecodeAudio', None, [x + 270, y + 1230]); link(s, 0, ad, 'samples'); link(AVAE, 0, ad, 'vae')
    cut = fresh('ImageFromBatch', f'CUT: keep from frame {kf}, {kn} frames', [x, y + 1330], [kf, kn])
    link(vd, 0, cut, 'image')
    acut = fresh('TrimAudioDuration', 'CUT sound: start s / length s (= frames / 24)', [x + 270, y + 1330], [round(kf / 24, 3), round(kn / 24, 3)])
    link(ad, 0, acut, 'audio')
    v_out = (cut, 0)
    if imp:
        fl = fresh('ImageFromBatch', 'IMPACT: first 2 frames', [x, y + 1480], [0, 2]); link(cut, 0, fl, 'image')
        inv = fresh('ImageInvert', 'IMPACT: negative flash', [x, y + 1610]); link(fl, 0, inv, 'image')
        con = fresh('AdjustContrast', 'IMPACT: punch (contrast)', [x, y + 1700], [1.8]); link(inv, 0, con, 'images')
        rest = fresh('ImageFromBatch', 'rest of the cut', [x + 270, y + 1480], [2, 4096]); link(cut, 0, rest, 'image')
        jb = fresh('ImageBatch', 'flash + rest', [x + 270, y + 1700]); link(con, 0, jb, 'image1'); link(rest, 0, jb, 'image2')
        v_out = (jb, 0)
    groups.append({'title': title.replace(' | render', '  |  render'), 'bounding': [x - 20, -30, COLW - 30, 1830 if imp else 1560],
                   'color': '#a1309b' if imp else ('#3f789e' if key else '#444'), 'font_size': 22, 'flags': {}})
    if lab == "16 CARD":
        card_v, card_a = v_out, (acut, 0); continue
    # main join
    if main_v is None: main_v, main_a = v_out, (acut, 0)
    else:
        jv = fresh('ImageBatch', 'join video', [x, 2000]); link(main_v[0], main_v[1], jv, 'image1'); link(v_out[0], v_out[1], jv, 'image2')
        ja = fresh('AudioConcat', 'join sound', [x + 270, 2000], ['after']); link(main_a[0], main_a[1], ja, 'audio1'); link(acut, 0, ja, 'audio2')
        main_v, main_a = (jv, 0), (ja, 0)
    if ult:
        if ult_v is None: ult_v, ult_a = v_out, (acut, 0)
        else:
            jv = fresh('ImageBatch', 'join ult video', [x, 2200]); link(ult_v[0], ult_v[1], jv, 'image1'); link(v_out[0], v_out[1], jv, 'image2')
            ja = fresh('AudioConcat', 'join ult sound', [x + 270, 2200], ['after']); link(ult_a[0], ult_a[1], ja, 'audio1'); link(acut, 0, ja, 'audio2')
            ult_v, ult_a = (jv, 0), (ja, 0)

FX = X0 + len(SHOTS) * COLW
# 21:9 crop for the full clip + name card on the cropped card
crop = fresh('ImageCrop', 'WIDESCREEN 21:9 crop (1344x576, y 96)', [FX, 2000], [1344, 576, 0, 96]); link(main_v[0], main_v[1], crop, 'image')
ccrop = fresh('ImageCrop', 'card: 21:9 crop', [FX - COLW + 270, 1500], [1344, 576, 0, 96]); link(card_v[0], card_v[1], ccrop, 'image')
nc = fresh('LoadImage', 'NAME CARD overlay', [FX, 1300], ['namecard_saeka.png', 'image'])
ncc = fresh('ImageCrop', 'name card: crop lower band (moves the name up into the 21:9 frame)', [FX + 300, 1300], [1344, 576, 0, 192]); link(nc, 0, ncc, 'image')
mc = fresh('CropMask', 'name card mask: same crop', [FX + 300, 1450], [0, 192, 1344, 576]); link(nc, 1, mc, 'mask')
im = fresh('InvertMask', None, [FX + 300, 1600]); link(mc, 0, im, 'mask')
comp = fresh('ImageCompositeMasked', 'Name card on every card frame', [FX + 600, 1450], [0, 0, False])
link(ccrop, 0, comp, 'destination'); link(ncc, 0, comp, 'source'); link(im, 0, comp, 'mask')
fv = fresh('ImageBatch', 'full clip + card', [FX + 600, 2000]); link(crop, 0, fv, 'image1'); link(comp, 0, fv, 'image2')
fa = fresh('AudioConcat', 'full sound + card', [FX + 600, 2150], ['after']); link(main_a[0], main_a[1], fa, 'audio1'); link(card_a[0], card_a[1], fa, 'audio2')

# ambience + voice (one clean track on top, never cut)
amb = fresh('LoadAudio', 'AMBIENCE bed (night wind)', [FX + 900, 2400], ['veilforge_ambience_wind_night.wav', None, ''])
ambv = fresh('AudioAdjustVolume', 'ambience volume (dB)', [FX + 1200, 2400], [-12]); link(amb, 0, ambv, 'audio')
mix = fresh('AudioMerge', 'mix: shot sound + night wind bed', [FX + 900, 2150], ['add']); link(fa, 0, mix, 'audio1'); link(ambv, 0, mix, 'audio2')
sfxv = fresh('AudioAdjustVolume', 'sound effects volume under her voice (dB)', [FX + 1200, 2150], [-8]); link(mix, 0, sfxv, 'audio')

VX, VY = X0, 2600
o = BYID[114]; va = fresh('LoadAudio', o['title'], [VX, VY], copy.deepcopy(o['widgets_values']))
o = BYID[115]; vt = fresh('PrimitiveStringMultiline', o['title'], [VX, VY + 200], copy.deepcopy(o['widgets_values']))
o = BYID[116]; vp = fresh('FB_Qwen3TTSVoiceClonePrompt', o['title'], [VX + 400, VY], copy.deepcopy(o['widgets_values']))
link(va, 0, vp, 'ref_audio'); link(vt, 0, vp, 'ref_text')
# lines placed where her mouth is NOT on screen (no lip sync yet), last one on the card
card_start = t_cursor / 24.0
line_starts = [starts["04 GAUNTLET"] + 0.1, starts["09 DIVE"], card_start + 0.4]
cur = (sfxv, 0)
for k, (oid, st) in enumerate(zip([118, 123, 128], line_starts)):
    o = BYID[oid]; lx = VX + 800 + k * 1300
    ln = fresh('FB_Qwen3TTSVoiceClone', o['title'], [lx, VY], copy.deepcopy(o['widgets_values'])); link(vp, 0, ln, 'voice_clone_prompt')
    sil = fresh('EmptyAudio', f'LINE {k+1} starts at (seconds)', [lx + 500, VY], [round(st, 2), 24000, 1])
    cat = fresh('AudioConcat', 'silence + line', [lx + 500, VY + 150], ['after']); link(sil, 0, cat, 'audio1'); link(ln, 0, cat, 'audio2')
    vol = fresh('AudioAdjustVolume', 'voice volume (dB)', [lx + 500, VY + 260], [8]); link(cat, 0, vol, 'audio')
    mg = fresh('AudioMerge', 'mix line in', [lx + 500, VY + 370], ['add']); link(cur[0], cur[1], mg, 'audio1'); link(vol, 0, mg, 'audio2')
    cur = (mg, 0)
groups.append({'title': 'HER VOICE: your locked voice, one clean track on top (placed where her mouth is off screen until lip sync is added)', 'bounding': [VX - 20, VY - 60, 4800, 700], 'color': '#8A8', 'font_size': 22, 'flags': {}})

cv = fresh('CreateVideo', None, [FX + 1500, 2000], [24, 'auto', 'sRGB', 'auto', 'none']); link(fv, 0, cv, 'images'); link(cur[0], cur[1], cv, 'audio')
sv = fresh('SaveVideo', 'FULL CLIP 21:9 → output/veilforge/v9', [FX + 1850, 2000], ['veilforge/v9/saeka_v9_fastcut' + ('_HQ' if HQ else ''), 'auto', 'auto']); link(cv, 0, sv, 'video')
umix = fresh('AudioMerge', 'ult: shot sound + wind bed', [FX + 900, 2250], ['add']); link(ult_a[0], ult_a[1], umix, 'audio1'); link(ambv, 0, umix, 'audio2')
cu = fresh('CreateVideo', None, [FX + 1500, 2250], [24, 'auto', 'sRGB', 'auto', 'none']); link(ult_v[0], ult_v[1], cu, 'images'); link(umix, 0, cu, 'audio')
su = fresh('SaveVideo', 'ULT ONLY 16:9 (dive → finisher, SFX only) → gameplay', [FX + 1850, 2250], ['veilforge/v9/saeka_v9_ULT_gameplay' + ('_HQ' if HQ else ''), 'auto', 'auto']); link(cu, 0, su, 'video')
groups.append({'title': 'JOIN: full clip (21:9 + name card + voice) | ult-only for gameplay (16:9)', 'bounding': [X0 - 20, 1960, FX + 2300 - X0, 420], 'color': '#b58b2a', 'font_size': 22, 'flags': {}})

full_frames = t_cursor + 73
ult_frames = sum(s[3] for s in SHOTS if s[8])
readme = ("**HQ version: normal (non-turbo) DaSiWa at 20 steps.** About 3x slower than the turbo v9, sharper fast frames. Steps are on the 'Steps' node (20-25 recommended).\n\n" if HQ else '') + f"""# Saeka v9: fast cut (DaSiWa Ref2VA)
Built from TEST 1 (your pick) to get closer to the reference clip's flow.

**What changed from TEST 1:**
1. **16 short shots instead of 5 long ones.** Each shot renders a short clip, then the green **CUT** node keeps only the fastest part (edit *batch_index* = first frame, *length* = how many). Close-ups, inserts and wides alternate like the reference.
2. **Impact frames** (pink groups): the first 2 frames of each big hit become a negative flash. Bypass the 5 IMPACT nodes in a shot (Ctrl+B) to turn it off; contrast is in *IMPACT: punch*.
3. **Identity reference = her MossMyth key art** (card key + ult key) instead of the concept design, to stop the costume drift TEST 1 had at 3-4.5 s.
4. **21:9 widescreen** on the full clip, with the name card moved up so it isn't cropped. The ult-only gameplay clip stays 16:9.
5. **Your voice stays one clean track** on top (never cut with the shots). Lines 1 and 2 sit where her mouth is off screen until lip sync is added; line 3 is on the card.
6. Prompts ask for very fast, snappy timing; the negative bans slow motion and floaty movement.

**Length:** full clip {full_frames} frames = **{full_frames/24:.1f} s**. Ult-only: {ult_frames} frames = {ult_frames/24:.1f} s.
**Render cost:** {sum(s[1] for s in SHOTS)} frames rendered in total (TEST 1 was 500), so expect roughly 1.5x TEST 1's time.

**To tune a shot:** change its prompt (top box), then its CUT numbers. Keys (blue groups) pin the start of shots 1, 5, 12, 15 and 16 to your key art.
"""
n = fresh('MarkdownNote', 'READ ME', [0, -700], [readme], size=[1100, 640])

wf = {k: v for k, v in T1.items() if k not in ('nodes', 'links', 'groups')}
wf['id'] = 'veilforge-saeka-v9' + ('-hq' if HQ else '')
wf['nodes'] = nodes; wf['links'] = links; wf['groups'] = groups
wf['last_node_id'] = nid[0]; wf['last_link_id'] = lid[0]
json.dump(wf, open(OUT, 'w'), indent=1)
print('nodes', len(nodes), 'links', len(links), 'full s', full_frames / 24, 'ult s', ult_frames / 24, 'render frames', sum(s[1] for s in SHOTS))
print('line starts', [round(x, 2) for x in line_starts])
