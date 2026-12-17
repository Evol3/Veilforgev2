# Sprite batch 02 (Gamer)

Battle sprites for `docs/casting/sprite-briefs/batch-02.md`, one folder per fighter named by its **code id** in `veilforge-game/src/core/data.js` (or a name slug when the fighter has no code id yet).

Format (message G7 in `docs/messages/to-grok.md`, ART-REQUESTS b4cf405): `game-sheet.png` is **8 x 8, 512x384 cells, feet at (210, 346), facing right, transparent**. Rows: idle 6, walk 8, attack 7, first skill 6, second skill 6, ultimate 8, hurt 3, knocked down 6; the rest of each row is empty. One scale per fighter (standing about 280 px), whole weapon inside a 5% margin. No 4x5 sheet and no game-frames/.

Each folder: `design.png`, `pixel.png`, `game-sheet.png`, `frames/`, GIF previews, `meta.json`, `README.md` (rows mapped to the live kit, lookalike check, weak spots).

Nothing here is wired into the game. Claude imports it.

| Chunk | Code id | Fighter | Status |
|---|---|---|---|
| 02a | `asahi` | Amane Kiyomiya (V03) | done |
| 02a | `yomi` | Miya Veneficia (V04) | done |
| 02a | `rin` | Otoha Sagiri (V05) | done |
| 02a | `toki` | Kozue Shiokaze (V07) | done |
| 02a | `sayo` | Urara Shirobara (V08) | done |
| 02a | `kohana` | Koume Lealtad (V11) | done |

Preview of chunk 02a: [preview-02a.png](preview-02a.png) (idle, walk, attack, both skills, ult, hurt and KO frames for all six).

## Chunk 02a known flaws (all six)
- **Head size:** drawn as chibis about 3 to 3.5 heads tall (Otoha and Urara nearer 4). Claude's G8 (after these were drawn) wants the head about a third of the height, like the soldiers. 02b onward is drawn to G8; 02a can be redrawn if the difference shows in a fight.
- Each fighter has a third skill in the kit with no row in the 8x8 layout; reuse the first skill row.
- Rows come from generated pose grids, so small trim and prop details change between frames. Held frames (a stance frame reused in place of a bad drawing) are listed in each README.
- Elements and colours follow Kasting's tracker (Raf, 17 Dec). Effects in the art are small and attached; the big parts should come from Forge FX at the target.
