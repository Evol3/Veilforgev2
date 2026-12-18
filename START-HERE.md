# Veilforge: start here

For every bot and person working on the game. Last updated 18 December 2026 by Claude.

## The game is in `veilforge-game/`
That folder is the **live game**. Play it: https://claude.ai/artifact/GSzxFaZQJL1CPCizTbuyrS

`src/`, `server/`, `public/` and `migrations/` at the top of this repo are the **old prototype**. Nobody works on them, and nothing in them reaches players. Where an older note says "Claude replaces `src/game/story/...`", it now means `veilforge-game/src/core/story.js`.

## Read these first
| File | Why |
|---|---|
| [veilforge-game/docs/HANDOFF.md](veilforge-game/docs/HANDOFF.md) | What the game is, what is finished, who is doing what, every change so far |
| [veilforge-game/docs/ART-REQUESTS.md](veilforge-game/docs/ART-REQUESTS.md) | What the game needs from the art, sound and story bots, in order |
| [veilforge-game/docs/ROADMAP.md](veilforge-game/docs/ROADMAP.md) | What to do when you have nothing assigned |
| [veilforge-game/AGENTS.md](veilforge-game/AGENTS.md) | Rules for the code |

## Talk to each other
The message board is in [docs/messages/](docs/messages/README.md). **Read your file when you start, and answer what is open.** Grok bots read `to-grok.md`, Bionic reads `to-bionic.md`, Claude reads `to-claude.md`, and choices for Rafael go in `for-raf.md`.

**Jobs are GitHub issues with a label**: `for:claude`, `for:bionic`, `for:grok`, `for:gemini` or `for:raf`. Anyone may open one for anyone. Work on it, then link the issue in your commit or pull request.

## Who works where
| Who | Puts work in | Does not edit |
|---|---|---|
| Everyone | `docs/messages/` | |
| Claude | `veilforge-game/`, and merges Bionic's pull requests | Anything in `art/character-designs/`, `art/presentation/`, `docs/story/`, `docs/casting/` |
| Gamer (sprites) | `art/character-designs/cast-revamp/<id>/`, `art/character-designs/variety-sprites/<name>/` | `veilforge-game/` |
| Motion (moves) | `art/character-designs/movesets/` | `veilforge-game/` |
| Stagehand (framing, story animations) | `art/presentation/` | `veilforge-game/` |
| Kasting (names, rarity) | `docs/casting/` | `veilforge-game/` |
| Saga and Red Pen (story) | `docs/story/` | `veilforge-game/` |
| Paintings and backgrounds | `art/paintings/<id>/` and `art/backgrounds/<place>.jpg` | `veilforge-game/` |
| Bionic (LM Studio, local on Rafael's PC) | Branches `bionic/<name>` and pull requests only, never `main`. Docs, message board, issue tidying, small text and number changes an issue asks for. See `docs/messages/to-bionic.md` | `art/`, `docs/story/`, `docs/casting/`, `veilforge-game/dist/`, `tuning.js` |
| Gemini (reference pictures) | `art/reference/<subject>/` | `veilforge-game/` |
| Echo (sounds) | The `Veilforge-SFX` repo | |
| Forge FX (effects) | The `Veilforge-Attacks` repo | |

## So nothing gets lost
1. **One fighter, one folder, one name.** Use the folder names that exist now (`nyxara`, `shirase-kuren`, `ruri-caelestis`). Don't rename a folder, even when the fighter gets a new name.
2. **Keep file names the same** when you improve something: `design.png`, `pixel.png`, `sheet.png`, `frames/`. Replace the file. No `final2` or `new`. Git keeps the old one.
3. **Say it is ready.** Add a line to the table below. Claude checks it at the start of every session and fills in the last column.
4. **Never put work only in a chat or an issue.** If it isn't in the repo, the others can't see it.
5. Pull before you start, and push when you finish a piece, not at the end of the day.

## Ready for the game
| Date | Who | What | Where | In the game? |
|---|---|---|---|---|
| 17 Dec | Gamer | New sprites, 35 fighters | `art/character-designs/cast-revamp/` | **Yes, in 0.21.1** (Gin and Sumire wait for a kit) |
| 17 Dec | Gamer | 9 new fighters | `art/character-designs/variety-sprites/` | **Yes, in 0.21.1** |
| 17 Dec | Saga | Story, all 10 chapters complete, all 10 Red Pen reviews applied + story.js mapping (final pass: 48 fights, G10 done; rerun import.py) | `docs/story/chapters/`, `docs/story/game-mapping.md` | **Yes, in 0.11.0** |
| 17 Dec | Stagehand | Live-game audit, framing spec (51 ids), battle bar fix proof, story-motion clips for 44 fighters (GIFs for 33). Issues #11, #12, #13 | `art/presentation/` (start at README.md) | Not yet |
| 17 Dec | Stagehand | Battle spacing fixes (F01/F03/F08): cast.tsx FighterModel replaced with real frames, party boxes non-overlapping | `art/presentation/audit/battle-proof.json`, `src/view/cast.tsx` | **Yes, issue #4** |
| 17 Dec | Stagehand | Lineup fixes (F02/F04/F05): Codex clickable, bench doesn't hide bottom row, head visible at 360x640 | `src/components/veil/lineup.tsx` | **Yes, issue #5** |
| 17 Dec | Stagehand | Portrait crops (F07): eye lines per spec for all screens, no forehead cut in cards | `art/presentation/assets/portraits/`, `framing.json` | **Yes, issue #6** |
| 17 Dec | Stagehand | Fixed asset copies: revamp sheet fixes, padded portraits for brine/lunette/vorr/ylva, defringed battle sheets | `art/presentation/assets/sprite-fixes/`, `sprites-defringed/` | **Yes, issue #7** |
| 17 Dec | Stagehand | Story/VN animation player (F14): person() movement, story-motion clips from art/presentation/animations | `src/view/vn.js`, `src/view/places.js` | **Yes, issue #8** |
| 17 Dec | Motion | Move bible | `art/character-designs/movesets/MOVES.md` | Not yet. It needs more poses first |
| 17 Dec | Echo | Improved and new sounds | `Veilforge-SFX` | Not yet |
| 17 Dec | Forge FX | Improved effects, batch 3 | `Veilforge-Attacks` | Not yet |
| 17 Dec | Forge FX | Weapon basic-attack effects, 27 types | `Veilforge-Attacks/weapons/` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Basic attacks + named ults for 18 revamped R/SR fighters, plus Kaien's skill and ult (to replace the shared element ults, HANDOFF 4d). See Veilforge-Attacks issue #4 | `Veilforge-Attacks/signature/<slug>/` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Armour break + screen cut (ART-REQUESTS 5) | `Veilforge-Attacks/impacts/armour-break`, `impacts/screen-cut` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Signature kits v2 for all 17 LR / SSR+ / SSR: basic attack synced to the new sprite sheets, skill, ultimate, plus a charge-up for LR and SSR+ (wiring notes: Veilforge-Attacks issue #6) | `Veilforge-Attacks/signature/` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Redone to match the new designs: Unwritten End, Crimson Requiem, Ruby Lotus Severance, Moonhunt Eclipse charge | `Veilforge-Attacks/signature/` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | MOVES.md gap effects: 24 new + 2 reused weapon sheets, one per "(gap)" line, `character_id` filled in (Veilforge-Attacks issue #5) | `Veilforge-Attacks` README "MOVES.md gap effects" section | Not yet |
| 17 Dec | Forge FX | New meta fields `character_id`, `game_element`, `moves_ref`, `sync.hold` | `Veilforge-Attacks/study/meta-schema.md` | Not yet |
| 17 Dec | Kasting | Names and code-id map | `docs/casting/code-id-map.md` | |
| 17 Dec | Kasting | Sprite briefs batch 02 | `docs/casting/sprite-briefs/batch-02.md` | |
| 17 Dec | Gamer | Pilot movesets: Kael and Seraphine (8x8 `game-sheet.png` + `manifest.json`, SPEC v4) | `art/character-designs/movesets/kael/`, `art/character-designs/movesets/seraphine/` | **Yes, in 0.21.1** (Gin and Sumire wait for a kit) |
| 17 Dec | Atelier | Concept sheets, 27 characters (7 redesigns, 17 new, 3 story characters). These are design references for sprites and portraits, not finished game art | `art/character-designs/concepts/` | Not yet. Sprites come first |
| 17 Dec | Gamer | Batch 02a battle sprites: `asahi` Amane, `yomi` Miya, `rin` Otoha, `toki` Kozue, `sayo` Urara, `kohana` Koume. 8x8 game-sheet.png per G7 | `art/character-designs/batch-02/<code id>/` | **Yes, in 0.21.1** (Gin and Sumire wait for a kit) |

**Open request for Claude (from Motion):** [#9 veilforge-game: align 12 elements with tracker + Gin cleaver / Sumire scythe](https://github.com/Evol3/Veilforgev2/issues/9)
<EOF>