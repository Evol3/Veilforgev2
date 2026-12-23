# Veilforge animation and voice pipeline: handoff for any model

**Who this is for:** any assistant continuing this work (Bionic, Strata, Gemini, Grok, Claude or another), and Rafael.
**Last updated:** 20 Dec 2026. For today's changes, see `UPDATE_NOTE_2026-12-20.md`.

**How to use it:**
1. Read sections 1–4 before touching anything.
2. Use the skills listed in section 9 for the method.
3. Before any multi-shot video, read the bible in `bible/`.

---

## 1. The project in one paragraph
Veilforge is Rafael's mobile gacha game: a 2D turn-based squad RPG, always **landscape 16:9**, with cinematic summons and ults.

Every character gets one video in three parts, built locally on Rafael's PC in ComfyUI:
1. **banner intro**
2. **cinematic short**
3. **gameplay ult**, 5–10 s by rarity (R 5 s, SR 6, SSR 7, UR 8–9, LR 10). It needs no enemies and is reused in-game.

**Art style:** MOSS + the **MossMythD4rkL1nes** LoRA ("MossMyth"): ink-heavy, detailed anime. Keep that detail.
**Benchmark:** Wuthering Waves ults.
**No 3D/Blender route.**
**Target:** launchable around Feb 2027, but quality decides the pace.

**Character facts so far:**
- **Saeka de Colmillo (UR):** see `bible/saeka_ur_showcase.md`.
- **Gekka Sanguina (LR, void):** next character. Master art is `input/sanguina_master_v4.png`.

## 2. The machine ("lion")
- **Hardware:** Windows 11, RTX 3080 10 GB, 32 GB RAM.
- **ComfyUI Desktop.** The API runs at `http://127.0.0.1:8188`.
- **Paths:**
  - Shared folders: **`E:\ComfyUI-Shared\{input,output,models}`** since 21 Dec 2026 (moved from `C:\Users\JtMis\AppData\Local\Comfy-Desktop\ComfyUI-Shared`; see `NOTES-2026-12-21-claude.md`).
  - Install: `...\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI` (has its own `models\qwen-tts`, `custom_nodes`, `user\default\workflows`, which is the sidebar, and `user\comfyui.log`).
  - Work folder: `C:\Users\JtMis\Documents\ComfyUI\` (scripts, `workflows\`, `voice\`, `veilforge_local\`).
- **Terminal:** ComfyUI's bottom panel → Terminal (or "Open Desktop Terminal"). It runs a venv shell whose working directory is the ComfyUI folder.
- **Never queue with the UI Run button while the batch count says 100.** Set it to 1.

## 3. Rules that must not be broken
1. **Fan service:** wanted in every scene, through poses, bounce and the smirk. **No tongue, no lip licking.**
2. **Saeka's weapons:**
   - Only her black armoured claw gauntlets, with every finger armoured and silver-steel claws, wreathed in teal spirit fire.
   - Attacks are claw-mark scratches.
   - **Never** swords, blades or "giant aura claws". Always put `sword, katana, blade, scythe, held weapon, energy blade` in the negative prompt.
3. **No face markings or tattoos** on Saeka.
4. **Continuity:** one location is described once in the bible and pasted word for word into every shot there. A new camera angle means a new shot. Use the same seed for every key in a shot.
5. **Approval gate:** draw keys first and show them to Rafael before animating. A key costs about 25 s; a move costs 5–10 min.
6. **No repeated beats.** The signature move (Saeka: the X claw scratch) appears only in the ult.
7. **Voices:**
   - Each character has one locked voice, unique in the roster.
   - English for now; native Japanese and Chinese voices later.
   - H3's own audio is sound effects only.
   - Saeka must sound mature (thirties), raspy, with a strong Latin American accent, sassy and abrupt. **Never childlike.**
8. **Do not edit** Rafael's own workflows (`moss_mossmyth_refs.json`, his original LTX workflows). Copy them instead. In the GitHub repo, follow START-HERE: model work goes in `veilforge-game/`. Never edit `art/character-designs/`, `art/presentation/`, `docs/story/` or `docs/casting/`.
9. **Never run CPU voice generation while ComfyUI is rendering.** RAM runs out and the renders slow about 10×.
10. **Never type passwords.**

## 4. Models (filenames as they appear in ComfyUI)
| Use | Model / settings |
|---|---|
| **Key drawings (MOSS)** | UNET `moss_image_sft_int8_convrot.safetensors`<br>CLIP `qwen3.5_9b_w4a8_gptq.safetensors` (type `moss_image`)<br>VAE `flux2-vae_small.safetensors`<br>LoRA `MossMythD4rkL1nes.safetensors` at 1.0 / 1.0<br>Prompt node `TextEncodeMOSSImageEdit` (format `ai-toolkit`, **image_strength 0**: above 0 it draws multi-panel sheets)<br>KSampler `er_sde`, `simple`, 25 steps, cfg 2.5<br>`EmptyFlux2LatentImage` 1344×768 |
| **Animation (H3, first+last frame)** | UNET `minimax_h3_fl2va_pruned_int8_convrot.safetensors`<br>CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (type `minimax`)<br>Video VAE `minimax_h3_video_vae_int8_convrot.safetensors`<br>Audio VAE `minimax_h3_audio_vae_fp32.safetensors`<br>Nodes: `MiniMaxH3ImageToVideo` (first_frame, last_frame, prompt, 1344, 768, length) → BasicGuider → SamplerCustomAdvanced (`res_multistep`, BasicScheduler simple, 20 steps) → VAEDecode + VAEDecodeAudio → CreateVideo 24 fps |
| **Turbo drafts** | LoRA `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors`, 8 steps |
| **H3 length (frames)** | Must sit on H3's frame grid: 22 = 0.9 s, 39 = 1.6 s, 56 = 2.3 s, 73 = 3 s, 124 = 5 s. Formula `n = round(sec*24); n + (5 - n % 17) % 17` |
| **H3 reference-to-video** | `minimax_h3_ref2va...` has `ref_images`, `ref_videos` and `ref_audios` inputs. Candidate route for lip sync with our voice. |
| **Voice** | Qwen3-TTS 1.7B (VoiceDesign, Base for cloning, CustomVoice) in `<install>\models\qwen-tts\`. The ComfyUI-Qwen-TTS node pack is installed in `custom_nodes`; its nodes load after a ComfyUI restart. |
| **LTX-2.5** | Workflows `Veilforge_LTX25_*` in the sidebar. Candidate route for audio-driven lip sync. |

## 5. The method: Bleach-cut, run fully inside ComfyUI
1. **Keys:** MOSS draws each important pose as a full illustration. All keys in a shot share the same camera line and seed.
2. **Moves:** H3 animates from key *i* to key *i+1*, with a short motion description (0.9 s for fast moves, 1.6 s for acting). Any fast move gets an extra key in the middle, otherwise it comes out as a smear.
3. **Holds:** each key is held for N frames using the full-detail key image (8–14 frames for a beat to read, 2–4 before a hit, 12+ for an end pose).
4. **Join:**
   - Drop the repeated first frame of every move after the first (`ImageFromBatch` index 1).
   - Picture order: hold0, move0, hold1, move1′, … (built with `ImageBatch` chains).
   - Sound: silence for holds (`EmptyAudio` with duration = frames/24) and H3 audio for moves (`AudioConcat`).
5. **Sound:**
   - Ambience loop under everything (`AudioMerge`; the scene audio goes in first because `AudioMerge` keeps the first input's length).
   - The scene audio is turned down by −8 dB, then the voice line is padded by "start seconds" and added on top.
   - `CreateVideo` → `SaveVideo` writes `output/veilforge/scenes/<name>`.
6. **Switches:** each key has a `ComfySwitchNode`. true = use the picked key image (LoadImage); false = MOSS draws it. Switch inputs are lazy, so the unused branch never runs. There is also an "ADD VOICE?" switch.

**Workflow files:** sidebar `Veilforge_Scene_*` (editable UI graphs with READ ME notes), `Veilforge_H3_image_to_video_keys` (one move) and `Veilforge 1 - Key drawing (editable)`.

**Generating a new scene workflow:**
1. Copy the example scene dicts in `tools/make_scenes.py` and edit them. Each dict has `camera`, `keys` (`pose`, optional `file`), `segs` (`[sec, motion]`), `holds`, `voice_line` (`file`, `start`), `ambience`.
   - **Note:** the example prompts in `make_scenes.py` are the old ones and still produce swords. Use the bible's camera lines and weapon rule (`bible/saeka_ur_showcase.md`) for anything new.
2. Run `python tools\make_scenes.py`. It writes `Documents\ComfyUI\workflows\Veilforge_Scene_<name>.json` and `queue_<name>.json`.
3. Queue it with `python Documents\ComfyUI\workflows\queue_scene.py queue_<name>.json`. That also embeds the editable graph in the output.

**Refresh the node list** (needed after installing nodes), from the ComfyUI terminal:
`python -c "import json,urllib.request as u;d=json.load(u.urlopen('http://127.0.0.1:8188/object_info'));json.dump({k:{'i':v.get('input'),'o':v.get('output'),'on':v.get('output_name')} for k,v in d.items()},open(r'C:\Users\JtMis\Documents\ComfyUI\object_info_all.json','w'))"`

## 6. ComfyUI API (for models with a shell or HTTP access)
| Action | Call |
|---|---|
| Queue a job | `POST /prompt {"prompt": <api graph>, "client_id": "...", "extra_data": {"extra_pnginfo": {"workflow": <ui graph>}}}`. Add `"front": true` to jump the queue. |
| Status | `GET /queue` (running/pending), `GET /history/<prompt_id>` |
| Stop | `POST /interrupt {}` (the running job), `POST /queue {"delete": [ids]}` (pending jobs) |
| Files | `GET /view?filename=&subfolder=&type=output`, `POST /upload/image` (multipart) |
| Free the GPU | `POST /free {"unload_models": true, "free_memory": true}` |
| Logs | `<install>\user\comfyui.log`. Progress bars show as `N/25` or `N/20`. A stall at "0/25 Model Initializing" for more than 5 min means it has hung: run `workflows\unstick.py`. |

**Tool access by model:**
- **Bionic:** has the ComfyUI MCP server (Settings → MCP → "ComfyUI", `Documents\ComfyUI\comfy-mcp-start.cmd`, comfy-mcp 0.13, `COMFY_LOCAL_URL=http://127.0.0.1:8188`).
- **Strata:** has the same server as a tool (Settings → Tools → ComfyUI, `cmd.exe /c comfy-mcp-start.cmd`). Not yet tested.
- **Others:** use the HTTP API above.

## 7. Voice pipeline
- **Plan and roster voice cards:** `VOICES.md`.
- **Tuning script:**
  - Command: `Documents\ComfyUI\saeka_voice_tune.py tune <seed> <round.json>`.
  - The round file is a list of `[name, extra_description_or_"!full description", text_or_"", seed]`. Takes are written to `Documents\ComfyUI\voice\tune\`.
  - On the GPU it's fast (`$env:TTS_DEVICE='cuda:0'`), but **only when ComfyUI's queue is empty**. Always set `$env:PYTHONUTF8=1`.
- **Locking a voice:** generate the chosen take, then clone every line from it with the Base model (`saeka_voice.py lines <ref.wav>`). That saves the clone prompt to `models\qwen-tts\voices\`. Note: the clone mode can't take emotion directions. For performed emotion, use voice design with the locked description and seed, and check by ear that it still sounds like her.
- **In ComfyUI** (after a restart): VoiceDesignNode, VoiceCloneNode, SaveVoiceNode, RoleBankNode, DialogueInferenceNode.

## 8. Current state and next steps
See `UPDATE_NOTE_2026-12-20.md` → "Next steps". In short:
1. Approve the keys.
2. Pick voice round 4 and lock it.
3. Build the sequence workflow (establishing push-in → pillar → claw ECU → ult → name card).
4. Restart ComfyUI so the TTS nodes load.
5. Lip-sync test.
6. ACE-Step music.
7. Sanguina.

## 9. Skills (method guides, in `veilforge_local\skills\`; also installed in Strata, and Bionic has its own copies)
| Skill | Covers |
|---|---|
| `veilforge-director` | Brief → bible → shot list → storyboard gate → render → revise by note |
| `veilforge-scenes` | Writing and judging scenes, the ult and banner templates, the checks |
| `veilforge-art-prompts` | MossMyth prompt writing for character art |
| `veilforge-pixel-sprites` | Sprites, animation and particles that keep the sprite's detail |

## 10. Known problems and fixes
| Problem | Fix |
|---|---|
| Wrong location between shots | Bible location card, pasted word for word |
| Swords | Weapon rule + negatives; never write "aura claws extending" |
| Bare fingers in close-ups | "Gauntlet covers every finger" + bare-hand negatives |
| Childlike voice | Say "mature woman in her thirties, low womanly chest voice, never girlish" |
| Calm, flat voice | Remove "slow and calm" from the description; ask for "abrupt, punchy, clipped, mocking" |
| H3 voices overlapping our voice | Use H3 audio as sound effects only; voice comes from Qwen |
| Silent holds | Ambience loop under the scene |
| ComfyUI hang | `unstick.py` |
| RAM thrash | Never run CPU text-to-speech during renders |
| Camera flip mid-move (a pounce key drawn from the front between back-view keys) | Keep every key on one camera side, or make the flip a planned impact cut |
