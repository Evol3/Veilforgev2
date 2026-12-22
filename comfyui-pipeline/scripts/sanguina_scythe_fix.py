"""Env: SRC, MASK, PREFIX, DENOISE override the inputs (e.g. staff touch-up on the v3 master).
Sanguina master reference: repaint ONLY the scythe to match the concept art (MOSS + MossMyth masked edit).
Everything outside the mask is pasted back from the original, so her face, wings, dress and moon stay identical.
Needs in ComfyUI input/: sanguina_master.png, sanguina_scythe_mask.png, sanguina_scythe_ref.png
  python sanguina_scythe_fix.py          -> 4 versions (2 seeds x 2 strengths), queued at the FRONT of the queue
Output: output/veilforge/sanguina/scythe_fix_<denoise>_<seed>
"""
import json, os, sys, urllib.request
URL = "http://127.0.0.1:8188"

PROMPT = ("masterpiece, best quality, highres, absurdres, newest,\nsingle image, edit only the scythe: replace the glowing red flame "
          "scythe with the blood-rose scythe from <Picture 2>: a long straight black iron staff, an ornate thorny gothic black metal "
          "head with sharp spikes, a large crimson rose at the centre of the head, a red silk tassel hanging from the head, and one long "
          "curved black steel blade sweeping out to the left and down with a thin crimson edge glint. The staff runs down to the "
          "ground through her gloved hand. Keep everything else exactly as in <Picture 1>: same woman, same pose, same wings, same "
          "dress, same red moon, same lighting.\n1girl, solo, mature female, vampire, silver hair, red eyes, tiara, crimson bat wings, "
          "black gothic gown, holding scythe, red moon, rose petals,\ndark fantasy, intricate details, sharp linework, ink illustration")
NEG = ("worst quality, low quality, lowres, blurry, jpeg artifacts,\nflame scythe, fire, glowing weapon, dragon head, two scythes, "
       "double blade, broken staff, floating weapon, extra hands, bad hands,\nmultiple panels, split screen, collage, text, watermark")

def build(seed, denoise):
    enc = lambda t: {"class_type": "TextEncodeMOSSImageEdit", "inputs": {"clip": ["lo", 1], "prompt": t, "edit_format": "Moss-Image-Edit",
                     "images.image_0": ["src", 0], "images.image_1": ["ref", 0], "image_strength": 0.6}}
    return {
      "un": {"class_type": "UNETLoader", "inputs": {"unet_name": "moss_image_sft_int8_convrot.safetensors", "weight_dtype": "default"}},
      "cl": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3.5_9b_w4a8_gptq.safetensors", "type": "moss_image", "device": "default"}},
      "va": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae_small.safetensors"}},
      "lo": {"class_type": "LoraLoader", "inputs": {"model": ["un", 0], "clip": ["cl", 0], "lora_name": "MossMythD4rkL1nes.safetensors",
                                                     "strength_model": 1.0, "strength_clip": 1.0}},
      "src": {"class_type": "LoadImage", "inputs": {"image": os.environ.get("SRC", "sanguina_master.png")}},
      "ref": {"class_type": "LoadImage", "inputs": {"image": "sanguina_scythe_ref.png"}},
      "mask": {"class_type": "LoadImageMask", "inputs": {"image": os.environ.get("MASK", "sanguina_scythe_mask.png"), "channel": "red"}},
      "enc": {"class_type": "VAEEncode", "inputs": {"pixels": ["src", 0], "vae": ["va", 0]}},
      "nm": {"class_type": "SetLatentNoiseMask", "inputs": {"samples": ["enc", 0], "mask": ["mask", 0]}},
      "pos": enc(PROMPT), "neg": enc(NEG),
      "ks": {"class_type": "KSampler", "inputs": {"model": ["lo", 0], "positive": ["pos", 0], "negative": ["neg", 0], "latent_image": ["nm", 0],
             "seed": seed, "steps": 28, "cfg": 2.5, "sampler_name": "er_sde", "scheduler": "simple", "denoise": denoise}},
      "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["ks", 0], "vae": ["va", 0]}},
      # paste only the masked area back onto the untouched original
      "comp": {"class_type": "ImageCompositeMasked", "inputs": {"destination": ["src", 0], "source": ["dec", 0], "x": 0, "y": 0,
               "resize_source": False, "mask": ["mask", 0]}},
      "save": {"class_type": "SaveImage", "inputs": {"images": ["comp", 0], "filename_prefix": f"veilforge/sanguina/{os.environ.get('PREFIX', 'scythe_fix')}_{denoise}_{seed}"}},
    }

for seed in (4401, 4402):
    for dn in [float(x) for x in os.environ.get("DENOISE", "0.9,1.0").split(",")]:
        body = {"prompt": build(seed, dn), "front": True}   # jump ahead of the long video renders (runs after the current one)
        req = urllib.request.Request(URL + "/prompt", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            print("queued scythe fix", seed, dn, json.load(urllib.request.urlopen(req)).get("prompt_id"))
        except urllib.error.HTTPError as e:
            print("rejected", e.read().decode()[:1500]); sys.exit(1)
