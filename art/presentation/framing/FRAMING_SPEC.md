# Veilforge framing spec (Stagehand, phase 2)

Numbers here come from `framing.json` (built by `tools/framing.py`). If they disagree, the JSON wins. All sizes are CSS px unless marked "src px". Stage sizes were measured in the live build with Playwright on 2026-12-17.

## 1. Anchors

| Art type | Anchor (pivot) | Where it comes from |
|---|---|---|
| Battle sprite (cast-revamp / variety `frames/*.png`, 298x201) | **feet**: `revamp.<id>.pivot_px` = [median x of the bottom 4 opaque rows of idle-1, bottom row]. On every pushed sheet the feet sit 4 px above the cell bottom (y = 197). | framing.py |
| Story / VN figure (`animations/<id>/<id>-story.png`) | **feet**: `pivot` in the animation JSON (frame px) | animate.py |
| Portrait JPG (1152x1728) in any card, header or bust | **eye line**: face box y + 0.45·h, from `framing/faces.json` (detector plus manual overrides) | faces.py |
| Dialogue bust | `dialogue_bust` rect in the animation JSON (frame px), or `crops.dialogue_portrait` on the portrait | both |

Rule: never centre art by its bounding box. Put the anchor on the slot's anchor point, then scale.

## 2. Battle stage (fixes F01, F03 and F08)

The stage is `battle.tsx:289` `mx-3 h-[48dvh]`. The ground line is `bottom-[22%]`, so feet y = 0.78·H.

| | 390x844 | 360x640 |
|---|---|---|
| Stage box | 366 x 405.1 | 336 x 307.2 |
| Outer margin / centre gap | 6 / 20 | 6 / 20 |
| Side width (5 columns) | 167.0 | 152.0 |
| **Column width (= tap box width)** | **33.4** | **30.4** |
| Front row feet y / back row feet y | 316.0 / 271.4 | 239.6 / 205.8 |
| Figure height front / back | 126.2 / 113.6 | 113.7 / 102.3 |
| Sprite scale front / back (applied to the 298x201 cell) | 0.6573 / 0.5916 | 0.5922 / 0.5330 |
| Median torso width at front scale | 60.8 | 54.8 |
| Same-row pitch → torso clearance | 66.8 → **6.0** | 60.8 → **6.0** |

**Why F03 overlapped:** boxes were `w-[18%]` (65.9 px at 366) but homes stepped 11% (40.3) for allies and 13% (47.6) for enemies, so each box covered 25.6 px (allies) or 18.3 px (enemies) of its neighbour. Names were centred under 65 px boxes 40 px apart, so they ran together.

**New rule:**
1. Each side gets 5 equal columns. Each unit owns exactly one column, so tap boxes **cannot overlap**. Boxes are listed in `battle.layouts.<vp>.allies[] / enemies[]` as `box: [x, y, w, h]` in stage px.
2. Party index 0 (the leader) takes the column nearest the centre. The rows alternate front/back/front/back/front, so neighbours in the same row sit two columns apart and their torsos keep at least 6 px clear. The figure height is capped by that clearance: `min(0.40·H, (2·col − 6) / median_core_ratio)`, with median_core_ratio 0.482 over 44 characters.
3. Art may still overlap a neighbour's column (wide weapons and tails, up to core ratio 0.978). That is fine because z-order decides: back row z 10–19, front row z 20–29, acting unit z 30–39.
4. **Move names off the figures.** Show only a 4 px HP bar (column − 6 px wide) 3 px above the head, and put the name in the turn banner (`battle.tsx` "Your turn · name"). This removes the name collisions.
5. Enemies use the same spec mirrored (`scaleX(-1)` around the pivot, so pivot x becomes 298 − pivot_x).
6. Below 5 units, keep the same columns and leave empty columns empty. Don't re-centre, or the leader moves around.

Proof: `previews/battle-spacing-before-after.png` shows real idle frames at these exact numbers.

## 3. Portrait screens (fixes F02, F04, F05 and F07)

Every portrait slot gets a per-character crop. `characters.<id>.crops.<screen>`:
- `px` = [x, y, w, h] in src px of the 1152x1728 JPG, with the slot's aspect ratio
- `norm` = the same box as 0–1 fractions of the image
- `object_position` = [x%, y%] for CSS `object-fit: cover`, with `zoom` = scale over a plain cover (use `transform: scale(zoom)` with `transform-origin` at the object position, or draw the crop as a background)
- `clamped` = sides where the image ran out (the face can't reach its target there; this is expected for off-centre art)
- `fixed` (only brine, lunette, vorr, ylva) = the same crop on the padded file `assets/portraits/<id>.jpg`

| Screen key | Slot (CSS px @390) | Eye line (y in slot) | Face height / slot height | Code today |
|---|---|---|---|---|
| banner_hero | 390x320 | 0.36 | 0.22 | bits.tsx:80 (h-80, object-top) |
| detail_header | 390x320 | 0.36 | 0.26 | detail header (h-80, object-top) |
| lineup_leader | 124x144 | 0.30 | 0.30 | lineup.tsx:75, slot 0 |
| lineup_member | 124x176 | 0.28 | 0.24 | lineup.tsx:75, slots 1–4 |
| roster_card / codex_card | 120x160 | 0.30 | 0.28 | roster / codex grids |
| reveal_focus | 390x520 | 0.32 | 0.20 | summon reveal (object-[center_18%]) |
| dialogue_portrait | 96x96 | 0.42 | 0.50 | future dialogue box |

**Safe areas:**
- Card art keeps the head top at least 4% of the slot height below the slot top. That's why these crops use the eye line, not `object-top`.
- UI text over art (names, stars) sits in the bottom 22% of a card, on a gradient.
- A slot never draws outside its own card. Use `overflow-hidden` on the card. Header buttons sit in z band 50–59 (HUD), so art (0–29) can never cover Codex again.

**Lineup layout (F02/F04/F05):** `framing/lineup-fix.css` is a tested CSS-injection proof against the current `lineup.tsx` markup:
- `align-content: start` plus its own `overflow-y: auto` (was `content-center`, which spilled both up and down)
- slot heights `clamp(84px,15dvh,144px)` for the leader and `clamp(88px,16.5dvh,176px)` for the others
- under 700 px tall, a 3+2 grid
Results: Codex becomes clickable, no names are hidden under the bench, and all 5 fit at 360x640. Proof: `previews/lineup-before-after.png`.

## 4. Story / VN stage and dialogue (F14, nothing built yet)

- Full-screen stage. A figure is 0.62·viewport height tall (the animation frame's `content_height` maps to that). Feet at y = 0.94·viewport height, behind the dialogue box. The eye line must land at ≤ 0.34·viewport height, so check `eye_line_y` after scaling.
- Positions: left 0.27, centre 0.50, right 0.73 of the width, with 3 characters at most. Mirror with `scaleX(-1)` around `pivot.x` so speakers face the centre.
- Z: listeners z 10–19 at 70% brightness, speaker z 20–29, dialogue box 50–59.
- The dialogue box portrait is the `dialogue_bust` rect from the current animation frame, so the bust blinks and talks with the figure. For characters with `dialogue_bust.guess` (no face box found), use the portrait crop instead.
- Animation player contract: see `../README.md` § Animations.

## 5. Z-order bands (`framing.json z_bands`)

background 0–9 · battle back row / VN listeners 10–19 · battle front row / VN speaker 20–29 · acting unit 30–39 · VFX and damage numbers 40–49 · HUD and dialogue box 50–59 · modal 90–99.

## 6. Cast-revamp + variety coverage (snapshot)

The `revamp` block covers **44 characters**: 35 from `art/character-designs/cast-revamp/` and 9 from `art/character-designs/variety-sprites/`, as pushed up to f52a86e (handoff issue #3). All share the 298x201 cell with feet 4 px above the bottom.

Per character it records the idle bbox, the bbox over all frames, the feet pivot, the torso width, the pixel.png face box, any Stagehand fixed copies and the story animation summary.

**It's a snapshot.** To regenerate it after the folders change, from the repo root:

```
python art/presentation/tools/faces.py        # face boxes (portraits + every pixel.png)
python art/presentation/tools/framing.py      # framing.json (screens, battle layouts, characters, revamp)
```

Characters with no detected face (hotaru-ame, ruri-caelestis, tsubaki-catenata, wakaba-espina) get `pixel_png_face: null` and a guessed bust. To fix one, add a box to `tools/face_overrides.json` → `pixel`.
