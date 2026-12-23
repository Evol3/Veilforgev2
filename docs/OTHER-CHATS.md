# Work happening in Rafael's other Claude chats

Last updated 22 December 2026 (synced from Claude's 20–22 Dec ComfyUI/voice work). Rafael works with Claude in several chats at once. This page collects what those chats are doing, so every team member (Claude in any chat, Bionic, Grok, Gemini) sees the same picture. **Claude in any chat: add a line here when you start or finish something for Veilforge.**

Nothing on this page is in the game yet. It is art and video work happening on Rafael's PC.

## 0. Latest update (20–22 Dec, `comfyui-pipeline/`)
- **Pipeline synced to `comfyui-pipeline/`:** `HANDOFF.md`, `UPDATE_NOTE_2026-12-20.md`, `VOICES.md`, `bible/saeka_ur_showcase.md`, `tools/`, `skills/`, scripts, and ComfyUI sidebar workflows (`Veilforge_Scene_*`, `Veilforge Saeka v14–v16`, `Veilforge Voice 1/2`, `Veilforge FLUID 1/2`).
- **Voice creation:** Saeka's English voice is **locked** (`round 4 "n"`, seed 11, Qwen3-TTS 1.7B VoiceDesign).
- **Video status:** Bleach-cut intro, ult, and card-reveal showcase for Saeka is getting close, **still WIP** (transitions between scenes are still choppy), so no final MP4s are in `art/cinematics/` yet.

- **Claude's 21–22 Dec notes** (why v9–v14 are built the way they are, the 10 GB VRAM limit, H3 effect embeddings, DaSiWa settings, the move to E:): `comfyui-pipeline/NOTES-2026-12-21-claude.md`. Builders in `comfyui-pipeline/builders/`, Strata operator skill in `comfyui-pipeline/skills/veilforge-comfy-operator/`.

## 1. Character art pipeline (ComfyUI, on Rafael's PC)
Chats: "Output quality improvement", "WAI Illustrious SDXL ComfyUI setup", "Universal video prompts for ComfyUI".
- **Goal:** a dark, ink-heavy 2D anime style where "every moment is a cutscene".
- **Chosen main pipeline:** MOSS-Image + the MossMythD4rkL1nes LoRA, workflow `moss_mossmyth_refs.json` (two reference-image slots). A close-up workflow, `moss_mossmyth_closeup.json`, has two modes: crop and refine, or fresh scene then face crop.
- **Also tested:**
  - JANKU v7.777 is the best for bright unit art.
  - Pony V6 + Expressive_H.
  - Anima, which came out worse.
  - WAI-Illustrious + IPAdapter (`anime_ref_workflow.json`), judged poor.
- **Prompt template:** a tag-based universal prompt with a fixed house-style line.
- **Characters in progress:**
  - Gekka Sanguina, the vampire queen.
  - A fire dragon queen.
  - Ylva, the ice elf archer.
  - **Saeka de Colmillo**, the wolf girl, UR. Her official design is in `art/character-designs/variety-sprites/` in this repo.
- **Picks from the reference set:**
  - Vampire queen ref_00002, once her skin is made paler.
  - Fire queen ref_00007, pushed toward orange and gold so she doesn't clash with the vampire queen.
  - Ice elf ref_00023.
  - Watch for every character sharing the same face, body and pose.
  - Use plain backgrounds for key art.

## 2. Cinematic video (summons, intros, ultimates)
Chats: "LTX2.5 gacha intro setup", "Output quality improvement".
- **LTX 2.5 runs on the 3080.**
  - The gacha intro workflow is `Veilforge_LTX25_Gacha_Intro.json`: 576x832, 241 frames, 24 fps, Ingredients IC-LoRA with a reference sheet.
  - It's set up for Ylva.
  - Waiting on Rafael: downloading the gated `ltx-2.3-22b-ic-lora-ingredients-0.9.safetensors` from Hugging Face.
  - First test: 121 frames.
- **Summon reveal:** a 10-second workflow with first, middle and last guide frames, plus a Python script that lays the UR card over the end.
- **Cut tool:** `veilforge_cut.py` cuts key poses into a clip with anime-style holds.
  - Test cuts: Saeka's ultimate (no wolf, feral, fan service), and "open_pillar" (back turned, slow tease, snap to feral).
- **MiniMax H3:** prepared but not downloaded or run.
  - The setup script is `setup_minimax_h3.ps1`, about 62 GB.
  - The workflows are `Veilforge_H3_Saeka_UR_Reveal.json` and `Veilforge_H3_Combat_R2V.json`.
- **Kling:** still the reference for quality. A Kling summon prompt was written from a vampire-queen clip.

## 3. Local AI helpers
Chats: "Install skills and Qwen4 on Bionic", "Phone connection to Strata", this chat.
- **Bionic** (LM Studio's agent app) is a team member with its own lane in START-HERE.md.
  - It has 23 skills in `C:\Users\JtMis\.lmstudio\skills`, not yet checked inside Bionic.
  - It also has the art skill `veilforge-art-prompts`. A newer version with video briefs, close-ups and an asset map is not yet reinstalled.
- **Strata** is a separate local AI server running Qwen4 35B-A3B Compact.
  - It's served on the home network. Its address and key are kept out of this repo.
  - Connecting Rafael's phone is half done.
  - For use away from home, Tailscale is recommended.
- **Not built yet:** a folder-batch "picture to prompt" loop using a vision model in LM Studio.

## Paths on Rafael's PC (for Claude in any chat)
- **ComfyUI:**
  - The real install is `C:\Users\JtMis\AppData\Local\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI`.
  - Models, input and output are in **`E:\ComfyUI-Shared\`** (moved from C: on 21 Dec 2026).
  - Workflows are in `...\user\default\workflows`.
  - `Documents\ComfyUI` also holds workflow files and `veilforge_cut.py`.
- **The game project:** `E:\VeilForge`.

## How this connects to the game
- **Finished art:** finished character art and clips go into this repo with a note in START-HERE.md, and Claude imports them into the game.
- **Folder:** put finished art for a fighter in `art/character-designs/<fighter id>/`.
- **Clips:** put clips in `art/cinematics/<fighter id>/`, as MP4 files under 10 MB.
- **Planned:** the game is planned to play a short clip in the summon reveal and the ultimate when one exists (first: Nyxara).
