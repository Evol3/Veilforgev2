# Veilforge moveset sprite spec (SPEC.md)

Written by Gamer, 17 Dec 2026 (v3: 2x cells, 5-row game sheet for veilforge-game, kit/element sources). This file sets the **technical format only**: sheets, frame counts, fps, cells, anchors, layers and the manifest. **What each character does** (stance, idle personality, attack styles, skill choreography, ult staging) comes from Motion's move bible, [MOVES.md](MOVES.md). Pilot characters: [kael/](kael/) and [seraphine/](seraphine/).

**The live game is `veilforge-game/`** (see START-HERE.md). The top-level `src/`, `server/`, `public/` and `migrations/` are the old prototype: do not take names or formats from them. Sources, as Raf decided:
- **Movement and effects follow the fighter's live veilforge-game kit**: skills from `veilforge-game/src/core/kits.js` (`s` = skills, `u` = ult), ult name from `veilforge-game/src/core/data.js`. A skill that heals, silences or hits all enemies is staged that way, and its VFX are styled for what it does (for example Raika's and Ruri's effects are restyled to match their kits).
- **Element and colours come from Kasting's casting tracker** (docs/casting/roster-tracker.md), not from the element in the game data. VFX ramps use the tracker element (Kael: flame; Seraphine: bloom).
- **Weapons follow the casting/revamp design** (Gin keeps her cleaver, Sumire keeps her scythe).
- Kasting's names in docs/casting/ win when a fighter is renamed. Nothing here is wired in yet: Claude owns `veilforge-game/` and imports these sheets (GitHub issue "Moveset sprite sheets (pilot)"). Stagehand owns framing and story animations in art/presentation/.

## 0. Uniqueness rule (read first)
- **No two characters share animations.** This spec gives every character the same sheet *slots* (idle, move, hurt, KO, victory, 2-3 basics, one sheet per skill, ult). It does **not** give them the same motion.
- Every pose set is drawn fresh from that character's weapon, element, personality and real skill text, following their MOVES.md entry. Their stance silhouette, idle personality, attack arcs, skill choreography and ult staging must be their own.
- Not allowed: reusing another character's frames, recolouring or reskinning another character's motion, tracing a template pose set, or mirroring one character's attack to make another's.
- Frame counts and fps below are slot budgets, not choreography. A character may use fewer drawn key poses plus holds (see `holds`), but the beats must be theirs.
- Each character folder has a `choreography.md` that maps their MOVES.md beats to frame numbers. MOVES.md follows veilforge-game's skill and ult names (since commit 7ff25f7), so sheet slugs come straight from it.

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
| `basic-a`, `basic-b`, `basic-c` | 8 each | 14 | no | 2-3 distinct basics fitted to the weapon (MOVES.md "Basics"). `basic-a` is the one the game plays as its plain attack. Start and end in the idle stance. |
| `skill-<slug>` | 12 (10-16) | 14 | no | One sheet per real skill, i.e. per entry of the fighter's `s` array in veilforge-game/src/core/kits.js, slug from its name (`Throne’s Decree` -> `skill-thrones-decree`). Wind-up, release (hit frame), recovery. |
| `ult` | 24 (16-32) | 14 | no | Charge, aura, release, finisher in battle view. |
| `ult-cutin` | 6 | 12 | no | Bust close-up for the ult cut-in band (UI layer, its own cell size, see 3.3). Plays before `ult`. |

Rules:
- Frame indices everywhere are **0-based**.
- `fps` is uniform per sheet. To hold a key pose without redrawing it, list `holds` (frame index -> extra ticks). Total duration = (frames + sum of holds) x 1000 / fps ms.
- Hit frames (`hit_frames`) are where damage numbers, hit-stop and the main SFX transient land.

## 3. Cells, anchor and layers

### 3.1 Body layer (the character)
- **Cell: 768 x 512 px**, transparent PNG, frames left to right in one row (sheet width = 768 x frames). Sheets longer than 12 frames wrap into rows of 12 (`columns` in the manifest).
- **Feet anchor (pivot): x = 320, y = 488** in every cell of every body sheet. The ground line is y = 488 for all grounded frames. Characters face **right**; there are 320 px behind the pivot and 448 px in front of it for reach.
- **Scale: twice the cast-revamp sheets**, as veilforge-game/docs/ART-REQUESTS.md asks ("Bigger cells... Twice that size"). A standing figure is about **340 px** from boots to crown (revamp: about 190 px in 298 x 201). The engine draws a moveset frame at half the per-slot scale it uses for the revamp sheets (Stagehand's art/presentation/framing/framing.json, for example 0.6573 front row at 390x844 becomes 0.3287), or simply fits the 340 px stance to the height it wants.
- **Lining up with Stagehand:** place the cell so its (320, 488) lands on the unit's feet point on the stage, i.e. where `revamp.<id>.pivot_px` (x2) sits today. Never centre by bounding box. Enemies mirror with `scaleX(-1)` around the pivot (pivot x becomes 768 - 320 = 448 in the flipped cell).
- **Nothing important may touch the cell edge.** Keep a 2 px empty margin on all sides of the body layer.

### 3.2 Oversize weapons and VFX (REACH beats)
- Anything that would pass the body cell margin (greatsword arcs, chains, whips, odachi tips, long lances at full extension) goes on a **VFX layer**, not a bigger body cell. Weapon smears that stay inside the cell stay on the body layer, because they are part of the drawing.
- **VFX cell: 1280 x 768 px**, with the **same pivot meaning at x = 512, y = 704**. So a VFX cell lines up with the body cell by matching pivots: VFX origin = body origin - (192, 216).
- Two VFX layers per sheet, both optional: `fx-back` (drawn behind the body: auras, ground fire, back halves of arcs, props left on the ground) and `fx-front` (drawn over it: slashes, sparks, projectiles, words, the front half of arcs). Same frame count and fps as the body sheet.
- Props that leave the hand (a planted sword, a floating book) are drawn on a VFX layer so the body layer stays consistent.
- Separate layers let the game scale, tint or drop VFX without touching the body (low-end devices, accessibility).
- Effects that play **on the target** (impacts, eruptions under the enemy) are not in these sheets. They are referenced by Forge FX id (`fx_cues`) and played by the engine at the target, using the cue frame.

### 3.3 Cut-in layer
- `ult-cutin` cell: **1024 x 576 px** (16:9), character bust facing right, transparent, anchor = eye line `[512, 220]`. The engine draws it inside its full-width diagonal band (MOVES.md "Ult cut-in standard") with a 0.5-0.8 s hold on the last frame.

### 3.4 Airborne frames (AIR beats)
- The body is **always drawn with its feet on the ground line (y = 488)**, even mid-jump, so the anchor never drifts.
- Height and lunge travel go in the manifest: `offsets[i] = [dx, dy]` in body-cell pixels, applied by the engine to the whole stack (body + VFX) for frame i. dy is negative for up. Example: the top of a leap is `[0, -190]`.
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
  "id": "kael", "name": "Homura Infernum", "spec": "movesets/SPEC.md v3",
  "body_cell": {"w": 768, "h": 512}, "body_anchor": [320, 488],
  "fx_cell": {"w": 1280, "h": 768}, "fx_anchor": [512, 704], "facing": "right",
  "sheets": {
    "skill-ember-fist": {
      "label": "Ember Fist", "kit_move": "s0",
      "body": "sheets/skill-ember-fist.png", "fx_front": "sheets/skill-ember-fist.fx-front.png",
      "frames": 8, "columns": 8, "fps": 14, "loop": false,
      "hit_frames": [4], "holds": {"4": 1},
      "offsets": [[0,0],[12,0],[12,0],[24,0],[28,0],[24,0],[12,0],[0,0]],
      "fx_cues": [{"frame": 4, "fx": "magic/fire-burst", "at": "target", "fx_hit_frames": [1]}],
      "sfx_cues": [{"frame": 3, "sfx": "kael/ember-fist-swing"}, {"frame": 4, "sfx": "magic/fire-burst"}]
    }
  }
}
```
- `kit_move` points into veilforge-game/src/core/kits.js: `basic` (plain attack), `s0`, `s1` (entries of `s`), `ult`, or `-` for idle, move, hurt, ko, victory.
- `game_export` (top level) lists which frames fill each row of the game sheet, see section 8.
- `fx_cues[].fx` is a `<category>/<effect-id>` from Evol3/Veilforge-Attacks (stable ids; Echo SFX mirrors them in Evol3/Veilforge-SFX). Start the effect on `frame`; its own `meta.json sync.hits` give the sound transients.
- `sfx_cues[].sfx` names a sound: either an Echo SFX path that mirrors a Forge FX id, or a character-specific `<id>/<anim>-<beat>` name for Echo to make.
- A `"fx": "(gap)"` cue marks an effect that does not exist yet.

## 6. Pending Forge FX effects
MOVES.md lists **22 proposed Forge FX effects that do not exist yet** (its section "Forge FX gaps"): chain-wrap bind, chain stitch line, golden chain arc, anchor splash, ink tentacle, steam burst, vent puff, wind boomerang trail, muzzle flash, raven feather burst, frozen rain drops, ink line trail, glass vial pop, shield bash flash, golden sound rings (round and flat chord), snip flash, water whip trail, water dome, gold feather burst, constellation lines and starfall, fire orb projectile, paw-print hit spark, splitting thorn arrow and aurora claw trail. They are **pending** in Evol3/Veilforge-Attacks. Until they land, manifests mark those cues `"fx": "(gap)"` and the moveset's own fx-back/fx-front layers carry the character-attached part.

## 7. Production method (pilot)
Key poses come from image generation with the character's cast-revamp pixel.png and design.png as references, one strip per animation on a flat chroma background (green, or magenta for characters with green in their palette). Then code cleanup: chroma key with despill, split into frames, scale by the stance frame so every sheet matches, snap feet to the anchor, snap to the character palette, binary alpha, stray-pixel removal, holds and offsets, and GIF previews. VFX layers are generated separately with no character in them and keyed the same way. See each pilot's choreography.md for what was drawn versus held, and known weak frames.

## 8. Export to veilforge-game (game sheet)
The game takes the cast-revamp style sheet (veilforge-game/docs/ART-REQUESTS.md section 1: "4 across and 4 down, see-through background, sheet.png plus frames/", twice the cell size, plus "one more row: casting x2 and ultimate x2"). So each moveset folder also exports:
- **`game-sheet.png`: 4 columns x 5 rows of 596 x 402 px cells** (2x the revamp 298 x 201), transparent, facing right.

| Row | Cells (4) | Revamp `frames/` names |
|---|---|---|
| 1 | idle x4 | idle-1..4 |
| 2 | walk x4 | walk-1..4 |
| 3 | attack: wind-up, strike, impact, recover | attack-1..4 |
| 4 | hurt, stagger, knees, defeated | hurt-1, hurt-2, defeat-1, defeat-2 |
| 5 | **casting x2, ultimate x2** (new row) | cast-1, cast-2, ult-1, ult-2 |

- **`game-frames/<name>.png`**: the same 20 cells as single files, with the names above.
- **Anchor**: feet at **y = 382** (5% of 402 above the bottom) and **x = Stagehand's `revamp.<id>.pivot_norm[0]` x 596** (Kael 272, Seraphine 320), the same in all 20 cells. `manifest.game_export.anchor` records it.
- **Whole weapon in frame, 5% margin**: one scale per fighter, the largest that keeps every exported frame (sword tips, staff nibs, raised arms) inside a 30 px (left and right) and 20 px (top and bottom) margin. The body is never cropped; nothing is cut from VFX layers.
- The cells are picked from the 768 x 512 moveset frames, not redrawn, so the game sheet never disagrees with the moveset. `game_export.rows` records the picks, for example `"attack": {"sheet": "basic-a", "frames": [1,3,4,7]}`.
- VFX layers and offsets are not baked in. The game keeps its own effects (Forge FX) and its own hop and rush; the full moveset sheets are there when the game wants more frames.
- If the veilforge-game loader changes its cell size, re-export from the moveset frames; nothing needs redrawing.
- Ready work is announced in the "Ready for the game" table in START-HERE.md.
