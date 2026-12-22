# Veilforge update note: 20 Dec 2026

Written by Claude for Rafael and for any model that continues this work (Bionic, Strata, Gemini, Grok, Claude).
Read `HANDOFF.md` first for the full system. This note covers only what changed today.

## Decisions Rafael made today
- **ComfyUI does everything, end to end, like Kling.** Keys → animation → holds → voice → ambience → final mp4 in one Run. No terminal scripts or external mixing for the final result.
- **Bleach-cut is the method.** MOSS draws key poses, H3 animates between them, and holds give the anime timing. Extra keys go in the middle of fast moves.
- **Saeka's full showcase video, in this order:**
  1. Wide establishing shot of the moonlit gothic town, Saeka small and **standing** on top of a tall broken column.
  2. Camera **pushes in**: back turned → sassy look over the shoulder with a very slight smirk → feral snap → feral crouch **on the column top**.
  3. **Extreme close-up of her armoured claw** digging into the column; the stone cracks and **shatters as she launches**.
  4. Her **ult** (the X claw scratch), no enemies. This is also the in-game ult.
  5. Seamless cut to her **intro card with her name**.
- **Weapons:** Saeka's only weapons are her **black armoured claw gauntlets** (every finger armoured, silver-steel claws) wreathed in teal spirit fire, as in `input/saeka_concept_design.png`. Attacks are **claw-mark scratches**. **Never swords or blades.**
- **Voice (English only for now; native Japanese and Chinese voices per character later):**
  - Engine: Qwen3-TTS (the ComfyUI-Qwen-TTS node pack from the "ElevenLabs just got wrecked" video).
  - Favourite so far: **round 3 "h", rude sass, seed 11**.
  - Wanted: raspier, a stronger Spanish accent, more Latina sass, harder rolled R's, abrupt and almost rude.
  - **Must sound mature (thirties), never girlish or childlike.**
- **Lip sync** only on talking close-ups. H3's own audio is used for sound effects only, never for her voice.
- **Every character gets a unique, locked voice.**
- **Music comes later** (ACE-Step, local).

## Built today
| What | Where |
|---|---|
| Editable key-drawing workflow (MOSS) | ComfyUI sidebar + `Documents\ComfyUI\workflows\Veilforge 1 - Key drawing (editable).json` |
| Editable image-to-video workflow (H3 first+last frame, flat graph) | Sidebar: `Veilforge_H3_image_to_video_keys` |
| **All-in-one scene workflows** (per-key "use my key / draw it" switches, moves, holds, trim, join, voice, ambience, final mp4) | Sidebar: `Veilforge_Scene_all_in_one`, `Veilforge_Scene_saeka_open_pillar_6k`, `Veilforge_Scene_saeka_ult_x_7k` |
| Scene workflow generator (writes UI + API JSON from a scene dict) | `scene_wf.py`, `make_scenes.py` (Claude's sandbox; logic documented in HANDOFF.md) |
| Queue helpers | `Documents\ComfyUI\workflows\queue_scene.py`, `interrupt.py`, `unstick.py` |
| Night wind ambience loop (58 s, so holds are never silent) | `input\veilforge_ambience_wind_night.wav` |
| Voice fine-tune script (Qwen3-TTS voice design, rounds from JSON) | `Documents\ComfyUI\saeka_voice_tune.py`, `voice_round2/3/4.json`; takes in `Documents\ComfyUI\voice\tune\` |
| Voice plan | `veilforge_local\VOICES.md` |
| **Director skill** (brief → bible → shot list → storyboard approval → render → revise by note) | `veilforge_local\skills\veilforge-director\` (+ copied to Strata) |
| Saeka showcase bible (locked character / location / camera / voice + revision log) | `veilforge_local\bible\saeka_ur_showcase.md` |
| Scenes skill fixed (the old "giant aura claws" wording produced swords) | `veilforge_local\skills\veilforge-scenes\SKILL.md` |
| Strata: ComfyUI connected as a tool server (Settings → Tools → ComfyUI, `cmd.exe /c comfy-mcp-start.cmd`) | Not yet tested: needs a Strata restart and a model loaded |
| Strata: 14 skills added (docx, pdf, pptx, xlsx, skill-creator, mcp-builder, web-artifacts-builder, canvas-design, algorithmic-art, theme-factory, slack-gif-creator, veilforge-pixel-sprites, veilforge-director, veilforge-scenes) | `C:\Users\JtMis\.strata\data\skills\` |

## Renders made today
- `output\veilforge\scenes\saeka_open_pillar_6k_00001_.mp4`: the first fully ComfyUI-made scene (6 keys, voice and sound). The extra keys fixed the smeared fast moves. **Superseded:** the location didn't match the establishing shot.
- `output\veilforge\cuts\...` and the Bleach-cut tests (4-key pillar and ult) from the night before.
- The ult 7-key render was **stopped** because its keys drew swords.

## Key redraws (await Rafael's approval before animating)
| Folder (`output\veilforge\scenes\...`) | Contents | Status |
|---|---|---|
| `keys_estab\` | Standing establishing shot, 3 seeds | |
| `keys_pillar2\` | Pillar keys k0–k3 in the establishing shot's town, 2 seeds each | |
| `keys_claw2\` | Claw close-up keys k1–k2 with fully armoured fingers, + `saeka_claw_k0_s7404_00001_.png` | Picked: seed 7404 for k0–k2 |
| `keys_ult2\` | Ult keys k0–k6 with claw scratches, no swords, 2 seeds each | |

## Lessons (rules now in the skills)
1. **Describe each location and each weapon once (in the bible) and paste it word for word.** Re-describing them is what caused the wrong city and the swords.
2. **Never run CPU voice generation while ComfyUI renders.** Both compete for the 32 GB of RAM and the renders slowed about 10× (one step took 72 min instead of about 1).
3. ComfyUI can hang at "0/25 Model Initializing". Fix it with `workflows\unstick.py` (interrupt + re-queue). Note that re-queuing redraws images that already finished.
4. The ComfyUI-Qwen-TTS nodes are installed but **only load after a ComfyUI restart**. Do the restart only when the queue is empty.
5. ComfyUI `AudioMerge` keeps the **first** input's length. So use the scene audio first and the ambience or voice second.
6. MOSS + MossMyth draws bare fingers unless told "fully armoured gauntlet over every finger" and given bare-hand negatives.

## Next steps (in order)
1. Rafael approves the key picks (establishing, pillar, claw, ult).
2. Voice round 4 (r3 h + raspier + stronger accent + mature) → Rafael picks → lock as a saved voice preset.
3. Build the **sequence workflow**: establishing (push-in) → pillar → claw ECU → ult → intro card + name overlay, with voice and ambience; render it.
4. Restart ComfyUI (queue empty) so the Qwen-TTS nodes load, then move the voice into the workflow.
5. Lip-sync test on one talking close-up (LTX audio-driven vs H3 reference audio).
6. Music with ACE-Step (download its model).
7. Test Strata + ComfyUI after the restart.
8. Later: Sanguina with the same director bible method; Japanese and Chinese voices.
