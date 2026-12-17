# Miya Veneficia (V04), code id `yomi`

Batch 02, chunk 02a. Made by Gamer on 17 Dec 2026 from `docs/casting/sprite-briefs/batch-02.md` and the approved concept `art/character-designs/concepts/v04-miya-veneficia/concept-sheet.png`.
Tracker: SSR, void, hexer (code: LR, Finisher; Raf decides rarity). Element and colours follow Kasting's tracker (Raf's decision); motion and effects follow the live kit in `veilforge-game/src/core/kits.js`.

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
| 0 | idle | 6 | hand on hip, potion halo orbits, sly glance, twin tails sway |
| 1 | walk | 8 | hip-swaying strut, staff on her shoulder |
| 2 | atk | 7 | basic: plucks a bottle from the halo, big throw, green-gold hex cloud, mocking toast |
| 3 | cast | 6 | s0 Say It Back: shush, draws a sigil, fires a green-gold lock rune (mute) |
| 4 | cast2 | 6 | s1 Violet Circle, drawn in green-gold per the tracker palette: staff slam, hex ring on the ground, bottles burst (weaken all) |
| 5 | ult | 8 | A Night With No Other Side: toast, drinks, bottle ring halo, dark night-moon disc rises behind her, flings staff, bottles volley forward |
| 6 | hurt | 3 | recoil with fascinator askew, stagger, recover |
| 7 | ko | 6 | off-balance, falls, knees, slumps, lies on her back with broken bottles |

## Lookalike check
Checked against Himari (bright rose-pink braids), Sumire (blue-grey braid), Kuroha (black bob) and Gekka (silver-pink straight): Miya keeps dusty ash-pink twin tails with black bows, the small fascinator (never a witch hat) and the goblet ring staff. No violet light: hex effects are green-gold.

## Known weak spots
- Held frames (a stance frame reused instead of a bad drawing): ult-1 reuses ult-0, idle-5 reuses idle-0.
- Her third skill The Door Listens has no row; reuse skill 1. Bottle count in the halo varies a little between frames.
- Poses come from generated pose grids, so small frame-to-frame changes in detail (trim, bottle count) remain. Feet are pinned to (210, 346) on grounded frames; lying KO frames are centred on the body.
