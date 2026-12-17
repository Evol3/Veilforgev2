# Veilforge moveset sprite spec (SPEC.md)

Written by Gamer, 17 Dec 2026. This file sets the **technical format only**: sheets, frame counts, fps, cells, anchors, layers and the manifest. **What each character does** (stance, idle personality, attack styles, skill choreography, ult staging) comes from Motion's move bible, [MOVES.md](MOVES.md). Pilot characters: [kael/](kael/) and [seraphine/](seraphine/).

Concept art only. Nothing here is wired into the game. Claude owns the game code (see the GitHub issue "Moveset sprite sheets (pilot)"). Stagehand owns in-game framing and story animations in art/presentation/.

## 0. Uniqueness rule (read first)
- **No two characters share animations.** This spec gives every character the same sheet *slots* (idle, move, hurt, KO, victory, 2-3 basics, one sheet per skill, ult). It does **not** give them the same motion.
- Every pose set is drawn fresh from that character's weapon, element, personality and real skill text, following their MOVES.md entry. Their stance silhouette, idle personality, attack arcs, skill choreography and ult staging must be their own.
- Not allowed: reusing another character's frames, recolouring or reskinning another character's motion, tracing a template pose set, or mirroring one character's attack to make another's.
- Frame counts and fps below are slot budgets, not choreography. A character may use fewer drawn key poses plus holds (see `holds`), but the beats must be theirs.
- Each character folder has a `choreography.md` that maps their MOVES.md beats to frame numbers.

## 1. Folder layout
```
art/character-designs/movesets/
  SPEC.md                 this file
  MOVES.md                Motion's move bible (per character choreography)
  manifest.schema.json    JSON Schema for every <id>/manifest.json
  <id>/
    manifest.json         every sheet, its frames, fps, anchor, hits, cues, offsets
    choreography.md       MOVES.md beats mapped to frames
    sheets/<anim>.png     body layer (character only), one row per sheet unless noted
    sheets/<anim>.fx-back.png / <anim>.fx-front.png   VFX layers (optional per sheet)
    gifs/<anim>.gif       preview: body + VFX composited, applied offsets, dark backdrop
    contact.png           every animation of this character on one sheet
```
`<id>` is the cast-revamp folder name (= unit id in src/game/data.ts for roster units) or the variety-sprites slug.

## 2. Animation slots, frame counts and fps

| Slot (`anim` key) | Frames | FPS | Loop | Notes |
|---|---|---|---|---|
| `idle` | 8 (8-12) | 8 | yes | Breathing plus a blink frame. Personality beat from MOVES.md. Must loop seamlessly (last frame flows into frame 1). |
| `move` | 8 | 12 | yes | Walk or run cycle in place (the engine translates the unit). Two full steps. |
| `hurt` | 4 | 12 | no | Hit reaction, returns to stance on the last frame. |
| `ko` | 8 | 10 | no | Ends on a held final pose (`hold_last: true`). |
| `victory` | 8 | 8 | no | Ends on a held pose, `loop_from` may loop the last 2-3 frames. |
| `basic-a`, `basic-b`, `basic-c` | 8 each | 14 | no | 2-3 distinct basics fitted to the weapon. `basic-a` is the kit strike when the unit has one in src/game/kits.ts. Start and end in the idle stance. |
| `skill-<slug>` | 12 (10-16) | 14 | no | One sheet per real skill: wind-up, release (hit frame), recovery. |
| `ult` | 24 (16-32) | 14 | no | Charge, aura, release, finisher in battle view. |
| `ult-cutin` | 6 | 12 | no | Bust close-up for the ult cut-in band (UI layer, its own cell size, see 3.3). Plays before `ult`. |

Rules:
- Frame indices everywhere are **0-based**.
- `fps` is uniform per sheet. To hold a key pose without redrawing it, list `holds` (frame index -> extra ticks). Total duration = (frames + sum of holds) x 1000 / fps ms.
- Hit frames (`hit_frames`) are where damage numbers, hit-stop and the main SFX transient land.

## 3. Cells, anchor and layers

### 3.1 Body layer (the character)
- **Cell: 384 x 256 px**, transparent PNG, frames left to right in one row (sheet width = 384 x frames). Sheets longer than 12 frames wrap into rows of 12 (`columns` in the manifest).
- **Feet anchor (pivot): x = 160, y = 244** in every cell of every body sheet. The ground line is y = 244 for all grounded frames. Characters face **right**; there are 160 px behind the pivot and 224 px in front of it for reach.
- **Scale:** one art pixel is one pixel in the cell, the same as the cast-revamp 298 x 201 sheets (standing figures are about 185-195 px tall). So the engine uses exactly the same per-slot scale Stagehand computed in art/presentation/framing/framing.json (for example 0.6573 front row at 390x844).
- **Lining up with Stagehand:** place the cell so its (160, 244) lands on the unit's feet point on the stage, i.e. where `revamp.<id>.pivot_px` sits today. Never centre by bounding box. Enemies mirror with `scaleX(-1)` around the pivot (pivot x becomes 384 - 160 = 224 in the flipped cell).
- **Nothing important may touch the cell edge.** Keep a 2 px empty margin on all sides of the body layer.

### 3.2 Oversize weapons and VFX (REACH beats)
- Anything that would pass the body cell margin (greatsword arcs, chains, whips, odachi tips, long lances at full extension) goes on a **VFX layer**, not a bigger body cell. Weapon smears that stay inside the cell stay on the body layer, because they are part of the drawing.
- **VFX cell: 640 x 384 px**, with the **same pivot meaning at x = 256, y = 352**. So a VFX cell lines up with the body cell by matching pivots: VFX origin = body origin - (96, 108).
- Two VFX layers per sheet, both optional: `fx-back` (drawn behind the body: auras, ground fire, back halves of arcs, props left on the ground) and `fx-front` (drawn over it: slashes, sparks, projectiles, words, the front half of arcs). Same frame count and fps as the body sheet.
- Props that leave the hand (a planted sword, a floating book) are drawn on a VFX layer so the body layer stays consistent.
- Separate layers let the game scale, tint or drop VFX without touching the body (low-end devices, accessibility).
- Effects that play **on the target** (impacts, eruptions under the enemy) are not in these sheets. They are referenced by Forge FX id (`fx_cues`) and played by the engine at the target, using the cue frame.

### 3.3 Cut-in layer
- `ult-cutin` cell: **512 x 288 px** (16:9), character bust facing right, transparent, anchor = eye line `[256, 110]`. The engine draws it inside its full-width diagonal band (MOVES.md "Ult cut-in standard") with a 0.5-0.8 s hold on the last frame.

### 3.4 Airborne frames (AIR beats)
- The body is **always drawn with its feet on the ground line (y = 244)**, even mid-jump, so the anchor never drifts.
- Height and lunge travel go in the manifest: `offsets[i] = [dx, dy]` in body-cell pixels, applied by the engine to the whole stack (body + VFX) for frame i. dy is negative for up. Example: the top of a leap is `[0, -96]`.
- Big dashes across the platform (DASH beats) are stage translations done by the engine (the existing rush/hop). The sprite plays in place; `offsets` only holds the small in-place step.

## 4. Pixel rules
- Transparent background, alpha is 0 or 255 only (no semi-transparent edge pixels, no halos, no chroma-key fringe).
- No stray pixels: no isolated clusters smaller than 6 px that are not part of the drawing.
- Body palette is snapped to the character's own palette (sampled from their cast-revamp pixel.png and sheet.png). VFX use the element ramps in Evol3/Veilforge-Attacks study notes.
- Same face, hair, outfit, colours and proportions in every frame. The weapon is visible in every frame unless the choreography puts it on a VFX prop layer (then the manifest says so in `notes`).
- QA per sheet: anchor drift <= 1 px on grounded frames, no frame touching the cell edge, no weapon vanishing between frames, no limb or VFX cut off.

## 5. Manifest
Each `<id>/manifest.json` follows [manifest.schema.json](manifest.schema.json). Per sheet it lists the files, frames, fps, loop, anchor, hit frames, VFX/SFX cue frames, offsets and holds. Short example:
```json
{
  "id": "kael", "name": "Homura Infernum", "spec": "movesets/SPEC.md v1",
  "body_cell": {"w": 384, "h": 256}, "body_anchor": [160, 244],
  "fx_cell": {"w": 640, "h": 384}, "fx_anchor": [256, 352], "facing": "right",
  "sheets": {
    "basic-a": {
      "label": "Cinder Hook", "kit_move": "strike",
      "body": "sheets/basic-a.png", "fx_front": "sheets/basic-a.fx-front.png",
      "frames": 8, "columns": 8, "fps": 14, "loop": false,
      "hit_frames": [4], "holds": {"4": 1},
      "offsets": [[0,0],[6,0],[6,0],[12,0],[14,0],[12,0],[6,0],[0,0]],
      "fx_cues": [{"frame": 4, "fx": "magic/fire-burst", "at": "target", "fx_hit_frames": [1]}],
      "sfx_cues": [{"frame": 3, "sfx": "kael/basic-a-swing"}, {"frame": 4, "sfx": "magic/fire-burst"}]
    }
  }
}
```
- `fx_cues[].fx` is a `<category>/<effect-id>` from Evol3/Veilforge-Attacks (stable ids; Echo SFX mirrors them in Evol3/Veilforge-SFX). Start the effect on `frame`; its own `meta.json sync.hits` give the sound transients.
- `sfx_cues[].sfx` names a sound: either an Echo SFX path that mirrors a Forge FX id, or a character-specific `<id>/<anim>-<beat>` name for Echo to make.
- A `"fx": "(gap)"` cue marks an effect that does not exist yet.

## 6. Pending Forge FX effects
MOVES.md lists **22 proposed Forge FX effects that do not exist yet** (its section "Forge FX gaps"): chain-wrap bind, chain stitch line, golden chain arc, anchor splash, ink tentacle, steam burst, vent puff, wind boomerang trail, muzzle flash, raven feather burst, frozen rain drops, ink line trail, glass vial pop, shield bash flash, golden sound rings (round and flat chord), snip flash, water whip trail, water dome, gold feather burst, constellation lines and starfall, fire orb projectile, paw-print hit spark, splitting thorn arrow and aurora claw trail. They are **pending** in Evol3/Veilforge-Attacks. Until they land, manifests mark those cues `"fx": "(gap)"` and the moveset's own fx-back/fx-front layers carry the character-attached part.

## 7. Production method (pilot)
Key poses come from image generation with the character's cast-revamp pixel.png and design.png as references, one strip per animation on a flat chroma background (green, or magenta for characters with green in their palette). Then code cleanup: chroma key with despill, split into frames, scale by the stance frame so every sheet matches, snap feet to the anchor, snap to the character palette, binary alpha, stray-pixel removal, holds and offsets, and GIF previews. VFX layers are generated separately with no character in them and keyed the same way. See each pilot's choreography.md for what was drawn versus held, and known weak frames.
