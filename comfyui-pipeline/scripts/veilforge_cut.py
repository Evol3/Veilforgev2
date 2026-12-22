"""Veilforge "Bleach cut" workflow: designed key drawings + H3 inbetweens, one cut at a time.

  Stage 1  python veilforge_cut.py base <cut>          -> MOSS draws key 0 of the cut (3 seeds) to pick from
  Stage 2  python veilforge_cut.py keys <cut> <base>   -> every other key is an EDIT of the chosen key 0
                                                           (same camera, background, design); 2 seeds each
  or       python veilforge_cut.py fresh <cut>         -> every key drawn fresh from its own prompt, 3 seeds each
  Stage 3  python veilforge_cut.py segs <cut>          -> H3 first/last-frame clip for each pair of keys
                                                           (needs input/cut_<cut>_k0.png, _k1.png, ...)
  Stage 4  (assembly) cut_stitch.py joins the clips, holds keys, keeps the audio in sync.

Outputs: output/veilforge/cuts/<cut>/...   Env: KEY_DENOISE (edit strength, default 0.72)
"""
import json, os, sys, urllib.request
URL = "http://127.0.0.1:8188"
W, H = 1344, 768

# ---------- the cuts (one camera per cut; keys are the poses a key animator would draw) ----------
CUTS = {
  "ult_x": dict(
    camera="low-angle front view, full body centered, the ruined moonlit plaza of tall stone pillars behind her, giant full moon high behind her head, camera locked off,",
    keys=[
      "crouched low on the stone, both arms drawn back behind her, teal spirit fire swelling on both claw gauntlets, snarling, bared fangs, glowing eyes, looking at viewer,",
      "leaping up toward the viewer, both arms raised and crossed high above her head, two gigantic translucent teal aura claws extending from her gauntlets, hair and cape whipping upward, savage grin,",
      "mid-slash, both arms swept down and crossed in front of her body, six enormous glowing teal claw marks tearing across the whole image in a giant X, splashes of glowing sea-water spray, motion lines,",
      "landing in a deep crouch behind the blazing six-claw X marks that fill the image, cracked stone and water spray bursting outward, one hand on the ground, fierce glowing eyes,",
      "low crouch, looking up at the viewer with a confident fanged grin, mouth closed into a smirk, the claw marks fading into drifting teal embers around her,",
    ],
    # (seconds of motion between key i and key i+1, what happens) - frames snap to H3's 17n+5 grid
    segs=[(0.9, "She explodes upward out of the crouch into the leap, arms swinging up and crossing above her head as the aura claws grow."),
          (0.9, "From the top of the leap she swings both giant aura claws down and across in one violent X slash; the six claw marks rip across the frame."),
          (0.9, "She drops and lands hard in a crouch behind the hanging X marks, stone cracking, water spray bursting outward; brief impact shake."),
          (1.6, "She slowly raises her head, the X marks fade into embers, and a confident fanged smirk spreads; no tongue.")],
    holds=[2, 0, 4, 4, 12],   # extra frames to hold each key in the final cut (anime-style holds)
  ),
  "open_pillar": dict(
    camera="medium shot from behind and slightly below, she stands on top of a broken stone pillar in a ruined moonlit gothic plaza, the giant full moon ahead of her, mist and embers below, camera locked off,",
    keys=[
      "standing tall with her back to the viewer, weight on one leg, hips cocked, tail swaying, cape and long hair drifting in the wind, looking out at the moon,",
      "back to the viewer, head turned to look back over her shoulder at the viewer, sassy half-lidded eyes, a very slight seductive smirk, one fang just visible, hand resting on her hip, tail curled,",
      "turned three-quarters toward the viewer, suddenly feral, snarling with bared fangs, glowing yellow eyes blazing, teal spirit fire erupting from both claw gauntlets, hair and cape whipping up,",
      "dropped into a feral crouch on all fours on the pillar top, back arched, hips raised, claws ablaze with teal fire digging into the stone, wild grin, glowing eyes locked on the viewer,",
    ],
    segs=[(1.6, "She slowly turns her head to look back over her shoulder at the viewer with sass, the faintest seductive smirk forming; hips sway slightly, tail curls."),
          (0.9, "The smirk snaps into a feral snarl: she whips round three-quarters, eyes flaring, teal fire bursting from her claws, hair and cape thrown up."),
          (0.9, "She drops hard into a feral crouch on all fours, claws biting into the stone, teal fire flaring, a wild grin; soft bounce on landing.")],
    holds=[8, 14, 3, 12],
  ),
}

# ---------- MOSS (keys) ----------
CHAR = ("1girl, solo, mature female, wolf girl, curvy, wide hips, thick thighs, cleavage, midriff, wolf ears, dark skin, yellow eyes, "
        "slit pupils, fangs, very long hair, messy hair, black hair, grey hair, streaked hair, gold earrings, fur collar, grey fur trim, "
        "black scale armor, gold trim, navy cape, wolf tail, claw gauntlets,")
STYLE = ("teal flames, spectral fire, teal glow, floating embers, night, moonlight,\ndetailed eyes, hair strands,\n"
         "anime screencap, key animation frame, cinematic widescreen composition, cinematic lighting, rim light, dramatic shadows, "
         "intricate details, sharp linework, rich colors")
NEG = ("worst quality, low quality, lowres, blurry, jpeg artifacts, noise,\ntongue, tongue out, licking lips,\nbad anatomy, deformed, bad face, asymmetrical eyes, bad hands, "
       "extra arms, duplicate, multiple views, split screen, multiple panels, diptych, triptych, character sheet, collage, comic, inset, "
       "borders,\ntext, logo, watermark, signature,\n3d, realistic, photo, sketch,\nnude, nipples, light skin, pale skin, blue eyes, human ears, "
       "face markings, facial tattoo")

def moss(prompt, seed, prefix, base=None, denoise=1.0):
    pos = "masterpiece, best quality, highres, absurdres, newest,\nsingle image, " + CHAR + "\n" + prompt + "\n" + STYLE
    fmt = "Moss-Image-Edit" if base else "ai-toolkit"
    img_in = ["bimg", 0] if base else ["ref", 0]
    strength = 0.5 if base else 0.0
    enc = lambda t: {"class_type": "TextEncodeMOSSImageEdit", "inputs": {"clip": ["lo", 1], "prompt": t, "edit_format": fmt,
                     "images.image_0": img_in, "image_strength": strength}}
    p = {
      "un": {"class_type": "UNETLoader", "inputs": {"unet_name": "moss_image_sft_int8_convrot.safetensors", "weight_dtype": "default"}},
      "cl": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3.5_9b_w4a8_gptq.safetensors", "type": "moss_image", "device": "default"}},
      "va": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae_small.safetensors"}},
      "lo": {"class_type": "LoraLoader", "inputs": {"model": ["un", 0], "clip": ["cl", 0], "lora_name": "MossMythD4rkL1nes.safetensors",
                                                     "strength_model": 1.0, "strength_clip": 1.0}},
      "ref": {"class_type": "LoadImage", "inputs": {"image": "wolf_face.png"}},
      "pos": enc(pos), "neg": enc(NEG),
      "ks": {"class_type": "KSampler", "inputs": {"model": ["lo", 0], "positive": ["pos", 0], "negative": ["neg", 0],
             "seed": seed, "steps": 25, "cfg": 2.5, "sampler_name": "er_sde", "scheduler": "simple", "denoise": denoise}},
      "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["ks", 0], "vae": ["va", 0]}},
      "save": {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": prefix}},
    }
    if base:   # img2img from the chosen key 0: same camera, background and design; the prompt changes the pose
        p["bimg"] = {"class_type": "LoadImage", "inputs": {"image": base}}
        p["bs"] = {"class_type": "ImageScale", "inputs": {"image": ["bimg", 0], "upscale_method": "lanczos", "width": W, "height": H, "crop": "center"}}
        p["enc"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["bs", 0], "vae": ["va", 0]}}
        p["ks"]["inputs"]["latent_image"] = ["enc", 0]
    else:
        p["lat"] = {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": W, "height": H, "batch_size": 1}}
        p["ks"]["inputs"]["latent_image"] = ["lat", 0]
    return p

# ---------- H3 (inbetweens) ----------
H3_STYLE = ("Dark fantasy 2D anime feature-film key animation in a highly detailed ink-illustration style, dense black ink linework, "
            "deep navy and black palette with glowing teal spirit fire. Never 3D, never CGI.")
H3_CHAR = ("She is Saeka de Colmillo, an adult wolf girl warrior; she looks exactly like the first and last frames, no face markings.")
H3_TIME = ("This is an inbetween: the video starts exactly on the first frame and ends exactly on the last frame, with the same "
           "camera and background. Strong, fast, eased anime motion between the two poses with real weight, smear frames only on "
           "the fastest moment, hair, cape and tail following through, soft bounce on her chest and hips. No morphing, no flicker, "
           "no new characters, no text.")
H3_AUDIO = "Audio: whooshes, claw scratches, water-crash impacts and taiko hits only, no voices."

def frames(sec):
    n = max(5, round(sec * 24)); return n + (5 - n % 17) % 17

def h3_seg(cut, i, text, sec, seed):
    return {
      "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_fl2va_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
      "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
      "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_int8_convrot.safetensors"}},
      "avae": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
      "first": {"class_type": "LoadImage", "inputs": {"image": f"cut_{cut}_k{i}.png"}},
      "last": {"class_type": "LoadImage", "inputs": {"image": f"cut_{cut}_k{i + 1}.png"}},
      "i2v": {"class_type": "MiniMaxH3ImageToVideo", "inputs": {"clip": ["clip", 0], "vae": ["vae", 0],
              "prompt": "\n".join([H3_STYLE, H3_CHAR, "SHOT: " + text, H3_TIME, H3_AUDIO]),
              "width": W, "height": H, "length": frames(sec), "first_frame": ["first", 0], "last_frame": ["last", 0]}},
      "noise": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
      "sampler": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
      "sched": {"class_type": "BasicScheduler", "inputs": {"model": ["unet", 0], "scheduler": "simple", "steps": 20, "denoise": 1.0}},
      "guider": {"class_type": "BasicGuider", "inputs": {"model": ["unet", 0], "conditioning": ["i2v", 0]}},
      "sca": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise", 0], "guider": ["guider", 0], "sampler": ["sampler", 0],
              "sigmas": ["sched", 0], "latent_image": ["i2v", 1]}},
      "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["sca", 0], "vae": ["vae", 0]}},
      "adec": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["sca", 0], "vae": ["avae", 0]}},
      "mk": {"class_type": "CreateVideo", "inputs": {"images": ["dec", 0], "audio": ["adec", 0], "fps": 24}},
      "save": {"class_type": "SaveVideo", "inputs": {"video": ["mk", 0], "filename_prefix": f"veilforge/cuts/{cut}/seg{i}{i + 1}",
               "format": "auto", "codec": "auto"}},
    }

def queue(p, label):
    req = urllib.request.Request(URL + "/prompt", data=json.dumps({"prompt": p}).encode(), headers={"Content-Type": "application/json"})
    try:
        print("queued", label, json.load(urllib.request.urlopen(req)).get("prompt_id"))
    except urllib.error.HTTPError as e:
        print("rejected", label, e.read().decode()[:1500]); sys.exit(1)

if __name__ == "__main__":
    stage, cut = sys.argv[1], sys.argv[2]
    c = CUTS[cut]
    if stage == "base":
        for seed in (7101, 7202, 7303):
            queue(moss(c["camera"] + "\n" + c["keys"][0], seed, f"veilforge/cuts/{cut}/k0_{seed}"), f"{cut} k0 seed {seed}")
    elif stage == "keys":
        base = sys.argv[3]; d = float(os.environ.get("KEY_DENOISE", "0.72"))
        for i, k in enumerate(c["keys"][1:], 1):
            for seed in (7101, 7202):
                queue(moss(c["camera"] + "\n" + k, seed, f"veilforge/cuts/{cut}/k{i}_{seed}", base=base, denoise=d), f"{cut} k{i} seed {seed}")
    elif stage == "fresh":   # every key drawn fresh from its own prompt (same camera text, shared seeds); pick a matching set
        for i, k in enumerate(c["keys"]):
            for seed in (7101, 7202, 7303):
                queue(moss(c["camera"] + "\n" + k, seed, f"veilforge/cuts/{cut}/fresh_k{i}_{seed}"), f"{cut} fresh k{i} seed {seed}")
    elif stage == "segs":
        for i, (sec, text) in enumerate(c["segs"]):
            queue(h3_seg(cut, i, text, sec, 8100 + i), f"{cut} seg {i}->{i + 1} ({frames(sec)} frames)")
    else:
        print(__doc__)
