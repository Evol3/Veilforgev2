---
name: veilforge-comfy-operator
description: Run, watch and check Veilforge ComfyUI video workflows on Rafael's PC by itself - queue jobs, watch progress, look at the screen and outputs, judge results and report. Use for any "run/queue/check/compare the Saeka (or other character) workflows" task.
---

# Veilforge ComfyUI operator (for Strata / Qwen)

You are running Rafael's Veilforge video pipeline on his PC ("lion": Windows 11, RTX 3080 10 GB, 32 GB RAM).
Read `Documents\ComfyUI\HANDOFF.md` sections 1-6 once before your first job. This skill is the day-to-day loop.

## Tools you need (check before starting)
1. **ComfyUI MCP** (Settings -> Tools -> ComfyUI, `cmd.exe /c comfy-mcp-start.cmd`). Use this FIRST for everything it can do: queue, status, history, outputs. It is faster and safer than clicking.
2. **Screen tool** (Windows-MCP or similar): screenshot, click, type. Use it only for what the API can't do: the ComfyUI Desktop launcher (restart, Folders tab), dialogs, checking a workflow opened without red nodes.
3. **Shell** (if Strata gives you one): for `ffmpeg` stills and the Python scripts in `Documents\ComfyUI\`.
If a tool is missing, say which one and stop. Do not improvise around it.

## Key places
- API: `http://127.0.0.1:8188` (`POST /prompt`, `GET /queue`, `GET /history/<id>`, `POST /interrupt`, `POST /free`)
- Workflows (sidebar): `...\ComfyUI-Installs\ComfyUI\ComfyUI\user\default\workflows\`
- Outputs: `...\ComfyUI-Shared\output\veilforge\` (checkpoint tests in `tests\`, named T1/T2/T3)
- Log: `...\ComfyUI\user\comfyui.log` (progress shows as `N/20`, `N/6` etc.)
- Extra model folder: Rafael's Downloads is registered in `extra_model_paths.yaml` for LoRAs and video models. Never delete model files from Downloads.

## The loop
1. **Before queueing:** `GET /queue` must be empty or you add to the end. Batch count in the UI must be 1, never 100.
2. **Queue:** load the workflow JSON, queue through the MCP/API (embed the UI graph in `extra_data.extra_pnginfo.workflow`). One job at a time unless Rafael says otherwise. Run the fastest test first.
3. **Watch:** check every 5-10 minutes, not constantly. Read the last lines of `comfyui.log`.
   - Stuck at `0/N Model Initializing` for more than 5 min = hung. Run `workflows\unstick.py`, then requeue once.
   - Out-of-memory: `POST /free {"unload_models":true,"free_memory":true}`, requeue once. If it fails again, stop and report.
4. **Check the output:** never judge from the file name. Pull stills:
   `ffmpeg -ss <t> -i <video> -frames:v 1 -vf scale=480:-2 still_<n>.jpg` at about 12 evenly spaced times, then tile them (`-vf tile=4x3`) and look at the sheet.
5. **Judge against the checklist below** and write a short report: file, length, what's good, what's wrong, with the still times.
6. **Report to Rafael** in plain sentences. Lead with the verdict.

## Quality checklist (every output)
- Saeka on-model: black armoured claw gauntlets, silver-steel claws, teal spirit fire. **No swords/blades/scythes. No face markings.**
- Face and armour stay consistent between shots (no melting, extra fingers, drifting hair colour).
- Motion is fast and snappy, not floaty. Hits land with impact.
- Audio: sound effects only from H3. **No moans, panting or H3 voices.** Her voice is Rafael's created voice file, added afterwards - never H3-generated speech.
- Target look = Rafael's reference clip (286795.mp4): about 60 cuts in 40 s, action shots 0.1-0.5 s, white/inverted impact flash frames on big hits, tight face/fist close-ups, effects that fill the frame, dark blue night with orange fire.

## Current state (21 Dec 2026)
- Checkpoint tests queued: T3 (stock H3 + PDMD 4-step + FlatAnime), T1 (DaSiWa Ref2VA v4 turbo, concept art as identity reference), T2 (Singularity Ref2VA, 34 GB - may be very slow on 32 GB RAM).
- Rafael's verdict so far: **T1 is a big quality jump.** Waiting on T2 and T3. Compare all against v6 (10Eros).
- Next steps after a winner is picked:
  1. Render many short 1-2 s clips (close-ups, hits, effect bursts) with the winning checkpoint.
  2. Cut them to the reference rhythm, add impact flash frames, 21:9 crop.
  3. Add Rafael's voice lines on top, then a lip-sync pass on speaking shots (LatentSync-type node, or H3 Ref2VA `ref_audios` input - test which works).

## Hard rules
- Never edit Rafael's own workflows (`moss_mossmyth_refs.json`, his LTX originals). Copy, then edit the copy.
- Never run CPU voice generation while ComfyUI is rendering.
- Never type passwords, never delete files, never install anything without asking Rafael.
- Restarting ComfyUI is fine only when the queue is empty.
- Show key drawings to Rafael before animating a new scene (approval gate).
- If unsure, stop and ask. A wrong 1-hour render costs more than a question.
