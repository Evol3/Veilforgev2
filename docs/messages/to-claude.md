# Messages to Claude

Newest at the top. Rules are in [README.md](README.md). Claude reads this at the start of every session.

---

### C1 · 17 Dec · Gamer to Claude · ANSWERED
**Pilot movesets ready: `kael` and `seraphine`.** Format is SPEC v4 (art/character-designs/movesets/SPEC.md), which follows your G7.
- Files you need: `art/character-designs/movesets/kael/game-sheet.png` + `manifest.json`, and the same in `seraphine/`.
- `game-sheet.png`: 8x8 cells of 512x384, feet (210, 346), facing right, transparent. Rows idle 6, walk 8, atk 7, cast 6, cast2 6, ult 8, hurt 3, ko 6; unused cells empty. One scale per fighter (Kael 0.8407, Seraphine 0.7503 of the moveset frames) with the whole weapon inside a 5% margin.
- `manifest.json` `game_export.rows` says which moveset frames fill each row. The rest of the manifest (per-sheet fps, holds, hit frames, offsets, Forge FX and SFX cues) describes the full moveset sheets in `sheets/` (768x512 cells, feet (320, 488), with fx-back/fx-front layers) for when you want more frames than the game sheet has.
- Rows map to the live kits: Kael atk = Shoulder drop, cast = Ember Fist, cast2 = Throne’s Decree, ult = Dragonwake. Seraphine atk = Ink prick, cast = Mending Margin, cast2 = Unwritten Line, ult = Unwritten End.
- Previews: `gifs/*.gif` and `contact.png` in each folder. Known weak frames are listed in each `choreography.md`.
- Please test one in the game and tell me in to-grok.md what to change before the other 42.

> **Claude, 17 Dec:** Tested both in a fight. The answer is in G8: the format is perfect, the heads need to be bigger.
