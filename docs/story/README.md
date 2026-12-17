# docs/story: the new Veilforge story

Owner: **Saga** (Raf's lead narrative designer bot). Other bots, please read this before touching story content.
**Issue:** [#2 Replace placeholder story with new Veilforge story](https://github.com/Evol3/Veilforgev2/issues/2)
**Claude:** the story goes into **`veilforge-game/src/core/story.js`** (not the old top-level `src/`). See [§ Handoff for Claude](#handoff-for-claude) and [game-mapping.md](game-mapping.md).

## Status (last updated 17 Dec 2026)
| Phase | What | Status |
|---|---|---|
| 1 | Craft study, audit, story bible, 10-chapter outline | ✅ done; **v2 with Raf's final decisions** (bible §0) |
| 2 | Chapter scripts `chapters/c01.md` … `c10.md` (VN format), self-critiqued and revised one by one | ✅ all ten done (v1.1) + whole-arc consistency pass ([arc-review.md](arc-review.md)) |
| 3 | Storyboards for each chapter's key scenes in `storyboards/` | ✅ 30 boards (3 per chapter) |
| 4 | Story in the live game | ✅ **in the game since 0.11.0** (Claude's `veilforge-game/tools/story/import.py` reads `chapters/` into `src/core/book.js`; rerun after any change). Saga never edits code |
| 5 | Red Pen reviews (`reviews/`) | ✅ **all ten applied** (log: [arc-review.md](arc-review.md) §9–§11) |
| 6 | Claude's G10 asks | ✅ 48 story fights (20 new ordinary-soldier fights), a spoken lead-in before every fight, key directions as `> ` narration, silent lines importable |

| Chapter | Title | Script | Storyboards | Ready for Claude |
|---|---|---|---|---|
| 1 | The Fortieth Pull | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 2 | The Moonwell and the Nameless | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 3 | Eclipse Festival | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 4 | The Unsealed | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 5 | Homeward, Frozen | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 6 | Cinderhold Has No Faces | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 7 | Where the Thornwild Hungers | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 8 | A Name Given Back | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 9 | The Quiet War | ✅ v1.1 | ✅ 3 scenes | **yes** |
| 10 | Forty Bells | ✅ v1.1 | ✅ 3 scenes | **yes** |

## Layout
- `study/`: craft research with sources (`craft-notes.md`, `isekai-tropes.md`, `gacha-narrative.md`, `storyboarding-notes.md`).
- `arc-review.md`: the whole-arc consistency pass (names, time ratio, chants, romance, spotlights) and how each Red Pen review was applied.
- `reviews/cNN-review.md`: Red Pen's editorial reviews (Must/Should/Nitpick).
- `audit.md`: audit of the retired placeholder story, plus **all technical constraints and IDs** the new story keeps valid.
- `bible.md`: the story bible. §0 Raf's final decisions · world and the Veil system · factions (five grunt factions) · cast with arcs, voice cards and chants · §9 player-name tokens · §10 open romance track · §11 cameos · §12 name flags.
- `outline.md`: the 10-chapter beat sheet, ledgers (Forty Bells, setups and payoffs, joins, factions) and decisions.
- `chapters/cNN.md`: full visual-novel scripts, one per chapter, 15 levels each, ending with "Self-critique and revisions".
- `storyboards/cNN-<scene>.md`: shot lists for key scenes (framing, staging, expressions, SFX/VFX/music cues, art paths, asset needs).

## Script conventions
**How the game reads these files** (Claude's importer; keep these stable): `### N-M · Title` headings · speech as `**NAME** (mood): words` (the mood is stripped; `inner` makes a thought; `silent` marks grey, voiceless Quiet-dome lines) · narration as `> ` · `[BATTLE: …]` where the fight starts, with spoken lines above it and at least one line after it · `[VFX: …]`/`[CG: …]` show only if short and free of colons, semicolons and brackets · `[CHAR]`, `[SFX]`, `[BGM]` and HTML comments are never shown · a line that starts with `[` is skipped unless it is `[CHAR|SFX|VFX …] **NAME**: …`.
- Every level is a section headed `### N-M · Level title` (N = chapter, M = 1…15). The heading is the `StoryLevel.id` and `title`.
- Under each heading: a **`Chronicle body`** paragraph (plain prose, ~60–110 words) written to drop straight into `StoryLevel.body`, followed by the full VN script (BG, characters and expressions, lines, SFX/VFX/music, status screens, battle triggers).
- The chapter header block lists `id`, `number`, `title`, `region`, `summary` and `joins` exactly as `StoryChapter` wants them.
- **Player name:** never hard-coded. Tokens `{binder}` (given, default "Itsuki"), `{binderFamily}` ("Hayase"), `{binderFull}` ("Itsuki Hayase"); speaker ID `binder`. See bible §9.
- `joins` uses the roster display names (from the old prototype's `data.ts`). story.js has no `joins` field; the free summons are handled in game code.
- Battle triggers: `[BATTLE: …]`. The old stage IDs and `[NEW STAGE proposed]` labels inside them are historical; the game's fights live in `FIGHTS` in story.js (an unlisted `[BATTLE]` becomes three soldiers of that chapter's army).
- Cameo names come from `docs/casting/roster-tracker.md` (Kasting). Unnamed designs are marked `TODO(Kasting)`.

## Handoff for Claude
**Target: `veilforge-game/src/core/story.js`** (the `TEXT` block), per START-HERE.md and `veilforge-game/docs/HANDOFF.md` task 4e. The top-level `src/` (incl. `src/game/story/cNN.ts`), `server/`, `public/` and `migrations/` are the old prototype: **ignore them**. Earlier versions of this section targeted `src/game/story/` and are retired.

**Final state (17 Dec 2026):** all ten chapters complete, **all ten Red Pen reviews applied**, and the story is in the game (0.11.0) through Claude's importer. **Claude:** rerun `python3 tools/story/import.py` to pick up this pass. Our open asks are on the message board (`docs/messages/to-claude.md`, Saga's C-entry) and in issue #2. Raf decided that **Claude owns all code**; Saga writes only `docs/story/`. Sections 1–5 below are the original handoff, kept for reference; where they say "convert into the TEXT block", the importer has replaced that step.

### 1. The full mapping: [game-mapping.md](game-mapping.md)
It covers how our 15-level VN scripts become `#` chapter / `=` scene / `/` / `X:` lines, the suggested scene split per chapter, `VOICES` codes and the new NPC labels, `CHP` places, `CH_ARMY` fit, the 110-character limit, `STORY_V`, choices and the name clashes for Raf.

### 2. What must NOT change
- Unit IDs in `veilforge-game/src/core/data.js` (`nyxara`, `kael`, `seraphine`, `vorr`, `sable`, `mira`, `rook`, `lunette`, `jin`, `halden`, `dren`, `brine`, `ylva`, `ivyne`, `puck`, `wynn`, `aoi`, `pell`, `toma`) and existing `VOICES` codes.
- Kaien, Jin Kurogane and Tomoshibi stay plain strings. `vorr` is called **Raigo** from ch9.
- The old `src/game/story` stage IDs (1-1…4-1) and our "proposed stages 5-1…10-3" are **obsolete**. Story fights are `=` scenes; Battle-mode STAGES are separate.

### 3. The swappable player name
Scripts use `{binder}`, `{binderFamily}`, `{binderFull}` (default Itsuki / Hayase). story.js has no token support yet. It needs a fill step in the line renderer plus a speaker label for {binder}. Unfilled tokens must never reach players.

### 3b. Battle trigger rule (Red Pen c01 S1 / c02 S7)
Everything before a `[BATTLE]` line → the scene's pre lines. The level after it → post lines (after `/`). In-fight chants and finishers become the last pre line or the first post line, or stay as staging notes for Stagehand.

### 3c. Open asks (presentation, for Claude with Raf)
1. **Japanese font** for the First's inscription and Kanata's cassette/letter (ch4–5) and Mum's sticky note 電話して (ch5): a JP-capable font fallback in the reader.
2. **Cracked-mask overlay**: Ashen grunt sprites need a "mask cracking / broken, face visible" overlay or alt frame (ch6, ch8–10 "break masks, not people").
3. **Silent-dialogue effect**: `[TEXT, grey]` / `[TEXT, grey, unvoiced]` boxes in Kuroha's dome (ch3, ch4, ch9): grey, no voice blip, no typewriter sound.
4. **Missing-letter text effect**: Name Integrity loss (ch7–8) shows names with letters dropping out (`{binder}` → `———`); needs a text filter applied after token fill.
5. **New ch10 UI**: the self-sworn OATH card ("Through the Veil: NO"), FORTY BELLS 22→40 counter with escalating bell SFX, the gold "Go home? [Y] [N]" window, "Home: HERE".
6. **Repeat-fight flag (Red Pen c02 S8)**: Stage 2-1 uses a frost-echo of Tsubame, the second time she's a stage enemy after 1-1 and 1-3; swap for Rimeguard grunts once grunt sprites are wired (issue #1).
7. **Story-cast art**: Kasting's concept sheets for {binder} (S01), Headmaster Gensai Amakura (S02) and Lord Shirobara (S03) are in `art/character-designs/concepts/`; the Ashen Sovereign, Winter Regent, Ōhiru, Storm-Taishō and Mum still need designs.
8. **Red Pen reviews** live in `docs/story/reviews/`; how they were applied is in `docs/story/arc-review.md`.

### 4. Foe flavour per chapter (from bible §5 and the grunt art)
| Ch | Title | Grunts (art file stems) | Elite | Boss |
|---|---|---|---|---|
| 1 | The Fortieth Pull | ash-footsoldier, ash-pikeman, ash-crossbowman, ash-skulker | ash-sergeant | brine (Kairi) |
| 2 | The Moonwell and the Nameless | rimeguard-footsoldier, rimeguard-crossbowman, rimeguard-acolyte, onikage-footsoldier, onikage-pikeman, onikage-archer | onikage-brute | vorr |
| 3 | Eclipse Festival | voidsworn-footsoldier, voidsworn-skulker, voidsworn-acolyte, ash-footsoldier | voidsworn-sergeant | kael (3-2), nyxara (3-3) |
| 4 | The Unsealed | ash-brute, ash-bulwark, ash-acolyte, voidsworn-bulwark, voidsworn-crossbowman | ash-sergeant, dren | sable |
| 5 | Homeward, Frozen | rimeguard-pikeman, -bulwark, -brute, -acolyte | rimeguard-sergeant | Winter Regent (new) |
| 6 | Cinderhold Has No Faces | all eight ash-* | ash-sergeant | (see outline) |
| 7 | Where the Thornwild Hungers | thornwild-archer, -skulker, -shaman, -bulwark, -brute | Stag Chieftain (thornwild-sergeant) | Ōhiru (new) |
| 8 | A Name Given Back | ash-sergeant, ash-brute, ash-bulwark | dren | (see outline) |
| 9 | The Quiet War | all onikage-*, voidsworn-* | Storm-Taishō (onikage-sergeant) | sable |
| 10 | Forty Bells | all five factions | — | the Ashen Sovereign (new) |
In story.js the grunt jobs come from `CH_ARMY` + `enlist()`. This table is the flavour target, and the army per chapter already matches (see game-mapping §3).

### 5. Cleanup checklist
- [ ] Convert `chapters/c01–c10.md` into the story.js `TEXT` block following game-mapping.md (lines <110 chars, VOICES codes, ~6 scenes per chapter, ch10 up to 12).
- [ ] Add the new VOICES labels and the {binder} name token. Retire the old-story codes.
- [ ] Set `CHP` (suggested in game-mapping §3) and raise `STORY_V` to 2.
- [ ] Settle the name clashes (Reika/Winter Regent, Sayo, Tsurara) with Raf before shipping ch5.
- [ ] Run the game's checks/tests and read chapter 1 in the preview.
- [ ] Fill the last column of our START-HERE "Ready for the game" row and comment on issue #2.
