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
