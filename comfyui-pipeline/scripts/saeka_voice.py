"""Veilforge - Saeka de Colmillo's voice (Qwen3-TTS, run inside the ComfyUI venv, no UI needed).

  python saeka_voice.py design            -> 6 candidate voices (2 styles x 3 seeds) from her character profile
  python saeka_voice.py lines [cand.wav]  -> clones ONE chosen voice and speaks every trailer line with it

Cloning every line from the same reference is what keeps her voice identical across shots.
Outputs go to <ComfyUI output>/veilforge/voice/.
"""
import os, sys, json
CUI = os.getcwd()                                   # run from the ComfyUI folder (the Desktop terminal starts there)
NODE = os.path.join(CUI, "custom_nodes", "ComfyUI-Qwen-TTS")
sys.path[:0] = [NODE, os.path.join(NODE, "qwen_tts")]
sys.path.insert(0, CUI)

import subprocess, urllib.request
# apply the package's transformers-5 compatibility shim (idempotent)
subprocess.run([sys.executable, os.path.join("tools", "transformers5_shim.py")], cwd=NODE)
# ask the running ComfyUI to release its models (skipped when TTS runs on the CPU) so the GPU is free (ignored if ComfyUI is busy or closed)
try:
    if os.environ.get("TTS_DEVICE", "cuda") == "cpu": raise RuntimeError("TTS on CPU, leaving ComfyUI alone")
    urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:8188/free", data=b'{"unload_models": true, "free_memory": true}',
                                                  headers={"Content-Type": "application/json"}), timeout=5)
except Exception as e:
    print("note: could not ask ComfyUI to free memory:", e)
import torch, soundfile as sf
import folder_paths
from qwen_tts import Qwen3TTSModel

MODELS = os.path.join(folder_paths.models_dir, "qwen-tts")
OUT = os.path.join(folder_paths.get_output_directory(), "veilforge", "voice")
os.makedirs(OUT, exist_ok=True)

# ---- Character voice profile ------------------------------------------------------------
# Saeka de Colmillo ("of the Fang"): adult wolf-girl warrior, late twenties, a lone moon-hunter.
# Personality: predatory calm, cocky and teasing, playful cruelty, enjoys the hunt; turns feral in battle.
# Voice: low alto, husky and slightly smoky with a soft rasp, warm chest resonance, relaxed unhurried delivery,
# a smile you can hear, a purr on teasing lines and a growling edge when she fights.
BASE_PROFILE = ("A confident adult Latina woman in her late twenties with a low, scratchy, raspy alto voice: gravelly and "
                "husky with a rough, smoky grit and a touch of vocal fry, breathy at the ends of phrases. She speaks English "
                "with a clear Latin American Spanish accent, slightly rolled R's and warm, sultry vowels, slow and calm like a "
                "predator who knows she has already won, teasing and playful with a dangerous edge.")
STYLES = {
    "C_latina_rasp": BASE_PROFILE,
    "D_latina_rasp_deep": BASE_PROFILE + " Her voice is even deeper and rougher, with heavy rasp, almost growling.",
}
REF_TEXT = ("They call me Saeka de Colmillo. I hunt beneath the full moon, and nothing I chase has ever escaped me... "
            "not once. So go on, run. I like it when they run.")

LINES = [  # (file name, text, delivery instruction) - instructions change emotion, never the voice
    ("shot02_whisper", "Tonight... the moon hunts.",
     "Low, intimate whisper, slow and menacing, with a slight smile."),
    ("shot06_tooslow", "Too slow.",
     "Cool and smug, quiet and unimpressed, drawn out slightly."),
    ("card_intro", "Saeka de Colmillo. Try to keep up... heh.",
     "Confident and teasing, ending with a short low playful laugh."),
    ("battle_roar", "Raaagh!",
     "A fierce, feral roar full of power, like an enraged wolf, but still her voice."),
]

DEVICE = os.environ.get("TTS_DEVICE", "cuda:0")   # set TTS_DEVICE=cpu to leave the GPU to a running render
def load(kind):
    path = os.path.join(MODELS, kind)
    print("loading", path, "on", DEVICE)
    return Qwen3TTSModel.from_pretrained(path, device_map=DEVICE, dtype=torch.bfloat16 if DEVICE != "cpu" else torch.float32)

def save(name, wavs, sr):
    p = os.path.join(OUT, name + ".wav"); sf.write(p, wavs[0], sr); print("saved", p)
    return p

mode = sys.argv[1] if len(sys.argv) > 1 else "design"
if mode == "design":
    m = load("Qwen3-TTS-12Hz-1.7B-VoiceDesign")
    for style, instruct in STYLES.items():
        for seed in (11, 22, 33):
            torch.manual_seed(seed)
            wavs, sr = m.generate_voice_design(text=REF_TEXT, instruct=instruct, language="English")
            save(f"saeka_candidate_{style}_{seed}", wavs, sr)
    json.dump({"ref_text": REF_TEXT, "styles": STYLES}, open(os.path.join(OUT, "saeka_profile.json"), "w"), indent=1)
elif mode == "lines":
    ref = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUT, "saeka_candidate_C_latina_rasp_11.wav")
    m = load("Qwen3-TTS-12Hz-1.7B-Base")
    prompt = m.create_voice_clone_prompt(ref_audio=ref, ref_text=REF_TEXT)
    vdir = os.path.join(MODELS, "voices"); os.makedirs(vdir, exist_ok=True)
    torch.save(prompt, os.path.join(vdir, "saeka_de_colmillo.pt"))      # her locked voice, reused for every future line
    for name, text, instruct in LINES:
        torch.manual_seed(7)
        try:
            wavs, sr = m.generate_voice_clone(text=text, language="English", voice_clone_prompt=prompt, instruct=instruct)
        except TypeError:
            wavs, sr = m.generate_voice_clone(text=text, language="English", voice_clone_prompt=prompt)
        save("saeka_" + name, wavs, sr)
print("done")
