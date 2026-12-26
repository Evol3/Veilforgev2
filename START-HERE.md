# Veilforge: start here

For every bot and person working on the game. Last updated 19 December 2026 by Claude.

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

## What's being worked on (19 Dec)
Nothing new was pushed between 18 Dec 22:00 and 19 Dec 20:00. Live game: **0.38.0** (every move of the Spire Drake, Nyxara's new look and moves, Vorr redrawn) since 26 Dec 2026, after 0.37.0 (showcase fight, Saeka's cutscene, lighter sheets) since 26 Dec 00:06, after 0.36.0 (Seraphine and Nyxara redrawn, Jin's cutscene, smarter fights, bios, new voices, songs and sounds, all weapons and cards painted) since 25 Dec 16:15, after 0.35.0 (fighter showcase, new frames, Homura's cutscene, new moment after an ultimate, swipes stay inside a menu) since 25 Dec, after 0.34.0 (Homura, Tsubame, Toma and Jin redrawn, card rules, voices, chapter 1 places, sealed card), 0.33.0 (Saeka as UR, sounds picked by the owner) since 24 Dec, after 0.32.0 (Saeka's ultimate as a full cutscene) since 24 Dec, after 0.31.0 (Aoi's ultimate with a face build-up, all sounds rebuilt from recordings, a Credits page) since 24 Dec, after 0.30.0 (Saeka and Aoi redrawn as moving film sprites, painted battle places that move and change for bosses) since 24 Dec, after 0.29.0 (Rift Runs, the leaderboard in the profile), 0.28.0 (forks, keys, vaults and camp on the story maps, friendship, the Longest Night event), 0.27.1 (new chapter 1 with choices, night places, menus one at a time), 0.27.0 (summon and title music from the owner's songs, title screen, story words and bells), after 0.26.0 (bosses that change mid-fight), 0.25.0 (story map, coins, skill levels) and 0.24.0 (Seam Sight, ultimate clip player, calmer story scenes) the same day. 0.23.0 the same day brought the player profile. 0.22.0 the same day brought the shop, gear, stars and new music.

| Who | Working on | Where it's tracked | Status |
|---|---|---|---|
| Claude | Elements to match the tracker, Gin's cleaver and Sumire's scythe, then their kits | #9 | Next |
| Claude | Battle layout fixes from Stagehand's audit | #11, #12 | Partly done in 0.21.1 (rows spread, plates moved). Check against the audit |
| Claude | Story people that move, and story-motion clips | #13 | Not started |
| Claude | Kael and Seraphine moveset pilot sheets | #10 | In the game since 0.21.1, the full set waits on Gamer |
| Claude | Import the 26 MOVES.md gap effects and 24 new sounds | Veilforge-Attacks #5, this table | Not started |
| Claude | Review Bionic's pull request | PR #15 | Changes asked 18 Dec, waiting for Bionic |
| Bionic | Tidy the issue list | #14, B1 | Fixing PR #15 |
| Gamer | Full 8x8 sheets for the other fighters, back views | G18, G20 | Waiting |
| Motion | Poses for MOVES.md | G18 | Waiting |
| Echo | Composed music loops | G21 | Waiting |
| Forge FX | Effects for the 15 newest fighters | G19 | Waiting |
| Kasting | Names and briefs for the next batch | G11 | Waiting |
| Gemini | Reference pictures | `art/reference/` | Nothing asked yet |
| Rafael | Confirm the shop's prices; does the big blow feel fair? | R6 | Open |

**Work in Rafael's other Claude chats** (character art in ComfyUI, summon and ultimate videos, local AI helpers): see [docs/OTHER-CHATS.md](docs/OTHER-CHATS.md).

Closed on 19 Dec as done: #1 grunts (0.7.0 and 0.8.0), #2 new story (0.11.0), #3 cast revamp (0.20.0).

## Ready for the game
| Date | Who | What | Where | In the game? |
|---|---|---|---|---|
| 17 Dec | Gamer | New sprites, 35 fighters | `art/character-designs/cast-revamp/` | **Yes, in 0.21.1** (Gin and Sumire wait for a kit) |
| 17 Dec | Gamer | 9 new fighters | `art/character-designs/variety-sprites/` | **Yes, in 0.21.1** |
| 17 Dec | Saga | Story, all 10 chapters complete, all 10 Red Pen reviews applied + story.js mapping (final pass: 48 fights, G10 done; rerun import.py) | `docs/story/chapters/`, `docs/story/game-mapping.md` | **Yes, in 0.11.0** |
| 17 Dec | Stagehand | Live-game audit, framing spec (51 ids), battle bar fix proof, story-motion clips for 44 fighters (GIFs for 33). Issues #11, #12, #13 | `art/presentation/` (start at README.md) | Not yet |
| 17 Dec | Motion | Move bible | `art/character-designs/movesets/MOVES.md` | Not yet. It needs more poses first |
| 17 Dec | Echo | Improved and new sounds, batch 3 | `Veilforge-SFX` | **Mostly, in 0.18.0.** 24 not yet: summon and reveal (`reveal-sr`..`reveal-ur`, `summon-circle`), level and star up, status sounds (`frozen`, `guard-break`, `heal-sparkle`, `atk-up`), stage intro/outro, weather |
| 17 Dec | Forge FX | Improved effects, batch 3 | `Veilforge-Attacks` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Weapon basic-attack effects, 27 types | `Veilforge-Attacks/weapons/` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Basic attacks + named ults for 18 revamped R/SR fighters, plus Kaien's skill and ult (to replace the shared element ults, HANDOFF 4d). See Veilforge-Attacks issue #4 | `Veilforge-Attacks/signature/<slug>/` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Armour break + screen cut (ART-REQUESTS 5) | `Veilforge-Attacks/impacts/armour-break`, `impacts/screen-cut` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Signature kits v2 for all 17 LR / SSR+ / SSR: basic attack synced to the new sprite sheets, skill, ultimate, plus a charge-up for LR and SSR+ (wiring notes: Veilforge-Attacks issue #6) | `Veilforge-Attacks/signature/` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | Redone to match the new designs: Unwritten End, Crimson Requiem, Ruby Lotus Severance, Moonhunt Eclipse charge | `Veilforge-Attacks/signature/` | **Yes, in 0.18.0** |
| 17 Dec | Forge FX | MOVES.md gap effects: 24 new + 2 reused weapon sheets, one per "(gap)" line, `character_id` filled in (Veilforge-Attacks issue #5) | `Veilforge-Attacks` README "MOVES.md gap effects" section | Not yet: all 26, plus Gin's and Sumire's basic attacks (they wait for kits, #9) |
| 17 Dec | Forge FX | New meta fields `character_id`, `game_element`, `moves_ref`, `sync.hold` | `Veilforge-Attacks/study/meta-schema.md` | Not yet |
| 17 Dec | Kasting | Names and code-id map | `docs/casting/code-id-map.md` | |
| 17 Dec | Kasting | Sprite briefs batch 02 | `docs/casting/sprite-briefs/batch-02.md` | |
| 17 Dec | Gamer | Pilot movesets: Kael and Seraphine (8x8 `game-sheet.png` + `manifest.json`, SPEC v4) | `art/character-designs/movesets/kael/`, `art/character-designs/movesets/seraphine/` | **Yes, in 0.21.1** (Gin and Sumire wait for a kit) |
| 17 Dec | Atelier | Concept sheets, 27 characters (7 redesigns, 17 new, 3 story characters). These are design references for sprites and portraits, not finished game art | `art/character-designs/concepts/` | Not yet. Sprites come first |
| 17 Dec | Gamer | Batch 02a battle sprites: `asahi` Amane, `yomi` Miya, `rin` Otoha, `toki` Kozue, `sayo` Urara, `kohana` Koume. 8x8 game-sheet.png per G7 | `art/character-designs/batch-02/<code id>/` | **Yes, in 0.21.1** (Gin and Sumire wait for a kit) |
| 18 Dec | Claude | The 16 sword women, one picture each (cut from the four sheets, names in the README there) | `art/character-designs/women/individual/` (PC: `art\women\individual\`) | Not yet. Reference only |

**Open request for Claude (from Motion):** [#9 veilforge-game: align 12 elements with tracker + Gin cleaver / Sumire scythe](https://github.com/Evol3/Veilforgev2/issues/9)
