# art/presentation (Stagehand)

This folder holds character presentation work for Veilforge: framing, fixed asset copies, story animations and proof images. Stagehand made it. The `src/` integration belongs to Claude, through the GitHub issues linked at the bottom. Originals in `public/`, `art/spritesheets`, `art/cards` and `art/character-designs/` are **never edited**. Everything here is a copy or new data.

## What's here

| Folder | Contents |
|---|---|
| `audit/` | Phase 1 audit (AUDIT.md, findings F01–F14, screenshots, inventory.json). Unchanged. |
| `framing/` | `FRAMING_SPEC.md` (the rules), `framing.json` (numbers: screens, battle layouts at 390x844 / 360x640, z bands, per-character crops for the 19 live units, and a 44-character revamp block), `faces.json` (face boxes), `lineup-fix.css` (tested CSS proof of the lineup fix) |
| `animations/<id>/` | For **44 characters** (35 cast-revamp + 9 variety-sprites): `<id>-story.png` sheet, `<id>-story.json` metadata, `<id>-preview.gif`, `<id>-contact.jpg` |
| `assets/portraits/` | F06: Kairi (brine), Kohaku (lunette), Vorr and Fuyuka (ylva) portraits padded 207 px at the top. **The padding is generated, not recovered art.** Redraw flagged. |
| `assets/sprites-defringed/` | F09/F10: defringed and despecked copies of `public/veilforge/sprites/<id>/<pose>/sheet-transparent.png`, plus `report.json` (counts before and after) |
| `assets/sprite-fixes/<id>/` | Fixed copies of revamp sheet glitches (Gin, Himari, Shirase, Rin), each with a rebuilt `sheet.png`, plus `fixes.json` |
| `previews/` | Before/after proofs: battle spacing, lineup, portrait top-cut, defringe on dark and light, one per glitch, and the feature-check sheet |
| `tools/` | Python and Playwright scripts that regenerate all of it |
| `manifest.json` | Every asset: path, character, type, size, pivot, screen and source |

## How to regenerate (repo root)

```
python -m venv .venv && . .venv/bin/activate && pip install -r art/presentation/tools/requirements.txt
python art/presentation/tools/fix_glitches.py         # revamp sheet glitch copies (needed before animate: Rin's pixel.png)
python art/presentation/tools/faces.py                # face boxes
python art/presentation/tools/animate.py --all        # 44 story sheets (~10 s each); --ids a,b for some
python art/presentation/tools/fix_assets.py portraits # F06
python art/presentation/tools/fix_assets.py defringe  # F09/F10 (or --src <folder> for any PNG folder)
python art/presentation/tools/framing.py              # framing.json
python art/presentation/tools/manifest.py             # manifest.json, feature-check.png, status table below
node art/presentation/tools/playwright/lineup.mjs [fix] # lineup screenshots (needs the dev server on :8080)
```
**When new characters land** in `cast-revamp/` or `variety-sprites/`: run faces → animate `--ids <new>` → framing → manifest. A new character gets breathing, bob, emotes and enter/exit right away. Blink and mouth need eye and mouth marks in `tools/feature_overrides.json` (tenths of the face box). `--auto-features` tries a heuristic, but check its contact sheet first.

## Animations (schema `veilforge.anim/1`)

Each `<id>-story.json` has: `image`, `frame_size`, `sheet_size`, `pivot` (feet, frame px), `eye_line_y`, `dialogue_bust` (rect in frame px), `content_height`, `scale_from_source`, `effects` (breathing / blink / mouth_flap / feature_marks / limits) and `animations`.

Each entry in `animations` has `fps`, `loop`, `frames: [{x,y,w,h}]`, an optional `tween` (stage move for enter and exit) and a `note`.

The animations are:

| Name | Frames @fps | Loop | Motion |
|---|---|---|---|
| idle | 8 @6 | yes | Breathing: torso and head rise up to 0.9% of the figure height, with a smooth warp down to the waist. Feet stay locked. |
| blink | 4 @14 | no | Half lid, closed, closed, half. Play it on idle frame 0 every 2–5 s. It only exists when trusted eye marks exist. |
| talk | 6 @10 | yes | Mouth flap (closed / small / open) plus a 1 px bob. With no mouth mark it is bob only. |
| emote_happy | 10 @12 | no | Two hops with squash on landing |
| emote_surprised | 8 @12 | no | Flinch up with a stretch, then settle |
| emote_angry | 10 @16 | no | Lean in, decaying shake, brief red flush |
| enter / exit | 6 @12 | no | Fade plus a short step inside the frame. `tween` gives the long slide (±0.3 of the stage width, 500 ms). |

Sheets are 256-colour PNGs (visually the same as 32-bit and about 4x smaller; `--full-colour` turns this off). Frames are 257–348 x 426 px at a content height of 384 px. Every sheet is under 4096 px on both sides.

**What honestly works and what doesn't:**
- **Breathing:** works on all 44. It's subtle, a 3 px rise at this size.
- **Blink:** a region-based eyelid overlay (skin-coloured lid plus a lash line) on **15 of the 19 live units**, from eye boxes I placed by hand. It reads at story size. Up close it's crude, because the lids are flat colour with no shading. Low-contrast and weak: brine, toma, dren (dren has one eye, in profile). It's off where it didn't read: kael (tilted, shadowed face), jin (hat shadow), vorr (oni face) and sable (her eyes are drawn half-shut). The 25 non-live characters have **no blink yet** because they have no marks.
- **Mouth flap:** a dark ellipse drawn over the mouth (with a tongue tint on the open frame). It's fine as a VN talk flap, not lip-sync. It's off for vorr, rook (masked), kael and dren (profile), and for all non-live characters.
- **Emotes:** whole-body motion only. The faces don't change expression.
- **Enter/exit:** fade and step only. The real slide is the tween.

## Fixed sheet glitches (cast-revamp/AUDIT.md + Gamer)

| Character | Problem | What I did | Status |
|---|---|---|---|
| shirase-kuren | Odachi missing. **On the pushed sheet it's idle-1 that's missing it.** Both hurt frames hold it, so the AUDIT note's "hurt frames" is wrong for Shirase. | Curved blade band copied from idle-2, aligned to the body | fixed (approximate: the grip sits beside her idle-1 hand) |
| himari-rosa | Greatsword floats beside her and bobs on its own in idle | Sword erased and re-placed at one fixed spot in all 4 idle frames: tip on the ground, guard against her hand, behind the hand | fixed |
| gin-nekomata | No cleaver in idle (or walk or hurt) | Cleaver lifted from attack-1, grip rebuilt, planted tip-down beside her in idle-1..4 | **stopgap, redraw**: she doesn't hold it; walk and hurt are still empty-handed |
| rin-campana | pixel.png staff ring has no bell | Bell from frames/idle-1, scaled about 4.2x (nearest), centred in the ring, behind the ring | **stopgap, redraw for close-ups**: the bell's pixels are chunkier than the rest |
| shizuku-rei | hurt-1 has neither sword (attack-2 shows only ice FX) | Not fixed. No frame has her arms in that pose, so a pasted blade would float. | **redraw** |

Previews: `previews/glitch-<id>.png`. Use `assets/sprite-fixes/<id>/sheet.png` in place of the original sheet for these characters.

## Status per character

Notes: "battle framing" means pivot, scale and offset are in framing.json. For the 19 live units, "portrait" means per-screen crops exist.

<!-- status:start -->
| id | live unit | battle framing | story anim | blink | mouth | portrait | sheet fixes | notes |
|---|---|---|---|---|---|---|---|---|
| aoi | yes | done | done | yes | yes | crops | — |  |
| beniko-ran | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| brine | yes | done | done | yes | yes | padded, redraw | — | blink and mouth work but are low-contrast (weak) |
| dren | yes | done | done | yes | no | crops | — | profile view: mouth sits on the face edge, flap off; one-eye blink kept (weak) |
| emiri-hisui | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| gin-nekomata | no | done | done | no | no | — | stopgap | no eye/mouth marks yet (breathing, bob, emotes only) |
| halden | yes | done | done | yes | yes | crops | — |  |
| himari-rosa | no | done | done | no | no | — | fixed | no eye/mouth marks yet (breathing, bob, emotes only) |
| hinata-ori | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| hotaru-ame | no | done | done | no | no | — | — | no face box: bust is a guess.  |
| ivyne | yes | done | done | yes | yes | crops | — |  |
| jin | yes | done | done | no | yes | crops | — | eyes under hat shadow and bangs: blink did not read, so off; mouth flap kept (weak) |
| kael | yes | done | done | no | no | crops | — | tilted face in heavy shadow; eye/mouth overlays did not read cleanly in the check, so blink and mouth flap are off (bob  |
| kotone-kin | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| lunette | yes | done | done | yes | yes | padded, redraw | — |  |
| mao-enka | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| mio-aoba | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| mira | yes | done | done | yes | yes | crops | — |  |
| nyxara | yes | done | done | yes | yes | crops | — |  |
| pell | yes | done | done | yes | yes | crops | — |  |
| puck | yes | done | done | yes | yes | crops | — |  |
| renka-kuro | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| rook | yes | done | done | yes | no | crops | — | masked lower face: no mouth flap |
| sable | yes | done | done | no | yes | crops | — | eyes drawn half-shut / one hidden by the void glow: no blink |
| seraphine | yes | done | done | yes | yes | crops | — |  |
| shirase-kuren | no | done | done | no | no | — | fixed (approximate) | no eye/mouth marks yet (breathing, bob, emotes only) |
| shizuku-rei | no | done | done | no | no | — | not fixed - redraw | no eye/mouth marks yet (breathing, bob, emotes only) |
| sora-ao | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| sumire-hai | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| suzume-kogane | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| toma | yes | done | done | yes | yes | crops | — | blink low-contrast on dark eyes (weak) |
| vorr | yes | done | done | no | no | padded, redraw | — | oni face: eyes and mouth not clear enough at this size; talk = bob only |
| wynn | yes | done | done | yes | yes | crops | — |  |
| ylva | yes | done | done | yes | yes | padded, redraw | — |  |
| yoru-shiro | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| hiiro-favilla | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| inaho-dorada | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| raika-de-ventisca | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| rin-campana | no | done | done | no | no | — | fixed (stopgap) | no eye/mouth marks yet (breathing, bob, emotes only) |
| ruri-caelestis | no | done | done | no | no | — | — | no face box: bust is a guess.  |
| saeka-de-colmillo | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| tamao-zarpa | no | done | done | no | no | — | — | no eye/mouth marks yet (breathing, bob, emotes only) |
| tsubaki-catenata | no | done | done | no | no | — | — | no face box: bust is a guess.  |
| wakaba-espina | no | done | done | no | no | — | — | no face box: bust is a guess.  |
<!-- status:end -->

## Integration issues for Claude

These are listed in the commit body and on GitHub. Revamp swap handoff: #3 (not duplicated; these issues build on it).
- #4 Battle: render cast-revamp sprites with the framing spec (F01/F03/F08)
- #5 Lineup: Codex covered, bench overlap, 360x640 (F02/F04/F05)
- #6 Per-character portrait crops from framing.json (F07)
- #7 Switch to the fixed asset copies (sprite-fixes, padded portraits, defringed sheets)
- #8 Story / VN animation player using the animation JSON (F14)
