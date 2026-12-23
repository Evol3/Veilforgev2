# Claude's video pipeline notes, 21 to 22 December 2026

From the Claude chat "Saeka video quality" (workflows v9 to v14). Later templates v17 to v22 in `workflows-sidebar/` build on this. Read this page for the reasons behind the settings.

## Rafael's direction (fixed)
- **Target:** the 40-second reference fight clip (286795.mp4). It has about 60 cuts in 40 s, action shots of 0.1 to 0.5 s, white or inverted impact frames, tight face close-ups, effects that fill the frame, a dark blue night with orange fire, and clean 2D cel shading.
- **Voice:** always his locked cloned voice (Qwen3-TTS), never speech that H3 generates. H3 audio is for sound effects only.
- **Deliver ComfyUI workflows.** He doesn't want recuts done outside ComfyUI. He rejected an ffmpeg recut.
- **The limit is the workflow, not the PC.** The goal is fluid, impactful, clean motion, with transitions that don't look pasted together.

## Test review (T1 to T3, 21 Dec)
- **T1, DaSiWa Ref2VA v4 turbo:** the most motion and the best face. It was a big quality jump, per Rafael. The concept-sheet identity reference made her costume drift between 3 and 4.5 s, so use her MossMyth key art as the identity reference instead.
- **T2:** the best claw effects, but it loses her in wide shots, and it's the slowest.
- **T3:** the most on-model, but stiff.
- Side-by-side sheets are in `reviews/`.

## What each version added (builders in `builders/`, JSON in `workflows-sidebar/`)
- **v9:** 16 short shots, with cuts, impact flashes (ImageInvert plus AdjustContrast), 21:9 crop, a name card, and the MossMyth identity references.
- **v10:** 3 sequences, each **one generation with several cuts**, written in H3's official multi-shot format (`[Shot N] At mm:ss.mmm, the camera cuts to…`).
  - Each sequence continues from the last 5 frames of the one before.
  - Key art is pinned at frames with MiniMaxH3AddGuide `frame_idx`.
  - Voice lines are pinned with AddGuide audio, so the lips follow his voice.
- **v11:** DaSiWa's official settings, from GitHub `darksidewalker/dasiwa-comfyui-workflows`.
  - Turbo: euler, 8 steps, shift 7 for video and 5 for audio.
  - Normal model: res_multistep, 25 steps, shift 11 and 4.
  - Each voice line is also fed as `ref_audio` with "Audio 1 fully_copy".
- **v12:** RIFE x2 to 48 fps (rife_v4.26), plus 2x-AnimeSharpV4_RCAN.
- **v13:** H3 effect embeddings. They are pre-encoded prompt tensors in `models/embeddings`, and the only way to use one is to write `embedding:minimaxh3_<name>` mid-sentence in the prompt.
  - At the very start of a prompt it fails silently.
  - There's no strength setting, and stacking several isn't reliable.
  - v13 used `spiral_ascent` for her launch and `art_is_explosion` for the X-ult burst.
  - Nobody has confirmed they work with Ref2VA.
- **v14 (written but not tested):** generates at **960x544**, then AnimeSharp 2x, then scales to 1344x768.
  - **Why:** v13 sat at step 1 of 8 for over an hour.

## Hard limits found on this PC (RTX 3080 10 GB, 32 GB RAM)
- **VRAM:** 175-frame sequences at 1344x768 overflow 10 GB, and H3 then crawls through shared memory.
  - Clips that worked were 39 to 90 frames at 1344x768.
  - Keep frames × width × height at or under about 90 × 1344 × 768 per generation.
  - Otherwise, generate smaller and upscale.
- **RAM:** images in ComfyUI are float32. A full-clip 2x upscale, or RIFE at 1080p, needs about 18 GB, and that doesn't fit alongside the 20 GB model cache. Upscale per sequence instead.
- **While rendering:** RAM is nearly full, so close Opera and Discord.

## Paths after the 21 Dec move
- **Models, input and output** are now in **`E:\ComfyUI-Shared\`**. The copies were hash-checked, and the old C: copies were deleted.
  - Comfy Desktop's `settings.json` (`C:\Users\JtMis\AppData\Roaming\Comfy Desktop\`) points there.
  - A backup of the old settings is `settings.json.before-E-move-20261221`.
- **The install stays on C:.**
- **Model names are unchanged,** so workflows didn't need edits.
- **New models installed 21 Dec:**
  - `dasiwa_minimax_h3_ref2va_v5xs_pruned_graviton_int8_row-wise_convrot_runtime_mixed.safetensors`
  - `minimax_h3_video_vae_fp16.safetensors`
  - `rife_v4.26.safetensors` in `frame_interpolation`
  - `2x-AnimeSharpV4_RCAN.safetensors` in `upscale_models`
- **Downloads is still listed as a model path** in `extra_model_paths.yaml`, which clutters the model lists. It's not changed yet.

## Local AI
- **Strata (Qwen4) operator skill:** `skills/veilforge-comfy-operator/SKILL.md`.
  - It lets a local model run and watch ComfyUI workflows.
  - It needs a screen MCP, such as Windows-MCP, and a vision model.
  - It's not installed yet.

## Not done or open
- **v14:** not rendered.
- **Temporal upscale:** Rafael's "MinimaxH3 Simple Temporal Upscale.json" needs KJNodes, VideoHelperSuite and audio-separation-nodes, which aren't installed.
- **Lip sync:** there are no local lip-sync nodes. Native H3 audio pinning is what's used now.
