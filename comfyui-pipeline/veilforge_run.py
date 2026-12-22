"""Veilforge local scene runner: key drawings (MOSS + MossMyth) -> H3 inbetweens -> stitched clip, all on this PC.

Folders (next to this script):
  characters/<name>.json   look, style and voice of one character
  scenes/<scene>.json      one cut: camera, key poses, motions between them, holds, voice lines
  scenes/<scene>/          everything the runner makes for that scene (keys, contact sheet, segments, final clip)

Commands (run in the ComfyUI terminal, from this folder):
  python veilforge_run.py keys  <scene>              draw every key pose (3 seeds each) and make contact.png
  python veilforge_run.py pick  <scene> 7101         use seed 7101 for every key ...
  python veilforge_run.py pick  <scene> 7101 7101 7202 7101   ... or one seed per key, in order
  python veilforge_run.py segs  <scene>              render the inbetweens and stitch the final clip
  python veilforge_run.py stitch <scene>             re-stitch only (after changing holds or voice lines)
  python veilforge_run.py all   <scene> [seed]       keys -> pick one seed for all -> segs -> stitch, unattended
  python veilforge_run.py new   <scene> <character>  write a starter scene file to fill in

ComfyUI must be running. Results: scenes/<scene>/<scene>_final.mp4
"""
import json, os, sys, time, uuid, shutil, subprocess, urllib.request, urllib.parse

URL = "http://127.0.0.1:8188"
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1344, 768, 24
SEEDS = (7101, 7202, 7303)

# ----------------------------------------------------------------- small helpers
def load(kind, name):
    with open(os.path.join(HERE, kind, name + ".json"), encoding="utf-8") as f:
        return json.load(f)

def sdir(scene, *sub):
    p = os.path.join(HERE, "scenes", scene, *sub); os.makedirs(p, exist_ok=True); return p

def api(path, data=None, raw=False):
    req = urllib.request.Request(URL + path, data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json"} if data is not None else {})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
    return body if raw else json.loads(body or b"{}")

def queue(graph, label):
    try:
        pid = api("/prompt", {"prompt": graph, "client_id": "veilforge_run"})["prompt_id"]
    except urllib.error.HTTPError as e:
        sys.exit(f"ComfyUI rejected {label}: {e.read().decode()[:1500]}")
    print("queued", label); return pid

def wait(pids, what):
    """Poll ComfyUI history until every prompt id has finished; return {pid: [output file dicts]}."""
    done, t0 = {}, time.time()
    while len(done) < len(pids):
        for pid in pids:
            if pid in done: continue
            h = api(f"/history/{pid}")
            if pid in h:
                st = h[pid].get("status", {})
                if st.get("status_str") == "error":
                    sys.exit(f"render failed ({what}): {json.dumps(st.get('messages', ''))[:800]}")
                files = []
                for out in h[pid].get("outputs", {}).values():
                    for v in out.values():
                        if isinstance(v, list):
                            files += [x for x in v if isinstance(x, dict) and "filename" in x]
                done[pid] = files
        print(f"\r{what}: {len(done)}/{len(pids)} done, {int(time.time() - t0)} s", end="", flush=True)
        if len(done) < len(pids): time.sleep(10)
    print(); return done

def download(f, dest):
    q = urllib.parse.urlencode({"filename": f["filename"], "subfolder": f.get("subfolder", ""), "type": f.get("type", "output")})
    open(dest, "wb").write(api("/view?" + q, raw=True)); return dest

def upload(path, name):
    """Put an image into ComfyUI's input folder (overwrites)."""
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n"
            f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\nContent-Type: image/png\r\n\r\n").encode() \
        + open(path, "rb").read() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(URL + "/upload/image", data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    urllib.request.urlopen(req, timeout=60).read()

def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe: return exe
    try:
        import imageio_ffmpeg
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "imageio-ffmpeg"], check=True)
        import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def frames(sec):
    n = max(5, round(sec * FPS)); return n + (5 - n % 17) % 17   # H3 lengths: 17n+5

# ----------------------------------------------------------------- graphs
def moss_graph(ch, camera, pose, seed, prefix):
    pos = "masterpiece, best quality, highres, absurdres, newest,\nsingle image, " + ch["tags"] + "\n" + camera + "\n" + pose + "\n" + ch["style"]
    neg = ch["negative"]
    enc = lambda t: {"class_type": "TextEncodeMOSSImageEdit", "inputs": {"clip": ["lo", 1], "prompt": t, "edit_format": "ai-toolkit",
                     "images.image_0": ["ref", 0], "image_strength": 0.0}}
    return {
      "un": {"class_type": "UNETLoader", "inputs": {"unet_name": "moss_image_sft_int8_convrot.safetensors", "weight_dtype": "default"}},
      "cl": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3.5_9b_w4a8_gptq.safetensors", "type": "moss_image", "device": "default"}},
      "va": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae_small.safetensors"}},
      "lo": {"class_type": "LoraLoader", "inputs": {"model": ["un", 0], "clip": ["cl", 0], "lora_name": ch.get("lora", "MossMythD4rkL1nes.safetensors"),
                                                     "strength_model": 1.0, "strength_clip": 1.0}},
      "ref": {"class_type": "LoadImage", "inputs": {"image": ch["ref_image"]}},
      "pos": enc(pos), "neg": enc(neg),
      "lat": {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": W, "height": H, "batch_size": 1}},
      "ks": {"class_type": "KSampler", "inputs": {"model": ["lo", 0], "positive": ["pos", 0], "negative": ["neg", 0], "latent_image": ["lat", 0],
             "seed": seed, "steps": 25, "cfg": 2.5, "sampler_name": "er_sde", "scheduler": "simple", "denoise": 1.0}},
      "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["ks", 0], "vae": ["va", 0]}},
      "save": {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": prefix}},
    }

H3_TIME = ("This is an inbetween: the video starts exactly on the first frame and ends exactly on the last frame, with the same camera and "
           "background. Strong, fast, eased anime motion between the two poses with real weight, smear frames only on the fastest moment, "
           "hair, cape and tail following through. No morphing, no flicker, no new characters, no text, no tongue.")

def h3_graph(ch, scene, i, text, sec, seed, prefix):
    prompt = "\n".join([ch["h3_style"], ch["h3_character"], "SHOT: " + text, H3_TIME,
                        "Audio: " + ch.get("h3_audio", "whooshes, impacts and ambience only, no voices.")])
    return {
      "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_fl2va_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
      "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
      "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_int8_convrot.safetensors"}},
      "avae": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
      "first": {"class_type": "LoadImage", "inputs": {"image": f"cut_{scene}_k{i}.png"}},
      "last": {"class_type": "LoadImage", "inputs": {"image": f"cut_{scene}_k{i + 1}.png"}},
      "i2v": {"class_type": "MiniMaxH3ImageToVideo", "inputs": {"clip": ["clip", 0], "vae": ["vae", 0], "prompt": prompt,
              "width": W, "height": H, "length": frames(sec), "first_frame": ["first", 0], "last_frame": ["last", 0]}},
      "noise": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
      "sampler": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
      "sched": {"class_type": "BasicScheduler", "inputs": {"model": ["unet", 0], "scheduler": "simple", "steps": 20, "denoise": 1.0}},
      "guider": {"class_type": "BasicGuider", "inputs": {"model": ["unet", 0], "conditioning": ["i2v", 0]}},
      "sca": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise", 0], "guider": ["guider", 0], "sampler": ["sampler", 0],
              "sigmas": ["sched", 0], "latent_image": ["i2v", 1]}},
      "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["sca", 0], "vae": ["vae", 0]}},
      "adec": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["sca", 0], "vae": ["avae", 0]}},
      "mk": {"class_type": "CreateVideo", "inputs": {"images": ["dec", 0], "audio": ["adec", 0], "fps": FPS}},
      "save": {"class_type": "SaveVideo", "inputs": {"video": ["mk", 0], "filename_prefix": prefix, "format": "auto", "codec": "auto"}},
    }

# ----------------------------------------------------------------- stages
def stage_keys(scene):
    sc = load("scenes", scene); ch = load("characters", sc["character"])
    seeds = sc.get("seeds", SEEDS); jobs = {}
    for i, pose in enumerate(sc["keys"]):
        for s in seeds:
            jobs[queue(moss_graph(ch, sc["camera"], pose, s, f"veilforge/scenes/{scene}/k{i}_{s}"), f"{scene} key {i} seed {s}")] = (i, s)
    res = wait(list(jobs), "keys")
    kd = sdir(scene, "keys")
    for pid, files in res.items():
        i, s = jobs[pid]; download(files[0], os.path.join(kd, f"k{i}_{s}.png"))
    contact(scene, len(sc["keys"]), seeds)

def contact(scene, n, seeds):
    from PIL import Image, ImageDraw
    kd = sdir(scene, "keys"); w, h = 448, 256
    sheet = Image.new("RGB", (w * len(seeds), h * n), (15, 15, 15))
    for i in range(n):
        for c, s in enumerate(seeds):
            p = os.path.join(kd, f"k{i}_{s}.png")
            if os.path.exists(p):
                im = Image.open(p).convert("RGB").resize((w, h)); ImageDraw.Draw(im).text((6, 6), f"k{i}  seed {s}", fill=(255, 230, 0))
                sheet.paste(im, (c * w, i * h))
    out = os.path.join(sdir(scene), "contact.png"); sheet.save(out); print("contact sheet:", out)

def stage_pick(scene, seeds):
    sc = load("scenes", scene); n = len(sc["keys"])
    seeds = seeds * n if len(seeds) == 1 else seeds
    if len(seeds) != n: sys.exit(f"give 1 seed or {n} seeds")
    kd = sdir(scene, "keys"); picked = sdir(scene, "picked")
    for i, s in enumerate(seeds):
        src = os.path.join(kd, f"k{i}_{s}.png")
        shutil.copy(src, os.path.join(picked, f"k{i}.png")); upload(src, f"cut_{scene}_k{i}.png")
    print("picked", seeds, "and sent them to ComfyUI input")

def stage_segs(scene):
    sc = load("scenes", scene); ch = load("characters", sc["character"])
    jobs = {}
    for i, (sec, text) in enumerate(sc["segs"]):
        jobs[queue(h3_graph(ch, scene, i, text, sec, 8100 + i, f"veilforge/scenes/{scene}/seg{i}{i + 1}"), f"{scene} segment {i}->{i + 1}")] = i
    res = wait(list(jobs), "inbetweens")
    sd = sdir(scene, "segs")
    for pid, files in res.items():
        download(files[0], os.path.join(sd, f"seg{jobs[pid]}.mp4"))
    stage_stitch(scene)

def stage_stitch(scene):
    """Join segments: drop each shared boundary frame, hold keys (full-detail drawings) for the scene's hold counts,
    keep the audio in sync, then lay the character's voice lines on top with the bed ducked under them."""
    sc = load("scenes", scene); ff = ffmpeg(); sd = sdir(scene, "segs"); pk = sdir(scene, "picked"); tmp = sdir(scene, "tmp")
    holds = sc.get("holds", [0] * (len(sc["segs"]) + 1)); parts = []
    run = lambda *a: subprocess.run([ff, "-loglevel", "error", "-y", *a], check=True)
    def nframes(p):
        r = subprocess.run([ff, "-i", p, "-map", "0:v:0", "-f", "framemd5", "-"], capture_output=True, text=True).stdout
        return sum(1 for l in r.splitlines() if l and not l.startswith("#"))
    def hold(i, n):
        if n <= 0: return
        p = os.path.join(tmp, f"hold{i}.mp4")
        run("-loop", "1", "-i", os.path.join(pk, f"k{i}.png"), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-vf",
            f"scale={W}:{H},format=yuv420p", "-r", str(FPS), "-frames:v", str(n), "-t", f"{n / FPS}", "-c:v", "libx264", "-crf", "14",
            "-preset", "veryfast", "-c:a", "aac", "-shortest", p)
        parts.append(p)
    for i in range(len(sc["segs"])):
        hold(i, holds[i]); src = os.path.join(sd, f"seg{i}.mp4"); n = nframes(src); a = 1 if i else 0
        t0, d = a / FPS, (n - a) / FPS; p = os.path.join(tmp, f"part{i}.mp4")
        run("-i", src, "-vf", f"trim=start_frame={a}:end_frame={n},setpts=PTS-STARTPTS,scale={W}:{H},format=yuv420p",
            "-af", f"atrim={t0}:{t0 + d},asetpts=PTS-STARTPTS,aresample=48000,apad,atrim=0:{d}", "-ac", "2", "-r", str(FPS),
            "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-c:a", "aac", p)
        parts.append(p)
    hold(len(sc["segs"]), holds[-1])
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(tmp, "joined.mp4")
    run("-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-c:a", "aac", joined)
    final = os.path.join(sdir(scene), f"{scene}_final.mp4"); lines = sc.get("voice", [])
    if not lines:
        shutil.copy(joined, final)
    else:   # [[wav path, start seconds, gain], ...]; the bed drops to 16% while each line plays
        ch = load("characters", sc["character"]); vdir = ch.get("voice_dir", "")
        ins = ["-i", joined]; fc = []; duck = []
        for k, (wav, t, g) in enumerate(lines, 1):
            wavp = wav if os.path.isabs(wav) else os.path.join(vdir, wav)
            ins += ["-i", wavp]; ms = int(t * 1000)
            fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={ms}|{ms}[v{k}]")
            duck.append(f"between(t,{t - 0.05},{t + voice_len(ff, wavp) + 0.1})")
        fc.insert(0, f"[0:a]volume='if({'+'.join(duck)},0.16,1)':eval=frame[bed]")
        fc.append("[bed]" + "".join(f"[v{k}]" for k in range(1, len(lines) + 1)) + f"amix=inputs={len(lines) + 1}:normalize=0:duration=first[a]")
        run(*ins, "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", final)
    print("final clip:", final)

def voice_len(ff, p):
    r = subprocess.run([ff, "-i", p], capture_output=True, text=True).stderr
    hms = r.split("Duration: ")[1].split(",")[0].split(":")
    return int(hms[0]) * 3600 + int(hms[1]) * 60 + float(hms[2])

def stage_new(scene, character):
    p = os.path.join(HERE, "scenes", scene + ".json")
    if os.path.exists(p): sys.exit("scene exists: " + p)
    tpl = {"character": character,
           "camera": "medium shot, <angle>, <location>, <lighting>, camera locked off,",
           "keys": ["<pose 1>", "<pose 2>", "<pose 3>"],
           "segs": [[0.9, "<motion from pose 1 to pose 2>"], [1.6, "<motion from pose 2 to pose 3>"]],
           "holds": [4, 8, 12],
           "voice": [],
           "notes": "keys: one pose per line, same camera line for all. segs: seconds of motion + what happens (0.9 fast, 1.6 slow). "
                    "holds: extra frames each key stays on screen (one number per key). voice: [file in the character's voice_dir, start seconds, gain]."}
    os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(tpl, open(p, "w", encoding="utf-8"), indent=2); print("wrote", p)

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd, scene = sys.argv[1], sys.argv[2]
    if cmd == "keys": stage_keys(scene)
    elif cmd == "pick": stage_pick(scene, [int(x) for x in sys.argv[3:]] or [SEEDS[0]])
    elif cmd == "segs": stage_segs(scene)
    elif cmd == "stitch": stage_stitch(scene)
    elif cmd == "all":
        stage_keys(scene); stage_pick(scene, [int(sys.argv[3])] if len(sys.argv) > 3 else [SEEDS[0]]); stage_segs(scene)
    elif cmd == "new": stage_new(scene, sys.argv[3] if len(sys.argv) > 3 else "saeka")
    else: sys.exit(__doc__)
