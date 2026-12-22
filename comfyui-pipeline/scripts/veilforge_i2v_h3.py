"""Veilforge - expression-driven shots (MiniMax H3 first/last-frame image-to-video + her locked voice for lip-sync).
H3 animates between two designed keyframes (from saeka_keyframes.py) and her Qwen3-TTS line is anchored into the
soundtrack, so the mouth moves to HER voice and the acting goes where we decided.
  python veilforge_i2v_h3.py             -> all shots
  python veilforge_i2v_h3.py awaken      -> one shot
Needs in ComfyUI input/: the chosen keyframes as saeka_key_*.png and the voice lines as saeka_*.wav
"""
import json, sys, urllib.request
URL = "http://127.0.0.1:8188"
W, H, STEPS = 1344, 768, 20

STYLE = ("Dark fantasy 2D anime feature-film key animation in a highly detailed ink-illustration style: dense, intricate black "
         "ink linework and fine hatching, richly rendered armor, fur and hair strands, deep navy, charcoal and black palette with "
         "glowing teal spirit-fire accents, painterly backgrounds, volumetric moonlight, drifting embers. Never 3D, never CGI.")
CHAR = ("She is Saeka de Colmillo, an adult wolf girl warrior: dark skin, glowing yellow eyes with slit pupils, fangs, black wolf "
        "ears, very long wild black hair with grey streaks, grey wolf tail, black scale armor with gold trim, grey fur collar, "
        "navy cape, clawed gauntlets wreathed in teal spirit fire. She looks exactly like the keyframes.")
TIMING = ("Animation: hand-drawn TV anime timing, mostly on twos, strong key poses and brief holds on expressions, smooth "
          "eased transitions between expressions, natural blinks, lips moving in sync with her spoken line, soft bouncy "
          "secondary motion on her chest, hair and fur, no morphing, no jitter.")
DONT = ("Her only voice is the provided dialogue audio; no other voices, no singing, no text, no subtitles, no nudity, keep her "
        "face and outfit identical to the keyframes.")

SHOTS = {
  "awaken": dict(
      first="saeka_key_eyes_closed.png", last="saeka_key_smirk.png", seconds=5,
      voice=("saeka_shot02_whisper.wav", 36),
      text="The video opens exactly on the first frame and ends exactly on the last frame. Extreme close-up at night: her eyes "
           "are closed, hair drifting across her cheek. Her eyes snap open, glowing yellow with teal fire reflected in them, she "
           "slowly turns toward the viewer, the camera drifting from her lips to her eyes, her face clean with no face markings or tattoos, and whispers \"Tonight... the moon hunts.\", then a slow fanged smirk spreads and "
           "holds. The camera pushes in very slowly.\nAudio: soft wind, a heartbeat thump as her eyes open, her husky whisper, a "
           "low choir breath."),
  "card": dict(
      first=None, last="saeka_key_card.png", seconds=6.5,
      voice=("saeka_card_intro.wav", 48),
      text="The card reveal. A white-teal flash clears to a dark stage with a soft spotlight and drifting teal embers. She lands "
           "lightly and settles into the exact pose of the last frame, framed from the knees up with her face clearly lit, her body bouncing softly as she lands, cocks her hip, gives the viewer a teasing wink, then says \"Saeka de "
           "Colmillo. Try to keep up... heh.\" with a teasing smirk and a short laugh, and holds completely still for the last "
           "second, camera locked off, ending exactly on the last frame.\nAudio: a whoosh into a bright crystalline chime, her line, "
           "a triumphant orchestral sting."),
}

def frames(sec):
    n = max(5, round(sec * 24)); return n + (5 - n % 17) % 17

def build(name, s, seed):
    p = {
      "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_fl2va_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
      "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
      "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_int8_convrot.safetensors"}},
      "avae": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
      "i2v": {"class_type": "MiniMaxH3ImageToVideo", "inputs": {"clip": ["clip", 0], "vae": ["vae", 0],
              "prompt": "\n".join([STYLE, CHAR, s["text"], TIMING, DONT]), "width": W, "height": H, "length": frames(s["seconds"])}},
      "noise": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
      "sampler": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
      "sched": {"class_type": "BasicScheduler", "inputs": {"model": ["unet", 0], "scheduler": "simple", "steps": STEPS, "denoise": 1.0}},
      "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["sca", 0], "vae": ["vae", 0]}},
      "adec": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["sca", 0], "vae": ["avae", 0]}},
      "mk": {"class_type": "CreateVideo", "inputs": {"images": ["dec", 0], "audio": ["adec", 0], "fps": 24}},
      "save": {"class_type": "SaveVideo", "inputs": {"video": ["mk", 0], "filename_prefix": f"veilforge/trailer/saeka_i2v_{name}", "format": "auto", "codec": "auto"}},
    }
    for key in ("first", "last"):
        if s[key]:
            p[key] = {"class_type": "LoadImage", "inputs": {"image": s[key]}}
            p["i2v"]["inputs"][key + "_frame"] = [key, 0]
    cond = ["i2v", 0]
    if s.get("voice"):
        p["vo"] = {"class_type": "LoadAudio", "inputs": {"audio": s["voice"][0]}}
        p["vguide"] = {"class_type": "MiniMaxH3AddGuide", "inputs": {"positive": cond, "latent": ["i2v", 1], "frame_idx": s["voice"][1],
                                                                     "audio_vae": ["avae", 0], "audio": ["vo", 0]}}
        cond = ["vguide", 0]
    p["guider"] = {"class_type": "BasicGuider", "inputs": {"model": ["unet", 0], "conditioning": cond}}
    p["sca"] = {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise", 0], "guider": ["guider", 0], "sampler": ["sampler", 0],
                                                                  "sigmas": ["sched", 0], "latent_image": ["i2v", 1]}}
    return p

for i, name in enumerate(sys.argv[1:] or list(SHOTS)):
    req = urllib.request.Request(URL + "/prompt", data=json.dumps({"prompt": build(name, SHOTS[name], 9900 + i)}).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        print("queued", name, json.load(urllib.request.urlopen(req)).get("prompt_id"))
    except urllib.error.HTTPError as e:
        print("rejected", name, e.read().decode()[:1500]); sys.exit(1)
