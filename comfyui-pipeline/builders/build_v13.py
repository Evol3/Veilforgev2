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
HQ = os.environ.get('V13_HQ') == '1'
if HQ:
    UNET['widgets_values'][0] = 'dasiwa_minimax_h3_ref2va_v4_pruned_int8.safetensors'
    UNET['title'] = 'VIDEO MODEL: DaSiWa Ref2VA v4 NORMAL int8 (not turbo, 20 steps)'
    SCHED['widgets_values'] = ['simple', 25, 1]; SCHED['title'] = 'Steps: 25 (normal DaSiWa, as in DaSiWa\'s own workflow)'
    SAMP['widgets_values'] = ['res_multistep']; SAMP['title'] = 'Sampler: res_multistep (DaSiWa non-turbo setting)'
    old2new[17]['widgets_values'] = [11.0, 4.0]; old2new[17]['title'] = 'Sigma shift video 11 / audio 4 (DaSiWa non-turbo range)'

# identity references: her MossMyth key art instead of the concept design
REF1 = fresh('LoadImage', 'IDENTITY REF 1: MossMyth card key (her current look)', [0, 2670], ['saeka_key_card.png', 'image'])
REF2 = fresh('LoadImage', 'IDENTITY REF 2: MossMyth ult key (armour + gauntlets)', [0, 3060], ['saeka_shot3_ult_x.png', 'image'])

# ---- v10: speech is now allowed (her lines come in as audio guides), so unban speech in the negative ----
NEG['widgets_values'][0] = NEG['widgets_values'][0].replace(', human voice, speech, singing, music', ', singing, music, other voices, second speaker').replace('vocalizations, ', '')
REF1['title'] = '<Picture 1> IDENTITY: MossMyth card key'; REF2['title'] = '<Picture 2> IDENTITY: MossMyth ult key'

HEAD = ("Dark fantasy 2D anime feature film, top-tier sakuga fight animation: highly detailed ink-illustration style, dense black ink "
        "linework, deep navy and black night palette, glowing teal spirit fire, warm orange town lights. Never 3D, never CGI. "
        "sakuga_style, kinetic_sakuga2.\n\n"
        "subject_definitions: <Subject 1> is Saeka de Colmillo, an adult wolf-girl warrior (S1): dark brown skin, long black hair, "
        "black wolf ears, gold eyes, black scale chest armour with gold trim that always stays on, black fur-trimmed cape, black wolf "
        "tail, black armoured claw gauntlets with silver-steel claws wreathed in teal spirit fire, no face markings. She appears in "
        "<Picture 1> and <Picture 2>. <Audio 1> is her own voice speaking her line in this sequence.\n\n")
RET = ("retention_analysis: <Subject 1> fully_preserved from <Picture 1> and <Picture 2> (face, hair, ears, skin tone, armour, "
       "gauntlets, cape, tail). Her weapons are only her claws: attacks are ragged three-line claw-mark scratches with burning teal "
       "edges, never swords, blades, beams or lasers. <Audio 1> fully_copy: her spoken line uses exactly the voice, words and "
       "delivery of <Audio 1>, lip-synced on screen.\n\n")
TIMING = (" Animation timing throughout: very fast and snappy, sharp anticipation then explosive release, smear frames and speed "
          "lines on the fastest moments, hair, cape and tail follow through with weight; every cut lands on an action beat so the "
          "motion carries across the cut. Her mouth shows a smirk, a toothy grin or clenched fangs, and moves only when she speaks; "
          "her tongue stays inside her mouth.\n\n")

SEQS = [
 dict(name='SEQ A  Awakening on the pillar', L=175, cont=False,
  summary="summary: keyframe completion. A 7-second fast-cut anime opening: Saeka wakes on a broken pillar above a moonlit gothic town, taunts the viewer and launches into the sky.",
  shots=("detailed_description: [Shot 1] Wide moonlit gothic town at night under a huge full moon; <Subject 1> stands on the cracked top of a tall broken stone column with her back to the camera, cape and tail whipping hard in the wind; the camera pushes in fast. "
         "[Shot 2] At 00:01.400, the camera cuts to an extreme close-up of her face in profile: her gold eye snaps open and the iris flares with light. "
         "[Shot 3] At 00:02.000, the camera cuts to a close-up of her face turned to the viewer with a smug smirk; <Subject 1> (S1) says in the voice of <Audio 1>, low and sassy, <d>[English] Tch... too slow.</d> and her lips move with the words. "
         "[Shot 4] At 00:03.300, the camera cuts to an extreme close-up of her black armoured gauntlet: it clenches, the silver claws snap open and teal spirit fire ignites along every claw in one burst, with a single white impact flash frame. "
         "[Shot 5] At 00:04.100, the camera cuts to a medium shot: she drops into a low feral crouch on the column top, both claws gripping the edge, grinning down at the viewer. "
         "[Shot 6] At 00:05.200, the camera cuts to an extreme close-up: her claws dig into the stone and glowing teal cracks race outward. "
         "[Shot 7] At 00:05.900, the camera cuts to a low angle looking up: the column top explodes into rocks and dust as she launches straight up past the camera in a blur in an embedding:minimaxh3_spiral_ascent spiral of teal fire."),
  sound="overall_soundscape: Howling night wind and snapping cloth, a sharp energy sting on the eye flare, metal claws snapping open and spirit fire igniting with a whoosh, stone grinding and cracking, then an explosive crunch and a powerful whoosh of take-off. Only one voice: her single spoken line.",
  keys=[(0, 'saeka_shot1_pillar_back.png', 'Shot 1 key'), (98, 'saeka_shot2_pillar_crouch.png', 'Shot 5 key (4.08 s)')],
  line=(0, 50), flashes=[79, 142]),
 dict(name='SEQ B  Hunt and X ultimate', L=175, cont=True,
  summary="summary: video continuation + keyframe completion. Continues straight from the launch: she flies across the moon, dives, lands on the plaza and unleashes her X claw ultimate.",
  shots=("detailed_description: [Shot 1] Continuing the launch, a wide shot: her silhouette flies across the giant full moon high above the gothic town, cape and hair streaming, body arcing over. "
         "[Shot 2] At 00:01.300, the camera cuts to her diving straight down toward the camera, both armoured claws thrust forward wreathed in teal fire, speed lines, the town rushing up behind her; <Subject 1> (S1) shouts in the voice of <Audio 1> <d>[English] Gotcha!</d> with her lips moving. "
         "[Shot 3] At 00:02.300, the camera cuts to a wide shot: she slams into the wet stone plaza in a low crouch, a ring shockwave of water and teal fire blasts outward, with a single white impact flash frame. "
         "[Shot 4] At 00:03.100, the camera cuts to a tight close-up of her face: fangs clenched in a fierce snarl, gold eyes glowing, water droplets and embers flying past. "
         "[Shot 5] At 00:03.700, the camera cuts to a low wide shot: she rakes both armoured claws forward in a huge X; giant X-shaped claw marks of three ragged parallel gashes with burning teal edges tear open the air behind her. "
         "[Shot 6] At 00:05.200, the camera cuts to a full-screen insert: three giant glowing teal claw marks rip diagonally across the whole frame toward the camera, with a single white impact flash frame. "
         "[Shot 7] At 00:05.900, the camera cuts to a wide shot of the plaza: the X claw marks burst embedding:minimaxh3_art_is_explosion into a storm of teal spirit fire and a shockwave of water and stone rolls outward, she stands in the middle of it."),
  sound="overall_soundscape: Rushing wind, a roaring dive with fire crackle, a deep bass impact with water splash and cracking stone, a low fire rumble, two vicious claw-rip slashes and a huge tearing slash, then a roaring fire burst and shockwave. Only one voice: her single shouted line.",
  keys=[(89, 'saeka_shot3_ult_x.png', 'Shot 5 key: X ult (3.7 s)')],
  line=(1, 36), flashes=[55, 89, 125]),
 dict(name='SEQ C  Finisher and card', L=141, cont=True,
  summary="summary: video continuation + keyframe completion. Continues from the burst: the fire clears, she holds her finisher pose, then turns smug to camera for her character card and says her name.",
  shots=("detailed_description: [Shot 1] Continuing from the firestorm, the teal fire and smoke tear apart and clear around her. "
         "[Shot 2] At 00:00.900, the camera cuts to a low wide shot: she holds a low wide stance with both armoured claws crossed in front of her, staring the viewer down while the teal claw trails behind her break apart into embers. "
         "[Shot 3] At 00:02.200, the camera cuts to a medium shot for her character card: she stands confident and smug toward the camera, teal fire swirling around her raised claw; <Subject 1> (S1) says in the voice of <Audio 1>, slow, smug and raspy, <d>[English] Saeka de Colmillo. Try to keep up, cariño.</d> and her lips move with the words. Only small hair and cape movement."),
  sound="overall_soundscape: The hiss of fading spirit fire and crackling embers, a low rumble settling, then a soft magical shimmer and a low resonant hit. Only one voice: her single spoken line.",
  keys=[(22, 'saeka_shot4_x_finisher.png', 'Shot 2 key: finisher (0.9 s)'), (53, 'saeka_key_card.png', 'Shot 3 key: card (2.2 s)')],
  line=(2, 60), flashes=[], card_from=53),
]

if not HQ:
    UNET['title'] = 'VIDEO MODEL: DaSiWa Ref2VA v4 TURBO int8 (8 steps)'
    SCHED['widgets_values'] = ['simple', 8, 1]; SCHED['title'] = 'Steps: 8 (DaSiWa turbo "quality" preset)'
    old2new[17]['widgets_values'] = [7.0, 5.0]; old2new[17]['title'] = 'Sigma shift video 7 / audio 5 (DaSiWa turbo setting; audio 5 = cleaner voice)'
groups = []
# voice: locked voice + 3 lines (same nodes as TEST 1)
VX, VY = 420, 2700
o = BYID[114]; va = fresh('LoadAudio', o['title'], [VX, VY], copy.deepcopy(o['widgets_values']))
o = BYID[115]; vt = fresh('PrimitiveStringMultiline', o['title'], [VX, VY + 200], copy.deepcopy(o['widgets_values']))
o = BYID[116]; vp = fresh('FB_Qwen3TTSVoiceClonePrompt', o['title'], [VX + 400, VY], copy.deepcopy(o['widgets_values']))
link(va, 0, vp, 'ref_audio'); link(vt, 0, vp, 'ref_text')
LINES = []
for k, oid in enumerate([118, 123, 128]):
    o = BYID[oid]
    ln = fresh('FB_Qwen3TTSVoiceClone', o['title'] + '  (fed to the video model as a lip-sync guide)', [VX + 800 + k * 520, VY], copy.deepcopy(o['widgets_values']))
    link(vp, 0, ln, 'voice_clone_prompt'); LINES.append(ln)
groups.append({'title': "HER VOICE: your locked voice. Each line is pinned into the video at its frame, so her lips move to YOUR voice", 'bounding': [VX - 20, VY - 60, 2500, 640], 'color': '#8A8', 'font_size': 22, 'flags': {}})

def flash_chain(src, idx, x, y):
    a = fresh('ImageFromBatch', f'before flash (0..{idx-1})', [x, y], [0, idx]); link(src[0], src[1], a, 'image')
    f = fresh('ImageFromBatch', f'IMPACT frames {idx}-{idx+1}', [x, y + 130], [idx, 2]); link(src[0], src[1], f, 'image')
    inv = fresh('ImageInvert', 'negative flash', [x, y + 260]); link(f, 0, inv, 'image')
    con = fresh('AdjustContrast', 'punch', [x, y + 350], [1.8]); link(inv, 0, con, 'images')
    r = fresh('ImageFromBatch', f'after flash ({idx+2}..)', [x + 300, y], [idx + 2, 4096]); link(src[0], src[1], r, 'image')
    j1 = fresh('ImageBatch', None, [x + 300, y + 130]); link(a, 0, j1, 'image1'); link(con, 0, j1, 'image2')
    j2 = fresh('ImageBatch', None, [x + 300, y + 260]); link(j1, 0, j2, 'image1'); link(r, 0, j2, 'image2')
    return (j2, 0)

SX, SW = 420, 2300
seq_out = []
prev_tail = None
for si, S in enumerate(SEQS):
    x = SX + si * SW
    prompt = HEAD + S['summary'] + "\n\n" + RET + S['shots'] + TIMING + S['sound'] + "\n\nnon_diegetic_music: N/A"
    r2v = fresh('MiniMaxH3ReferenceToVideo', f"{S['name']} | {S['L']} frames ({S['L']/24:.1f} s) | multi-shot prompt", [x, 40], [prompt, 1344, 768, S['L'], 'match'], size=[620, 700])
    idx = next(j for j, inp in enumerate(r2v['inputs']) if inp['name'] == 'ref_images.ref_image_0')
    r2v['inputs'].insert(idx + 1, {'localized_name': 'ref_image_1', 'name': 'ref_images.ref_image_1', 'type': 'IMAGE', 'link': None, 'shape': 7})
    link(CLIP, 0, r2v, 'clip'); link(VAE, 0, r2v, 'vae'); link(AVAE, 0, r2v, 'audio_vae')
    link(REF1, 0, r2v, 'ref_images.ref_image_0'); link(REF2, 0, r2v, 'ref_images.ref_image_1')
    ia = next(j for j, inp in enumerate(r2v['inputs']) if inp['name'] == 'ref_audios')
    r2v['inputs'].insert(ia + 1, {'localized_name': 'ref_audio_0', 'name': 'ref_audios.ref_audio_0', 'type': 'AUDIO', 'link': None, 'shape': 7})
    link(LINES[S['line'][0]], 0, r2v, 'ref_audios.ref_audio_0')
    pos = (r2v, 0); gy = 780
    if S['cont']:
        ag = fresh('MiniMaxH3AddGuide', 'CONTINUE: first 5 frames = last 5 frames of the previous sequence', [x, gy], [0])
        link(pos[0], pos[1], ag, 'positive'); link(r2v, 1, ag, 'latent'); link(VAE, 0, ag, 'vae'); link(prev_tail[0], prev_tail[1], ag, 'image')
        pos = (ag, 0); gy += 160
    for (fi, fn, lab) in S['keys']:
        li = fresh('LoadImage', lab, [x + 330, gy], [fn, 'image'])
        ag = fresh('MiniMaxH3AddGuide', f'PIN key at frame {fi}', [x, gy], [fi])
        link(pos[0], pos[1], ag, 'positive'); link(r2v, 1, ag, 'latent'); link(VAE, 0, ag, 'vae'); link(li, 0, ag, 'image')
        pos = (ag, 0); gy += 330
    li, lf = S['line']
    ag = fresh('MiniMaxH3AddGuide', f'VOICE LINE {li+1} pinned at frame {lf} ({lf/24:.2f} s): lips follow your voice', [x, gy], [lf])
    link(pos[0], pos[1], ag, 'positive'); link(r2v, 1, ag, 'latent'); link(AVAE, 0, ag, 'audio_vae'); link(LINES[li], 0, ag, 'audio')
    pos = (ag, 0); gy += 180
    g = fresh('CFGGuider', 'guider (cfg 1 + NAG negative)', [x + 680, 40], [1.0])
    link(NAG, 0, g, 'model'); link(pos[0], pos[1], g, 'positive'); link(NEG, 0, g, 'negative')
    s = fresh('SamplerCustomAdvanced', None, [x + 680, 190])
    link(NOISE, 0, s, 'noise'); link(g, 0, s, 'guider'); link(SAMP, 0, s, 'sampler'); link(SCHED, 0, s, 'sigmas'); link(r2v, 1, s, 'latent_image')
    vd = fresh('VAEDecode', None, [x + 680, 380]); link(s, 0, vd, 'samples'); link(VAE, 0, vd, 'vae')
    ad = fresh('VAEDecodeAudio', None, [x + 950, 380]); link(s, 0, ad, 'samples'); link(AVAE, 0, ad, 'vae')
    tail = fresh('ImageFromBatch', 'last 5 frames → next sequence', [x + 1300, 40], [S['L'] - 5, 5]); link(vd, 0, tail, 'image')
    prev_tail = (tail, 0)
    v = (vd, 0); a = (ad, 0)
    if S['cont']:
        d = fresh('ImageFromBatch', 'drop the 5 shared frames', [x + 680, 500], [5, 4096]); link(vd, 0, d, 'image'); v = (d, 0)
        da = fresh('TrimAudioDuration', 'drop the shared 5 frames of sound', [x + 950, 500], [round(5 / 24, 4), 60.0]); link(ad, 0, da, 'audio'); a = (da, 0)
    off = 5 if S['cont'] else 0
    fy = 650
    for fl in S['flashes']:
        v = flash_chain(v, fl - off, x + 680, fy); fy += 500
    groups.append({'title': S['name'] + f"  |  {S['L']} frames  |  edit the prompt (top), the PIN frame numbers and the IMPACT frame numbers",
                   'bounding': [x - 20, -30, SW - 60, max(gy, fy) + 60], 'color': '#3f789e', 'font_size': 22, 'flags': {}})
    seq_out.append((v, a, S))

# join A + B (+ crop 21:9) ; C split into pre-card / card (name card on card frames)
J = SX + 3 * SW
(vA, aA, _), (vB, aB, _), (vC, aC, SC) = seq_out
jab = fresh('ImageBatch', 'A + B', [J, 1500]); link(vA[0], vA[1], jab, 'image1'); link(vB[0], vB[1], jab, 'image2')
cpre = fresh('ImageFromBatch', 'C before the card', [J, 1650], [0, SC['card_from'] - 5]); link(vC[0], vC[1], cpre, 'image')
ccard = fresh('ImageFromBatch', 'C card frames', [J, 1780], [SC['card_from'] - 5, 4096]); link(vC[0], vC[1], ccard, 'image')
jabc = fresh('ImageBatch', 'A + B + C (before card)', [J + 300, 1500]); link(jab, 0, jabc, 'image1'); link(cpre, 0, jabc, 'image2')
crop = fresh('ImageCrop', 'WIDESCREEN 21:9 (1344x576, y 96)', [J + 600, 1500], [1344, 576, 0, 96]); link(jabc, 0, crop, 'image')
ccrop = fresh('ImageCrop', 'card: 21:9', [J + 300, 1780], [1344, 576, 0, 96]); link(ccard, 0, ccrop, 'image')
nc = fresh('LoadImage', 'NAME CARD overlay', [J, 1950], ['namecard_saeka.png', 'image'])
ncc = fresh('ImageCrop', 'name card: lower band', [J + 300, 1950], [1344, 576, 0, 192]); link(nc, 0, ncc, 'image')
mc = fresh('CropMask', 'mask: lower band', [J + 300, 2100], [0, 192, 1344, 576]); link(nc, 1, mc, 'mask')
im = fresh('InvertMask', None, [J + 600, 2100]); link(mc, 0, im, 'mask')
comp = fresh('ImageCompositeMasked', 'Name card on the card frames', [J + 600, 1780], [0, 0, False])
link(ccrop, 0, comp, 'destination'); link(ncc, 0, comp, 'source'); link(im, 0, comp, 'mask')
full = fresh('ImageBatch', 'full clip', [J + 900, 1500]); link(crop, 0, full, 'image1'); link(comp, 0, full, 'image2')
a1 = fresh('AudioConcat', 'A + B sound', [J, 2300], ['after']); link(aA[0], aA[1], a1, 'audio1'); link(aB[0], aB[1], a1, 'audio2')
a2 = fresh('AudioConcat', 'A + B + C sound', [J + 300, 2300], ['after']); link(a1, 0, a2, 'audio1'); link(aC[0], aC[1], a2, 'audio2')
amb = fresh('LoadAudio', 'AMBIENCE bed (night wind)', [J, 2450], ['veilforge_ambience_wind_night.wav', None, ''])
ambv = fresh('AudioAdjustVolume', 'ambience volume (dB)', [J + 300, 2450], [-12]); link(amb, 0, ambv, 'audio')
mix = fresh('AudioMerge', 'mix: generated sound (with her voice) + wind bed', [J + 600, 2300], ['add']); link(a2, 0, mix, 'audio1'); link(ambv, 0, mix, 'audio2')
cv = fresh('CreateVideo', None, [J + 1200, 1500], [24, 'auto', 'sRGB', 'auto', 'none']); link(full, 0, cv, 'images'); link(mix, 0, cv, 'audio')
sv = fresh('SaveVideo', 'FULL CLIP 21:9 24 fps → output/veilforge/v12', [J + 1550, 1500], ['veilforge/v13/saeka_v13' + ('_HQ' if HQ else ''), 'auto', 'auto']); link(cv, 0, sv, 'video')
rl = fresh('FrameInterpolationModelLoader', 'RIFE v4.26 (frame interpolation)', [J + 900, 2900], ['rife_v4.26.safetensors'])
ri = fresh('FrameInterpolate', 'SMOOTH: RIFE x2 → 48 fps', [J + 1200, 2900], [2]); link(rl, 0, ri, 'interp_model'); link(full, 0, ri, 'images')
c48 = fresh('CreateVideo', '48 fps', [J + 1500, 2900], [48, 'auto', 'sRGB', 'auto', 'none']); link(ri, 0, c48, 'images'); link(mix, 0, c48, 'audio')
s48 = fresh('SaveVideo', 'FULL CLIP 21:9 48 fps (RIFE smooth) = THE KEEPER', [J + 1850, 2900], ['veilforge/v13/saeka_v13_48fps' + ('_HQ' if HQ else ''), 'auto', 'auto']); link(c48, 0, s48, 'video')
groups.append({'title': 'SMOOTH 48 fps: RIFE x2 (DaSiWa workflow setting). ON', 'bounding': [J + 880, 2840, 1300, 260], 'color': '#2a7a4a', 'font_size': 20, 'flags': {}})
umix = fresh('AudioMerge', 'ult: SEQ B sound + wind', [J + 600, 2600], ['add']); link(aB[0], aB[1], umix, 'audio1'); link(ambv, 0, umix, 'audio2')
upm = fresh('UpscaleModelLoader', '2x-AnimeSharpV4 RCAN (anime line sharpening)', [J + 600, 3200], ['2x-AnimeSharpV4_RCAN.safetensors'])
upB = fresh('ImageUpscaleWithModel', 'SHARP: AnimeSharp 2x on SEQ B', [J + 900, 3200]); link(upm, 0, upB, 'upscale_model'); link(vB[0], vB[1], upB, 'image')
dsB = fresh('ImageScale', 'down to 1920x1080 (sharp lines, sane size)', [J + 1200, 3200], ['lanczos', 1920, 1080, 'disabled']); link(upB, 0, dsB, 'image')
cu = fresh('CreateVideo', None, [J + 1500, 3200], [24, 'auto', 'sRGB', 'auto', 'none']); link(dsB, 0, cu, 'images'); link(umix, 0, cu, 'audio')
su = fresh('SaveVideo', 'ULT ONLY 16:9 1080p SHARP (SEQ B) → gameplay', [J + 1850, 3200], ['veilforge/v13/saeka_v13_ULT_gameplay_1080p' + ('_HQ' if HQ else ''), 'auto', 'auto']); link(cu, 0, su, 'video')
groups.append({'title': 'SHARP ULT 1080p: AnimeSharp 2x then lanczos to 1920x1080. ON', 'bounding': [J + 580, 3140, 1600, 260], 'color': '#2a7a4a', 'font_size': 20, 'flags': {}})
upF = fresh('ImageUpscaleWithModel', 'SHARP full clip: AnimeSharp 2x', [J + 900, 3500], mode=4); link(upm, 0, upF, 'upscale_model'); link(full, 0, upF, 'image')
dsF = fresh('ImageScale', 'down to 1920x822 (21:9)', [J + 1200, 3500], ['lanczos', 1920, 822, 'disabled'], mode=4); link(upF, 0, dsF, 'image')
cF = fresh('CreateVideo', None, [J + 1500, 3500], [24, 'auto', 'sRGB', 'auto', 'none'], mode=4); link(dsF, 0, cF, 'images'); link(mix, 0, cF, 'audio')
sF = fresh('SaveVideo', 'FULL CLIP 21:9 1080p SHARP 24 fps', [J + 1850, 3500], ['veilforge/v13/saeka_v13_sharp_1080p' + ('_HQ' if HQ else ''), 'auto', 'auto'], mode=4); link(cF, 0, sF, 'video')
groups.append({'title': 'OPTIONAL SHARP FULL CLIP 1080p (OFF: needs ~18 GB RAM on top of the 48 fps branch; select the 4 nodes, Ctrl+B to turn on)', 'bounding': [J + 880, 3440, 1300, 260], 'color': '#666', 'font_size': 20, 'flags': {}})
groups.append({'title': 'JOIN: A + B + C, 21:9, name card, wind bed | ult-only (SEQ B, 16:9) for gameplay', 'bounding': [J - 20, 1440, 1950, 1300], 'color': '#b58b2a', 'font_size': 22, 'flags': {}})

tot = SEQS[0]['L'] + SEQS[1]['L'] - 5 + SEQS[2]['L'] - 5
readme = (("**HQ: normal (non-turbo) DaSiWa at 25 steps.** Slower, cleaner frames.\n\n" if HQ else "**DRAFT: DaSiWa turbo, 8 steps.** Use it to check timing; run the HQ file for the keeper.\n\n") +
f"""# Saeka v13: v12 + H3 effect embeddings on the ult\n**New in v13:** the H3 effect embeddings are written straight into the prompts (that's how H3 loads them: `embedding:minimaxh3_<name>` mid-sentence, never at the very start). SEQ A Shot 7 launch = `spiral_ascent`; SEQ B Shot 7 X-ult burst = `art_is_explosion`. One effect per sequence because stacking several is not reliable. To try another, swap the name in the prompt text: `storm_magic`, `dark_magic`, `bullet_time` (needs a body mid-action, wide shot), `fire_breath` (needs a mouth/creature). No strength dial: an effect is all or nothing.\n\n**New in v12:** RIFE x2 → 48 fps full clip is now ON (the keeper file is saeka_v13_48fps). The ult-only gameplay clip goes through 2x-AnimeSharpV4 RCAN and comes out 1920x1080 with crisp lines. A full-clip sharp 1080p branch is there but OFF (too much RAM together with 48 fps).\n\n**New in v11 (taken from DaSiWa's official MythicAlchemy workflow):** turbo now runs 8 steps with shift 7/5 (we had 12/3; audio shift 5 gives cleaner speech), HQ runs res_multistep 25 steps with shift 11/4; each voice line is ALSO given as <Audio 1> (fully_copy) so H3 copies her exact voice; optional RIFE x2 48 fps output for smoother motion.

**Why this is different from v8/v9:** each sequence is ONE generation with several fast cuts written in H3's official multi-shot format (`[Shot 2] At 00:01.400, the camera cuts to…`). The model plans the cuts itself, so motion carries across them instead of separate clips being stuck together.

1. **3 sequences** (A pillar 7.3 s, B hunt + X ult 7.3 s, C finisher + card 5.9 s). B and C start from the **last 5 frames of the one before** (video continuation), so the hand-offs are seamless.
2. **Key art pinned at the cut frames** (PIN nodes). Change the frame number to move a key; it should match the shot's time × 24.
3. **Your voice drives her lips:** each line from your locked voice is pinned into the video at its frame (VOICE LINE nodes), so H3 animates her mouth to your recording. Lines: A frame 50, B frame 36, C frame 60.
4. **Identity = her MossMyth key art** (Pictures 1 and 2).
5. **Impact frames** at the hit cuts (A 79, 142 | B 55, 89, 125). Edit the number if a cut lands a few frames off.
6. **21:9** full clip with the name card; **ult-only** = SEQ B at 16:9 (it includes her "Gotcha!").

**Length:** {tot} frames = **{tot/24:.1f} s**. Rendered frames: {sum(s['L'] for s in SEQS)}.
**If a sequence runs out of memory:** lower its length to 158 or 141 and shift the timestamps, or tell Claude to add context windows.
""")
fresh('MarkdownNote', 'READ ME', [0, -800], [readme], size=[1150, 740])

wf = {k: v for k, v in T1.items() if k not in ('nodes', 'links', 'groups')}
wf['id'] = 'veilforge-saeka-v13' + ('-hq' if HQ else '')
wf['nodes'] = nodes; wf['links'] = links; wf['groups'] = groups
wf['last_node_id'] = nid[0]; wf['last_link_id'] = lid[0]
json.dump(wf, open(OUT, 'w'), indent=1)
print('nodes', len(nodes), 'links', len(links), 'seconds', tot / 24)
