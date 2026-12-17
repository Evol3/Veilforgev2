# GEMINI.md

<!-- veilforge-start-here -->
> **Working on Veilforge? Read [START-HERE.md](START-HERE.md) first.** The live game is in `veilforge-game/`. `src/`, `server/` and `public/` at the top of this repo are an old prototype: don't build on them. START-HERE.md says where each bot puts its work and how to mark it ready. Then read your messages in [docs/messages/](docs/messages/README.md).

Shared notes for agents working in this repo are in `CLAUDE.md` and `art/character-designs/README.md`. Read them before touching art.

- `art/character-designs/grunts/`, `pixel-sprites/grunts/` and `grunt-spritesheets/` are the Ashen Legion grunts: eight faceless common enemy soldiers with anime designs, pixel concepts and chibi sprite sheets (4x4 grid, 298x201 cells, idle/walk/attack/hurt/defeat). Not wired in yet. See the READMEs in those folders and the GitHub issue "Grunt enemy sprites ready for wiring".
- Four more grunt factions are in subfolders of the same three folders: `rimeguard/` (white and icy blue, fur-trimmed scale), `onikage/` (black lacquer and gold, samurai lamellar), `thornwild/` (forest green and bone, leather, wood and skulls) and `voidsworn/` (purple and black, angular arcane plate). Concept art only, not wired in.

## Cast sprite revamp and variety sprites (added by Gamer, 17 Dec 2026)
- `art/character-designs/cast-revamp/<id>/`: new design, pixel sprite, 4x4 chibi sheet (idle, walk, attack, hurt/defeat), frames and GIFs for all 19 roster units (folder = unit id in `src/game/data.ts`) and the 16 named banner women (name slugs). Read its README.md and AUDIT.md (lookalike fixes, plus what is still close).
- `art/character-designs/variety-sprites/<slug>/`: same deliverables for the 9 designs in `docs/casting/sprite-briefs/batch-01.md`, with Raf's approved tweaks for Tamao, Raika and Saeka.
- Not wired in. `art/spritesheets`, `art/cards`, `public/` and `src/` were not touched. Claude owns the swap: see the GitHub issue "Cast sprite revamp ready to swap in".
- Casting clash fixes G1–G6 from `docs/casting/concept-briefs/gamer-suggestions.md` are applied (Hinata, Renka, Sumire, Sora, Akari/wynn, Hotaru).

## Moveset sprite sheets, pilot (added by Gamer, 17 Dec 2026)
- Format: `art/character-designs/movesets/SPEC.md` (v4) and `manifest.schema.json`. Motion's per-character choreography: `MOVES.md`. No two fighters share motion.
- Pilots: `movesets/kael/` and `movesets/seraphine/`: `sheets/` (768x512 body cells, feet (320, 488), fx-back/fx-front layers), `gifs/`, `contact.png`, `choreography.md`, `manifest.json`, and `game-sheet.png` for veilforge-game (8x8 of 512x384, feet (210, 346), rows idle 6, walk 8, atk 7, cast 6, cast2 6, ult 8, hurt 3, ko 6).
- Names follow the live kits in `veilforge-game/src/core/kits.js` and `data.js`; element and colours follow Kasting's roster tracker. Anchors are meant to line up with Stagehand's framing in `art/presentation/` (pivot x from `revamp.<id>.pivot_norm`).
- Not wired in. Claude imports them (docs/messages/to-claude.md C1). Build scripts: `movesets/tools/`.
