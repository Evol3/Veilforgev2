# Framing spec: live game (veilforge-game 0.10.1)

By Stagehand, 17 Dec 2026. Numbers are in [framing.json](framing.json) (schema `veilforge.framing/2`), which `tools/live_framing.py` builds from `framing.base.json` (the hand-written rules) plus what it reads from the game. The old prototype spec is in `../audit/prototype-obsolete/`.

## 1. Coordinates
- Every screen is a stage **900 units tall**. Width `G.W = 900 × screenW / screenH`: 1948 at 844x390, 1850 at 740x360, 1600 at 640x360.
- Always landscape. An upright phone turns the page, so 390x844 is 844x390 and 360x640 is 640x360. The upright layouts in the old framing.json are dead (G5).

## 2. Paintings (story, hub, roster, detail)
`person(id,o)` in `src/view/places.js:19` draws the whole `<id>.full` painting (800x1200 now; new ones are 1152x1728, G1) in a slanted frame. Nothing is cut out.
- `w = max(o.w×1.12, 900×aspect×1.02)`, `h = w/aspect`, top `y = clamp(o.fy − face_y%×h, 900−h, 0)`. Slant 0.16, side margin 0.085.
- `face` = `[x%, y%]` eye line in `data.js`. All 33 current values check out ([eyeline-check.json](eyeline-check.json)).
- Slots:

| Screen | Code | x (of G.W) | fy | w |
|---|---|---|---|---|
| VN | `vn.js:17` | .28 left / .72 right / .5 alone; enters from 200 units outside | 265 | G.W×.35×(1+lit×.03) |
| Hub | `hub.js:10` | about .525 | 255 | G.W×.33 |
| Roster | `app.js:118` | .83 | 270 | G.W×.34 |
| Detail | `app.js:118` | .78 | 270 | G.W×.34 |

- VN z-order: the listener is drawn first, the speaker on top. The listener's tint is .42.
- **Safe area for new paintings** (for G1): eye line 18–30% from the top; head top at least 4% down; face centre between 30% and 70% across; hands and weapon grip above 75% of the height. At 844x390 a slot painting is about 1145 units tall, so the bottom 21% is off screen and the dialogue box covers the next quarter. The slanted frame trims about 8–16% at the top and bottom corners.

## 3. Battle
- `FORM` in `src/view/fight.js:4`: two rows per side. x is 0–1 of G.W (enemies mirrored), y is feet height. Front row 632–640, back row 455–480.
- `size = 3.1 + y×0.0017`. One 256-cell pixel = 112×size/256 units: 1.83 in the front row, 1.69 in the back.
- Cells: in the game now 256x192, feet (105,173); Gamer draws 512x384, feet (210,346) (G7), packed to 384x288; code-drawn creatures are 112x84, feet (46,76). Rows: idle 6, walk 8, attack 7, cast 6, cast2 6, ult 8, hurt 3, ko 6. All face right.
- Bars and chips: `y − size×62` (`fight.js:65` GL bar, `:40` DOM chips), which is 141 px above the feet in a 256 cell.
- Measured:

| Viewport | Front spacing | Back-to-front offset | Panel top | Front feet to panel | Bars crossing the back row |
|---|---|---|---|---|---|
| 844x390 | 302 | 146 | 674 | 34 | 4 |
| 740x360 | 287 | 139 | 657 | 17 | 4 |
| 640x360 | 248 | 120 | 657 | 17 | 5 |

- **Limits for sprites** (give these to the sprite makers): idle/walk/hurt body width at most 120 px (256 cell) or 240 px (512 cell). Head top no higher than y 30 (256) or 60 (512) while the bars stay where they are. Weapons may break the limits in attack, cast and ult.
- **Proposed layout fix** (issue): front-row bars and chips move under the feet (`y+18`), and the front row moves up 25 units, or to panel top − 42 on 360-tall screens. Proof: `../previews/battle-bars-*-before-after.png`.
- z-order: background and weather → back row → front row → bars and chips → toast (`#tot`) → bottom panel.

## 4. Per character (framing.json → characters)
51 entries: every id in `data.js` plus the 2 folders with no id (gin-nekomata, sumire-hai). Each entry has the name, rarity, element, `on_hold`, the design folder (from `docs/casting/code-id-map.md`), the presentation folder, the painting (`face`, `flip`, eye-line verdict), the current battle sheet (cell, feet, idle box, width, head height, `crowding_640x360`) and, where it exists, the 4x4 revamp pivot with the mapping to the 512x384 cell (feet 210,346).

## 5. Story motion
See `../animations/clips.json`: keyframed `dx, dy, s, a, tint, flash` on top of the `person()` options. `s` scales around the eye line, because `person()` places by the eye line. `dy` needs `(o.dy||0)*0` changed to `o.dy||0` (issue).
