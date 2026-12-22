---
name: veilforge-scenes
description: Plan, write and run Veilforge animated scenes (banner intros, cinematic shorts, gameplay ults) with the local scene runner: MOSS key drawings, H3 inbetweens, stitched clips. Use for any Veilforge cutscene, ult or character reveal task.
---

# Veilforge scenes: key drawings -> inbetweens -> stitched clip

Everything runs on Rafael's PC through ComfyUI (must be open). The runner is
`Documents\ComfyUI\veilforge_local\veilforge_run.py`. Run it from that folder in the ComfyUI terminal (it has the right Python).

## The method (why it works)
- **Keys are drawn, not improvised.** MOSS + the MossMyth LoRA draws each important pose as a full illustration. That's where the art quality comes from.
- **H3 only fills the gap** between two keys (first frame + last frame), in short segments of 0.9-1.6 s, so it can't drift.
- **Holds make it feel like anime.** Each key stays on screen a few extra frames at full drawing quality, so the motion snaps between them.
- **One camera per scene.** All keys of a scene share the same camera line and seed, so background, moon and framing match. A new camera angle is a new scene (a cut).

## Files
- `characters/<name>.json`: tags (look), style, negative prompt, ref_image, H3 style/character text, voice_dir and voice line files. Change the look here, never in scenes.
- `scenes/<scene>.json`:
  - `character`: which character file.
  - `camera`: one line, identical for every key: shot size, angle, location, lighting, "camera locked off".
  - `keys`: one pose per entry. Describe body, hands/claws, face expression, effects. 3-6 keys per scene.
  - `segs`: one entry per gap between keys: `[seconds, "what happens"]`. 0.9 s for fast moves, 1.6 s for slow acting. Describe motion only.
  - `holds`: one number per key = extra frames that key stays on screen (0 = pass through, 2-4 = hit, 8-14 = a beat to read, 12+ = end pose).
  - `voice`: `[[file, start_seconds, gain]]`, file from the character's voice_dir. The bed is ducked automatically while she speaks.

## Commands
```
python veilforge_run.py new   <scene> <character>   starter scene file
python veilforge_run.py keys  <scene>               3 versions of every key + scenes/<scene>/contact.png   (~25 s per image)
python veilforge_run.py pick  <scene> 7101          same seed for all keys (usually the most consistent) ...
python veilforge_run.py pick  <scene> 7101 7101 7202 7101   ... or one seed per key
python veilforge_run.py segs  <scene>               inbetweens + stitch -> scenes/<scene>/<scene>_final.mp4   (~8-12 min per segment)
python veilforge_run.py stitch <scene>              re-stitch after changing holds or voice
python veilforge_run.py all   <scene> [seed]        unattended: keys -> pick one seed -> segs -> stitch
```

## Picking keys (look at contact.png)
Pick the row set where: the same camera side, moon and background appear in every key; the face is on-model (eyes, fangs, hair streaks); hands and claws are clean; **no tongue, no face markings**; each pose reads instantly at phone size. If one key fails in every column, rewrite that pose line and run `keys` again.

## Rules for good scenes
- **Ult template (Wuthering Waves benchmark), 5-10 s by rarity (R 5, SR 6, SSR 7, UR 8-9, LR 10):** cut-in close-up (eyes/face, ~1 s) -> wind-up pose (~1 s) -> 3-5 strikes, each a different move from a different angle (~3-5 s) -> finisher with freeze and flash (~1 s) -> end pose hold (~1 s). Usually 2-3 scenes cut together.
- **Never repeat a beat.** The signature move (Saeka: the giant X claw-mark scratch) belongs only to the ult.
- **Contrast makes it cinema:** slow tease then sudden snap; stillness then explosion.
- **Every hit moves the world:** element FX, debris, spray, light. Write it into the key and the segment text.
- **Fan service lives in poses, bounce and the smirk.** No tongue, no lip licking.
- Saeka: her only weapons are her black armoured claw gauntlets (every finger armoured, silver-steel claws) wreathed in teal spirit fire, as in `saeka_concept_design.png`. Her attacks leave **five-line claw-mark scratches** (the X = two giant crossed scratches). Never write "giant aura claws" or "claws extending": MOSS draws those as swords. Always add `sword, katana, blade, scythe, held weapon, energy blade` to the negative. Voice: see VOICES.md.
- Banner intro template: master art push-in -> approach with signature silhouette -> face beat -> signature move -> hero pose hold (card overlay). See `character_reveal_template.md`.
- The game is always landscape (16:9). Make portrait (9:16) versions only for banners and socials.

## Checking a result
Watch `<scene>_final.mp4` at full speed, then frame by frame around each key:
1. Does every key land cleanly (no morph or flash at the joins)? If a join pops, lower that key's hold or re-pick a closer key.
2. Is the motion between keys strong and readable, not floaty? If floaty, shorten the segment (1.6 -> 0.9 s) or add a key in the middle.
3. Face stable, on-model, no tongue or markings?
4. Audio: one voice only, lines on the right beats.
Report honestly what works and what doesn't, with timestamps.

## Known limits
- H3 segments are short by design. Long moves = more keys, not longer segments.
- The batch-count box in the ComfyUI UI can be stuck at 100: always queue through the runner, not the Run button.
- During H3 renders only ~1.7 GB RAM is free: don't run other heavy apps.

- For multi-shot sequences (establishing → acting → close-up → ult → card), plan with the **veilforge-director** skill first: it keeps location, framing and design consistent across shots.
