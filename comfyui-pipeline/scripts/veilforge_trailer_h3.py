"""Veilforge - Saeka de Colmillo cinematic test (MiniMax H3 reference-to-video, full quality).
Queues one job per shot straight into ComfyUI (http://127.0.0.1:8188).
Usage:  python veilforge_trailer_h3.py            -> queue all shots
        python veilforge_trailer_h3.py 3 5        -> queue only shots 3 and 5
"""
import json, os, sys, urllib.request

URL = "http://127.0.0.1:8188"
W, H = 1344, 768          # H3 native 16:9
STEPS = 25                # full quality, no turbo LoRA
REFS = ["wolf_full.png", "wolf_face.png"]   # <Picture 1>, <Picture 2>

STYLE = ("Dark fantasy 2D anime feature-film key animation in a highly detailed ink-illustration style: "
         "dense, intricate black ink linework and fine hatching, richly rendered scale armor, fur and hair strands, "
         "deep navy, charcoal and black palette with glowing teal spirit-fire accents, painterly backgrounds with "
         "atmospheric depth, volumetric moonlight, drifting embers and mist, soft bloom. AAA cinematic quality: fluid "
         "full animation on ones, smooth follow-through on hair, cape and tail, weighty readable motion, deliberate "
         "camera work. Never 3D, never CGI, never photoreal.")
CHAR = ("Use <Picture 1> for her full design and <Picture 2> for her face: she is Saeka de Colmillo, an adult wolf girl "
        "warrior, tall, curvy and athletic, dark skin, glowing yellow eyes with slit pupils, sharp fangs, black wolf ears, "
        "very long wild black hair with grey streaks, a large fluffy grey wolf tail, black scale armor with gold trim over "
        "a navy crop top and loincloth, armored thigh-high boots, a grey fur collar, a tattered navy cape, and clawed "
        "armored gauntlets wreathed in ghostly teal spirit fire.")
FLUID = ("Animation: fluid feature-film sakuga, full animation on ones during action with strong designed key poses, smooth "
         "arcs and eased timing, anticipation and follow-through with real weight, smear frames only on the fastest strikes, "
         "rock-solid consistent linework and details from frame to frame: no boiling lines, no warping, no morphing, no "
         "flicker, no melting faces. Expressive acting with clear, deliberate facial expressions. Her attacks are always "
         "scratches from her giant spectral aura claws, never swords or blades.")
JIGGLE = ("Fan-service physics: soft, bouncy secondary motion on her chest and hips with every movement and landing, "
          "on top of flowing hair, cape and tail.")
DONT = ("Audio: sound effects and music only, no voices, no dialogue, no singing (her voice is added separately). "
        "Keep her face, outfit and colours identical to the references. No wolves or animals, no text, no subtitles, "
        "no logos, no nudity, no soft dissolves.")

SHOTS = [
 ("01_establish",
  "SHOT: a vast extreme wide shot of a ruined gothic city plaza at night under an enormous full moon, mist rolling "
  "between broken pillars, embers drifting upward. The camera cranes slowly down toward a tall shattered pillar where "
  "she crouches as a small silhouette, her cape and tail stirring in the wind. Calm, ominous, beautiful.\n"
  "Audio: low wind, distant bells, a deep sustained string drone."),
 ("02_awaken",
  "SHOT: an extreme close-up of her face in moonlight, eyes closed, strands of hair drifting across her cheek. Her eyes "
  "snap open, glowing yellow, teal spirit fire reflected in them, and a slow fanged smile spreads as she whispers "
  "\"Tonight... the moon hunts.\" The camera pushes in very slowly.\n"
  "Audio: her low, husky whisper of the line, a soft heartbeat thump, rising choir breath."),
 ("03_enemies",
  "SHOT: a low-angle medium shot from behind her on the pillar: below in the plaza, armored shadow knights rise out of "
  "black mist with glowing red visors. She drops onto all fours, back arched, tail raised, snarling, and teal spirit "
  "fire ignites along both clawed gauntlets, lighting the ink lines of her armor.\n"
  "Audio: clanking armor, a low feral growl, fire roaring to life, drums starting."),
 ("04_rush",
  "SHOT: one continuous, smoothly choreographed take. She leaps from the pillar and lands in front of the first shadow "
  "knight; a massive translucent teal aura claw, three times her size and drawn with flowing ink-lined spirit fire, "
  "materialises around her right arm. With clear anticipation she winds up, then rakes the giant aura claw down across "
  "the knight: three huge glowing teal scratch marks tear through his armor and hang in the air for a moment as he is "
  "hurled backward. She spins with the follow-through, cape and hair swinging, and lands low in a crouch. The camera "
  "tracks smoothly alongside her, keeping her centered.\n"
  "Audio: a whoosh, a shredding three-claw scratch with metal tearing, a heavy impact, her feral snarl."),
 ("05_windup",
  "SHOT: a wide low-angle shot from a three-quarter front view: she rises high into the air in front of the giant full "
  "moon, back arched and arms thrown wide, roaring with her head tilted only slightly back so her face stays fully "
  "visible and beautifully drawn with clean anime proportions, glowing yellow eyes blazing, fangs bared. The teal fire on "
  "her gauntlets swells into two enormous glowing claws twice her size, her silhouette rim-lit by moonlight, embers "
  "spiraling around her.\n"
  "Audio: her wild roar building, a massive choir swell, fire roaring louder and louder."),
 ("06_finisher",
  "SHOT: one continuous, smoothly choreographed take. She dives straight down at the camera from the moonlit sky with two "
  "gigantic translucent teal aura claws extended from her arms, each larger than the knights below. She crosses them in one "
  "colossal raking scratch: six enormous glowing teal claw marks rip across the whole frame in an X and hang there for a "
  "full second while the plaza stone splits beneath them and every shadow knight bursts apart into black smoke. The aura "
  "claws dissolve into embers as she lands in a crouch, then rises with a confident smirk.\n"
  "Audio: a rising scream of wind, a colossal six-claw scratch and booming impact, rumbling debris, a short teasing laugh."),
 ("07_card",
  "SHOT: the card reveal. A white-teal flash clears to a dark stage with a soft moonlit spotlight and drifting teal "
  "embers. She lands lightly into her signature pose facing the camera, hip cocked, one clawed hand raised beside her "
  "face wreathed in teal fire, the other lowered, tail curling around her leg; her body settles with a soft bounce, "
  "she gives the viewer a confident smirk, then holds completely still like a gacha character card "
  "illustration for the last two seconds while the camera stays locked off, full body in frame and centered.\n"
  "Audio: a whoosh into a bright crystalline chime, a short teasing laugh, then a triumphant orchestral sting."),
 ("04b_flurry",
  "SHOT: one continuous, fluid tracking shot at ground level. Still on all fours like a wolf, she bounds between two more "
  "shadow knights; her massive teal aura claws flare out around both arms and rake left, then right, in big readable "
  "arcs. Each scratch leaves three glowing teal claw gashes hanging in the air and splits black armor apart with sparks "
  "and shards. Between strikes she pushes off the ground with weight and momentum, hair, cape and tail flowing behind "
  "her, the camera gliding with her without cuts.\n"
  "Audio: fast taiko drums, two vicious claw scratches with metal tearing, her sharp breaths and a growl."),
 ("09_ult_hunt",
  "SHOT: the gameplay ultimate, part one, no enemies anywhere, the empty moonlit ruined plaza of tall stone pillars. "
  "A quick push-in on her face as she throws her head back in a howl, eyes flaring yellow, then teal aura erupts and two "
  "gigantic translucent teal aura claws form around her arms. She blurs across the frame in nine lightning-fast claw "
  "scratches at the empty air, left, right, high, low, each one leaving three glowing teal claw gashes that hang in the "
  "air and burst into splashes of glowing sea-water spray, cracking pillars and stone. Big readable arcs, strong key "
  "poses, the camera whipping with her and never cutting.\n"
  "Audio: a sharp wolf-girl howl, a deep bass hit, nine fast vicious claw scratches with water splashes, taiko drums."),
 ("10_ult_finale",
  "SHOT: the gameplay ultimate, finale, no enemies. She leaps straight at the camera with both giant teal aura claws "
  "raised, fills the frame and crosses them in one colossal X scratch toward the viewer: six huge glowing teal claw marks "
  "tear across the entire screen with a burst of glowing sea-water spray and hang there, while she lands in a low crouch "
  "behind them, grinning with fangs bared. The last second holds on the glowing X marks fading.\n"
  "Audio: a rising wind scream, a colossal six-claw scratch and booming water-crash impact, then a ringing tail."),
]
FAN = {  # one fan-service beat per shot (adult, suggestive, never explicit)
  "01_establish": "As the camera glides down, the wind lifts her cape and the moonlight traces her hips and long legs as she shifts her weight.",
  "03_enemies":   "Low camera behind her as she arches her back on all fours with her hips and tail raised, a slow push-in on her figure.",
  "04_rush":      "Her body twists through the rake with a hip swing and a soft chest bounce, and her cape flips up to reveal her thighs.",
  "04b_flurry":   "Every landing adds a soft bounce, and mid-fight she glances back over her shoulder at the camera with a smirk.",
  "05_windup":    "Rim light outlines her curves as she arches in the air, her chest heaving with the roar.",
  "06_finisher":  "After landing she rises slowly from the crouch, rolling her hips, with a confident smirk at the camera.",
  "09_ult_hunt":  "Between scratches the camera catches her hips swinging and a soft chest bounce on every landing.",
  "10_ult_finale":"As she lands in the crouch her body bounces softly and she smirks at the camera.",
  "07_card":      "She lands with a soft bounce, cocks her hip and gives the viewer a teasing wink before the hold.",
}
KEYPOSES = {  # (frame index, keypose image in ComfyUI input) - H3 must pass through these designed poses
  "03_enemies":  [(96, "saeka_pose_p03_crouch.png")],
  "04_rush":     [(64, "saeka_pose_p04_rake.png")],
  "04b_flurry":  [(64, "saeka_pose_p04b_swipe.png")],
  "05_windup":   [(80, "saeka_pose_p05_air.png")],
  "06_finisher": [(32, "saeka_pose_p06_dive.png"), (104, "saeka_pose_p06_land.png")],
  "09_ult_hunt":  [(40, "saeka_pose_p04_rake.png"), (88, "saeka_pose_p04b_swipe.png")],
  "10_ult_finale":[(32, "saeka_pose_p06_dive.png"), (72, "saeka_pose_p06_land.png")],
}

SECS = {"10_ult_finale": 3.5}   # default 5 s; UR ult = 09 (5 s) + 10 (3.5 s) = ~8.5 s

def frames(sec):
    n = max(5, round(sec * 24))
    return n + (5 - n % 17) % 17

def build(idx, name, shot, seed):
    p = {
      "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_ref2va_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
      "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
      "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_int8_convrot.safetensors"}},
      "avae": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
      "img0": {"class_type": "LoadImage", "inputs": {"image": REFS[0]}},
      "img1": {"class_type": "LoadImage", "inputs": {"image": REFS[1]}},
      "r2v": {"class_type": "MiniMaxH3ReferenceToVideo", "inputs": {
          "clip": ["clip", 0], "vae": ["vae", 0], "audio_vae": ["avae", 0],
          "ref_images.ref_image_0": ["img0", 0], "ref_images.ref_image_1": ["img1", 0],
          "prompt": STYLE + "\n" + CHAR + "\n" + shot + "\n" + FAN.get(name, "") + "\n" + FLUID + "\n" + JIGGLE + "\n" + DONT,
          "width": W, "height": H, "length": frames(SECS.get(name, 5)), "ref_image_size": "match"}},
      "noise": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
      "sampler": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
      "sched": {"class_type": "BasicScheduler", "inputs": {"model": ["unet", 0], "scheduler": "simple", "steps": STEPS, "denoise": 1.0}},
      "guider": {"class_type": "BasicGuider", "inputs": {"model": ["unet", 0], "conditioning": ["r2v", 0]}},
      "sca": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise", 0], "guider": ["guider", 0], "sampler": ["sampler", 0], "sigmas": ["sched", 0], "latent_image": ["r2v", 1]}},
      "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["sca", 0], "vae": ["vae", 0]}},
      "adec": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["sca", 0], "vae": ["avae", 0]}},
      "mk": {"class_type": "CreateVideo", "inputs": {"images": ["dec", 0], "audio": ["adec", 0], "fps": 24}},
      "save": {"class_type": "SaveVideo", "inputs": {"video": ["mk", 0], "filename_prefix": f"veilforge/trailer/saeka_{name}", "format": "auto", "codec": "auto"}},
    }
    cond = ["r2v", 0]
    for k, (fidx, img) in enumerate(KEYPOSES.get(name, [])) if os.environ.get("USE_KEYPOSES", "1") == "1" else []:
        p[f"kp{k}"] = {"class_type": "LoadImage", "inputs": {"image": img}}
        p[f"kps{k}"] = {"class_type": "ImageScale", "inputs": {"image": [f"kp{k}", 0], "upscale_method": "lanczos", "width": W, "height": H, "crop": "center"}}
        p[f"g{k}"] = {"class_type": "MiniMaxH3AddGuide", "inputs": {"positive": cond, "latent": ["r2v", 1], "frame_idx": fidx,
                                                                   "vae": ["vae", 0], "image": [f"kps{k}", 0]}}
        cond = [f"g{k}", 0]
    p["guider"]["inputs"]["conditioning"] = cond
    return p

order = [int(a) for a in sys.argv[1:]] or list(range(1, len(SHOTS) + 1))
for i in order:
    name, shot = SHOTS[i - 1]
    body = json.dumps({"prompt": build(i, name, shot, 8800 + i)}).encode()
    req = urllib.request.Request(URL + "/prompt", data=body, headers={"Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req))
        print(f"queued shot {i} {name}: {r.get('prompt_id')}")
    except urllib.error.HTTPError as e:
        print(f"shot {i} rejected: {e.read().decode()[:1500]}")
        break
