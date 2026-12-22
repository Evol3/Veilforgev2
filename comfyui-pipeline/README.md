# Veilforge local scene runner

One command per scene, everything on your PC. ComfyUI must be open.

## First run
1. Open ComfyUI. Open its Terminal tab.
2. `cd C:\Users\JtMis\Documents\ComfyUI\veilforge_local`
3. `python veilforge_run.py keys saeka_open_pillar`, then open `scenes\saeka_open_pillar\contact.png`.
4. `python veilforge_run.py pick saeka_open_pillar 7101` (or one seed per key).
5. `python veilforge_run.py segs saeka_open_pillar`, then watch `scenes\saeka_open_pillar\saeka_open_pillar_final.mp4`.

Or all in one go, unattended: `python veilforge_run.py all saeka_open_pillar`

## New scene
`python veilforge_run.py new sanguina_wings sanguina`, then fill in `scenes\sanguina_wings.json` (the notes field explains each part).

## Where things are
- `characters\` look, style and voice for each character (saeka, sanguina)
- `scenes\` one file per scene, plus a folder per scene with keys, contact sheet, segments and the final clip
- `skills\veilforge-scenes\SKILL.md` the guide for your local agent (Bionic): load it as a skill, or paste it into LM Studio's system prompt

The first stitch installs a small ffmpeg helper (imageio-ffmpeg) into ComfyUI's Python automatically.
