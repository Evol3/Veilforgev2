# Amane Kiyomiya (V03), code id `asahi`

Batch 02, chunk 02a. Made by Gamer on 17 Dec 2026 from `docs/casting/sprite-briefs/batch-02.md` and the approved concept `art/character-designs/concepts/v03-amane-kiyomiya/concept-sheet.png`.
Tracker: SR, bloom, Warden healer (code: LR, storm; Raf decides rarity). Element and colours follow Kasting's tracker (Raf's decision); motion and effects follow the live kit in `veilforge-game/src/core/kits.js`.

**Not wired into the game.** Claude imports it.

## Files
- `design.png`: full-body anime design (reference)
- `pixel.png`: transparent full-size pixel sprite
- `game-sheet.png`: **8 x 8, 512x384 cells (4096x3072), feet at (210, 346), facing right, transparent** (message G7). One scale for the whole fighter: standing height 280 px. Every pose keeps the whole weapon inside a 5% margin.
- `frames/<anim>-<n>.png`: the same 50 cells, one file each
- `idle.gif`, `walk.gif`, `attack.gif`, `skill1.gif`, `skill2.gif`, `ult.gif`: previews on a dark backdrop
- `meta.json`: layout, feet point, scale, any frames shifted to fit

## Rows
| Row | Anim | Frames | What it shows |
|---|---|---|---|
| 0 | idle | 6 | staff planted, open offering hand, braid and bells sway |
| 1 | walk | 8 | pilgrim walk, staff planted ahead like a walking stick |
| 2 | atk | 7 | basic: overhead wind-up, downward staff swing, golden sun-disc pulse, return to stance |
| 3 | cast | 6 | s0 Morning Bell: rings the staff, sunrise ring of light at her feet (heal, regen) |
| 4 | cast2 | 6 | s1 Gold Feather: plucks a light feather from the sun disc and darts it forward (stun) |
| 5 | ult | 8 | Dawn Without End: kneel, raise staff, sun disc grows, gold hair and sun-halo transformation, lunge and solar flare |
| 6 | hurt | 3 | recoil, stagger, recover |
| 7 | ko | 6 | off-balance, falls back, knees on staff, slumps, lies on her side with the staff |

## Lookalike check
Checked at 1x against Akari (dark curls, lantern staff), Seraphine (champagne hime cut, quill staff) and Hinata (chestnut ponytail): Amane keeps the thick honey-gold braid, coral sash and spiked sun-disc staff with bells. No lantern anywhere.

## Known weak spots
- Held frames (a stance frame reused instead of a bad drawing): atk-6 reuses idle-0.
- Her third skill Long Day (shield) has no row in the 8x8 layout; the game can reuse the skill-1 row. The ult is drawn in place; the big sun flare is kept compact to stay inside the cell, so Forge FX should add the full-screen part.
- Poses come from generated pose grids, so small frame-to-frame changes in detail (trim, bottle count) remain. Feet are pinned to (210, 346) on grounded frames; lying KO frames are centred on the body.
