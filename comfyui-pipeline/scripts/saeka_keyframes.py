"""Veilforge - Saeka expression keyframes (MOSS + MossMyth), widescreen 1344x768, queued straight into ComfyUI.
These are the designed faces/poses that H3 animates between, so her acting is chosen, not improvised.
  python saeka_keyframes.py            -> all keyframes, 2 seeds each
  python saeka_keyframes.py smirk card -> only those
Output: ComfyUI output/veilforge/keys/saeka_key_<name>_<seed>
"""
import json, sys, urllib.request
URL = "http://127.0.0.1:8188"
import os
W, H = int(os.environ.get("KEY_W", 1344)), int(os.environ.get("KEY_H", 768))
REFS = ["wolf_full.png", "wolf_face.png"]
SEEDS = [int(x) for x in __import__("os").environ.get("KEY_SEEDS", "6101,6202").split(",")]

CHAR = ("1girl, solo, mature female, wolf girl, curvy, wide hips, thick thighs, cleavage, midriff, wolf ears, dark skin, yellow eyes, sharp eyes, slit pupils, fangs, very long hair, "
        "messy hair, black hair, grey hair, streaked hair, gold earrings, fur collar, grey fur trim, black scale armor, gold trim, "
        "navy cape, wolf tail, claw gauntlets,")
STYLE = ("teal flames, spectral fire, teal glow, floating embers, night, moonlight, dark background,\n"
         "detailed eyes, detailed iris, eyelashes, skin texture, hair strands,\n"
         "anime screencap, cinematic widescreen composition, gacha splash art, character focus, cinematic lighting, rim light, "
         "dramatic shadows, soft shading, glossy, intricate details, sharp linework, rich colors, depth of field")
CLOSE = "single image, cinematic close-up, face focus, head and shoulders, centered face,"
KEYS = {
  "eyes_closed": CLOSE + " closed eyes, eyes shut, sleeping, eyelashes resting, calm expression, closed mouth, serene, hair drifting in wind, moonlight on face, faint teal embers,",
  "smirk":       CLOSE + " glowing eyes, looking at viewer, smirk, one fang visible, half-lidded eyes, teal flames reflected in eyes, teal glow on face, confident,",
  "snarl":       CLOSE + " feral snarl, bared fangs, open mouth, glowing eyes, angry, furious, wild hair, teal fire flaring beside face,",
  "tease":       CLOSE + " teasing smile, one eye half closed, glowing eyes, looking at viewer, playful, seductive,",
  "card":        ("single panel, one continuous widescreen image, landscape scene, cowboy shot, from knees up, she fills the frame, centered composition, contrapposto, hip cocked, "
                  "one hand raised beside her face with teal flames on the claw gauntlet, other hand on her hip, tail curled around her leg, confident fanged smirk, one eye winking, looking at viewer, "
                  "her face brightly lit by a warm spotlight from the front, detailed face, glowing yellow eyes, rim light, dark stage, floating teal embers,"),
}

POSE = "single image, full body, dynamic action pose, cinematic widescreen composition, motion blur on claws,"
POSES = {  # key poses that H3 must hit mid-shot (anime key animation; H3 does the inbetweens)
  "p03_crouch":  POSE + " on all fours on top of a broken stone pillar, back arched, hips raised, tail raised, snarling, bared fangs, teal flames igniting on both claw gauntlets, view from behind and below, ruined gothic plaza, armored shadow knights with red visors below,",
  "p04_rake":    POSE + " mid-swing, raking down with a giant translucent teal aura claw three times her size around her right arm, three huge glowing teal claw marks slashing through a black armored knight, body twisted, cape flaring, hair whipping, chest and hips following through,",
  "p04b_swipe":  POSE + " low lunge on one knee, swiping a giant teal aura claw to the side, three glowing claw gashes in the air, black armor shards and sparks flying, looking back over her shoulder with a smirk, tail swinging,",
  "p05_air":     POSE + " high in the air in front of a giant full moon, back arched, arms thrown wide, two enormous glowing teal aura claws forming around her arms, roaring, three-quarter front view, face clearly visible, rim light on her curves,",
  "p06_dive":    POSE + " diving straight down at the viewer, foreshortening, two gigantic teal aura claws crossed in an X in front of her, six glowing claw marks, wind-blown hair, savage grin,",
  "p06_land":    POSE + " landing in a deep crouch on cracked stone, one hand on the ground, teal embers, looking up at the viewer with a confident smirk, knights bursting into black smoke behind her,",
}
KEYS.update(POSES)
NEG_BASE = ("worst quality, low quality, normal quality, lowres, blurry, jpeg artifacts, noise, oversaturated, washed out,\ntongue, tongue out, licking lips,\n"
            "bad anatomy, deformed, disfigured, long neck, bad face, asymmetrical eyes, cross-eyed, extra eyes, bad teeth, bad hands,\n"
            "duplicate, multiple views, split screen, multiple panels, diptych, triptych, three panels, character sheet, reference sheet, "
            "lineup, collage, comic, inset, borders between images, 2girls, 2boys,\n"
            "text, logo, watermark, signature, username, artist name, frame, border,\n"
            "3d, realistic, photo, sketch, monochrome,\nnude, nipples, light skin, pale skin, blue eyes, human ears")
NEG_CLOSE = ", full body, wide shot, distant, small face"

def build(name, seed):
    pos = "masterpiece, best quality, highres, absurdres, newest,\n" + CHAR + "\n" + KEYS[name] + "\n" + STYLE
    neg = NEG_BASE + ("" if (name == "card" or name.startswith("p")) else NEG_CLOSE)
    def enc(text):
        return {"class_type": "TextEncodeMOSSImageEdit", "inputs": {"clip": ["lo", 1], "prompt": text, "edit_format": "ai-toolkit",
                "images.image_0": ["rs2", 0], "image_strength": float(os.environ.get("KEY_STRENGTH", "0"))}}
    return {
      "un": {"class_type": "UNETLoader", "inputs": {"unet_name": "moss_image_sft_int8_convrot.safetensors", "weight_dtype": "default"}},
      "cl": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3.5_9b_w4a8_gptq.safetensors", "type": "moss_image", "device": "default"}},
      "va": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae_small.safetensors"}},
      "lo": {"class_type": "LoraLoader", "inputs": {"model": ["un", 0], "clip": ["cl", 0], "lora_name": "MossMythD4rkL1nes.safetensors",
                                                     "strength_model": 1.0, "strength_clip": 1.0}},
      "ref1": {"class_type": "LoadImage", "inputs": {"image": REFS[0]}},
      "ref2": {"class_type": "LoadImage", "inputs": {"image": REFS[1]}},
      "rs1": {"class_type": "ImageScaleToTotalPixels", "inputs": {"image": ["ref1", 0], "upscale_method": "lanczos", "megapixels": 0.5, "resolution_steps": 16}},
      "rs2": {"class_type": "ImageScaleToTotalPixels", "inputs": {"image": ["ref2", 0], "upscale_method": "lanczos", "megapixels": 0.5, "resolution_steps": 16}},
      "pos": enc(pos), "neg": enc(neg),
      "lat": {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": W, "height": H, "batch_size": 1}},
      "ks": {"class_type": "KSampler", "inputs": {"model": ["lo", 0], "positive": ["pos", 0], "negative": ["neg", 0], "latent_image": ["lat", 0],
                                                  "seed": seed, "steps": 25, "cfg": 2.5, "sampler_name": "er_sde", "scheduler": "simple", "denoise": 1.0}},
      "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["ks", 0], "vae": ["va", 0]}},
      "save": {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": f"veilforge/keys/final_saeka_key_{name}_{seed}"}},
    }

names = list(POSES) if sys.argv[1:] == ["poses"] else (sys.argv[1:] or list(KEYS))
for name in names:
    for seed in SEEDS:
        req = urllib.request.Request(URL + "/prompt", data=json.dumps({"prompt": build(name, seed)}).encode(),
                                     headers={"Content-Type": "application/json"})
        try:
            print("queued", name, seed, json.load(urllib.request.urlopen(req)).get("prompt_id"))
        except urllib.error.HTTPError as e:
            print("rejected", name, e.read().decode()[:1200]); sys.exit(1)
