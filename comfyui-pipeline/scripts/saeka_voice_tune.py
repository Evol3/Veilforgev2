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


# ---- fine-tune variants of C3 (same seed 33 = same starting voice, one change each) ----
VAR = {
  "0_C3_original": "",
  "1_raspier":  " Make the rasp much stronger: heavy gravel and grit on every word, a rough, worn, smoky throat.",
  "2_more_accent": " Make her Latin American Spanish accent much stronger: clearly rolled R's, open Spanish vowels, Latina rhythm and melody.",
  "3_more_fry": " Add much more vocal fry: a crackly, sultry creak at the ends of words and phrases.",
  "4_deeper": " Pitch her voice lower and darker, a deep contralto close to a growl.",
  "5_all_combined": " Make the rasp much stronger with heavy gravel, a much stronger Latin American Spanish accent with rolled R's, more vocal fry at the ends of phrases, and a slightly deeper pitch.",
}
mode = sys.argv[1] if len(sys.argv) > 1 else "tune"
import shutil
DOCS = os.path.join(os.path.expanduser("~"), "Documents", "ComfyUI", "voice", "tune"); os.makedirs(DOCS, exist_ok=True)
seeds = [int(s) for s in (sys.argv[2].split(",") if len(sys.argv) > 2 else ["33"])]
if len(sys.argv) > 3:   # round file: [[name, extra, text_or_empty, seed], ...]
    RUN = json.load(open(sys.argv[3], encoding="utf-8"))
else:
    RUN = [[n, e, "", s] for n, e in VAR.items() for s in seeds]
m = load("Qwen3-TTS-12Hz-1.7B-VoiceDesign")
for name, extra, text, seed in RUN:
    if True:
        torch.manual_seed(seed)
        wavs, sr = m.generate_voice_design(text=text or REF_TEXT, instruct=(extra[1:] if extra.startswith("!") else STYLES["C_latina_rasp"] + extra), language="English")
        p = save(f"saeka_tune_{name}_s{seed}", wavs, sr); shutil.copy(p, DOCS)
json.dump({"ref_text": REF_TEXT, "base": STYLES["C_latina_rasp"], "variants": VAR}, open(os.path.join(DOCS, "tune_variants.json"), "w"), indent=1)
print("done")
