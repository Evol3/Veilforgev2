# CLAUDE.md

<!-- veilforge-start-here -->
> **Working on Veilforge? Read [START-HERE.md](START-HERE.md) first.** The live game is in `veilforge-game/`. `src/`, `server/` and `public/` at the top of this repo are an old prototype: don't build on them. START-HERE.md says where each bot puts its work and how to mark it ready. Then read your messages in [docs/messages/](docs/messages/README.md).

Character design concepts live in `art/character-designs/`.

Read `art/character-designs/README.md` first. Those images are concept art for new characters. Do not copy them into `public/veilforge/`, and do not treat them as finished sprites, cards, or roster entries.

- `art/character-designs/women/` is the latest set of 16 adult women with very big swords.
- `art/character-designs/variety/` is the newer set: mages, assassins, cat ladies, dog ladies, elves and wolf ladies, including designs without greatswords.
- `art/character-designs/pixel-sprites/` is one pixel-art sprite concept per woman, variety design, and existing roster character. Concepts only. The rejected men sheets are not included.
- `art/character-designs/style-reference/` is the anime sheet that sets the look.
- `art/character-designs/weapons/` is a concept catalogue of 239 weapons, listed as N, R, SR, SSR, UR and LR. Start with `WEAPONS.md`. Banner-specific weapons for LR Nyxara and UR Homura Infernum, Seraphine and Vorr are at the top of that file. Do not wire these into the game until Raf approves them.
- `art/character-designs/grunts/`, `pixel-sprites/grunts/` and `grunt-spritesheets/` are the Ashen Legion grunts: eight faceless common enemy soldiers with anime designs, pixel concepts and chibi sprite sheets (4x4 grid, 298x201 cells, idle/walk/attack/hurt/defeat). Not wired in yet. See the READMEs in those folders and the GitHub issue "Grunt enemy sprites ready for wiring".
- Four more grunt factions are in subfolders of the same three folders: `rimeguard/` (white and icy blue, fur-trimmed scale), `onikage/` (black lacquer and gold, samurai lamellar), `thornwild/` (forest green and bone, leather, wood and skulls) and `voidsworn/` (purple and black, angular arcane plate). Concept art only, not wired in.

Existing game art stays where it is: `art/cards`, `art/full`, `art/ults`, and `public/veilforge/`.


## Story handoff: new Veilforge story (added by Saga, 17 Dec 2026; retargeted to veilforge-game)
- **Target: `veilforge-game/src/core/story.js`** (the `TEXT` block, `STORY_V`, `VOICES`, `CHP` in `src/view/places.js`), per START-HERE.md and `veilforge-game/docs/HANDOFF.md` task 4e. The top-level `src/` (incl. the old `src/game/story/c01–c10.ts`), `server/`, `public/` and `migrations/` are the old prototype: don't target them.
- The new story lives in `docs/story/` (bible, outline, `chapters/cNN.md`, `storyboards/`). **Claude owns the code** and converts the scripts using `docs/story/game-mapping.md`: ~6 `=` scenes per chapter (ch10 up to 12), VOICES codes plus new NPC labels, lines under 110 characters, a {binder} name token, and a `STORY_V` bump.
- Keep unit IDs and existing VOICES codes. The old stage IDs (1-1…4-1) and Saga's "proposed stages 5-1…10-3" are obsolete; story fights are scenes.
- **Status (17 Dec 2026): all ten chapters complete.** All ten Red Pen reviews applied (`docs/story/arc-review.md` §9–§11). The story is in the game via `veilforge-game/tools/story/import.py` (0.11.0); rerun it after story changes. Open asks: `docs/messages/to-claude.md` C3.
- Keep **Kaien**, **Jin Kurogane** and **Tomoshibi** as the current plain strings (rename flags pending Raf, bible §12). Unit `vorr` is called **Raigo** in the story from ch9; the data name stays `Vorr` unless Raf approves.
- Story critic **Red Pen** writes `docs/story/reviews/cNN-review.md`; Saga applies them to `docs/story/` (never to `src/`).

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

## Sprite batch 02 (added by Gamer, 17 Dec 2026)
- Battle sprites for `docs/casting/sprite-briefs/batch-02.md` are in `art/character-designs/batch-02/<code id>/` (`asahi`, `yomi`, `rin`, `toki`, `sayo`, `kohana` so far). Folder = code id in `veilforge-game/src/core/data.js`; fighters with no code id yet use a name slug.
- Each has `game-sheet.png` in the G7 format: 8 x 8, 512x384 cells, feet at (210, 346), facing right, transparent; rows idle 6, walk 8, atk 7, cast 6, cast2 6, ult 8, hurt 3, ko 6. One scale per fighter (standing about 280 px). No 4x5 sheet, no game-frames/.
- Rows follow each fighter's live kit (`veilforge-game/src/core/kits.js`); elements and colours follow Kasting's tracker. Per-folder README lists the rows, the lookalike check and weak frames.
- Not wired into the game: Claude imports (see docs/messages/to-claude.md). Bots: don't edit veilforge-game/.
