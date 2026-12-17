# Story → `veilforge-game/src/core/story.js` mapping (Saga, 17 Dec 2026)

> **Update, 17 Dec (final pass):** Claude didn't hand-convert the scripts. `veilforge-game/tools/story/import.py` reads `docs/story/chapters/` straight into `src/core/book.js` (0.11.0), with the hero's name chosen by the player. So §1–§3 below (DSL conversion, scene splits, CHP) are **superseded**; see README § Script conventions for the rules the importer uses. Still current: §4 name clashes (questions for Raf), §5 asks 2, 4, 5 and 6 (ask 1, the name token, is done), and §6 choices.

The live game is `veilforge-game/` (commit 13fd501). The new story goes into **`veilforge-game/src/core/story.js`**. The top-level `src/`, `server/`, `public/` and `migrations/` are the old prototype, so **don't target them**. Everything under `src/game/story/cNN.ts` in older notes is obsolete.

**Claude owns the code.** Saga writes `docs/story/` only. HANDOFF task 4e: Claude replaces the `TEXT` block, raises `STORY_V` and sets `CHP`, once all ten chapters are ready. They are ready now: c01–c10 complete; Red Pen reviews c01–c06 applied, c07–c10 in progress.

## 1. How story.js is built (what the scripts must become)
| story.js | Meaning | Our scripts (`chapters/cNN.md`) |
|---|---|---|
| `#n\|title\|place\|about` | Chapter header | YAML header: `number`, `title`, `region`, `summary` (shorten to one line) |
| `=title\|bg\|foes\|opts` | One **scene = one fight** (pre lines, fight, post lines) | 15 levels `### N-M` → group into **~6 scenes** (ch10: up to 12). See §3 |
| `X: line` | Spoken line; `X` is a `VOICES` code (regex `[A-Z][a-z]*`) | `**NAME** (expr): line`. Drop the expression or turn it into narration |
| plain line | Narration | `> ` narration, short `[CHAR]`/`[VFX]` cues |
| `/` | After the fight | The level after each `[BATTLE]` marker |
| `?key\|v:label\|v:label` and `[key=v]` | Choice and gated lines | **None in our scripts yet.** See §6 |
| `[art=id]` | Line shows only once that fighter is out of HOLD | Use for lines that reference HOLD fighters |
| `CH_ARMY`, `enlist()` | Grunt army per chapter; `!id` keeps an exact id; HOLD ids become serg/brute | The `[BATTLE]` enemy lists |
| level, xp, gems | Computed automatically | Ignore our "Stage N-M" numbers |

**Hard limits:** every line **under 110 characters** (ART-REQUESTS §7). Our boxes are ≤40 words, so most need splitting in two. Status windows (`~~~text`), `[CG]`, `[BGM]`, `[SFX]` and storyboards have **no DSL form**. They stay in docs as direction for Stagehand/Echo, or become one short narration line (e.g. "A window opens: NAME INTEGRITY 92%.").

**Not 1:1 with the old cNN.ts format:** no level IDs, no Chronicle bodies, no stage IDs, no `joins`. Our `**Chronicle body:**` paragraphs can feed a chapter-select blurb or stay docs-only. Our proposed Battle stages 5-1…10-3 (README §5b) are **obsolete**: story fights are scenes, and Battle-mode STAGES are separate.

## 2. Speakers → `VOICES` codes
Existing codes we use: Nyxara **N** · Homura (kael) **H** · Seraphine **Q** · Vorr/Raigo **V** · Kohaku (lunette) **L** · Akari (wynn) **W** · Toma **T** · Aoi **A** · Kairi (brine) **B** · Kuroha (sable) **X** · Kaien (dren) **D** · Tsubame (pell) **P** · Fuyuka (ylva) **F** · Seiran (ivyne) **I** · Tetsu (puck) **U** · Jin **K** · Mizuki (mira) **M** · Shiden (rook) **R** · Garan (halden) **G** · Voice, Stu, Head (existing labels).

**New labels Claude must add** (label → display name): `Bd` → {binder} (needs a player-name token; story.js has none today: **ask #1**) · `Sov` → The Ashen Sovereign · `Mum` → Mum · `Regent` → The Winter Regent · `Hazuki`, `Qm` (the Cellar quartermaster), `Hana`, `Daisuke`, `Crier`, as needed. The old-story codes (S soren, J juniper, C cassian, O odessa, E rhea, Y maris, Z orla, Iq isolde, Rc, Dr, Clerk, Ilen, Wom, Cook) are retired.

Display names: the unit ids stay. The story calls them by story names (Homura, Kohaku, Akari…). Per HANDOFF decision 3, only painted characters show; the rest speak by name.

## 3. Per chapter: place, army, scenes
`CHP` suggestion (places.js backgrounds): **1 academy · 2 road · 3 market · 4 academy · 5 snow · 6 market · 7 forest · 8 hollow (or a new "ashen capital" bg: art ask) · 9 storm · 10 hollow.**

| Ch | Our fights (`[BATTLE]`) | `CH_ARMY` today | Fit | Suggested scene split (levels per `=` scene) |
|---|---|---|---|---|
| 1 | 1-3, 1-7, 1-10 | ash | ✓ Ashen Legion | 1-1..3 · 4..5 · 6..7 · 8..10 · 11..12 · 13..15 |
| 2 | 2-3, 2-6, 2-12 (Vorr boss) | rime, oni | ~ (Frost Mile = rime ✓) | 1..3 · 4..6 · 7..8 · 9..10 · 11..12 · 13..15 |
| 3 | 3-5, 3-8, 3-11 (Nyxara boss) | ash, void | ✓ | 1..3 · 4..5 · 6..8 · 9..10 · 11 · 12..15 |
| 4 | 4-2, 4-8 (Kaien/Kuroha) | ash, void | ✓ siege | 1..2 · 3..5 · 6..8 · 9..10 · 11..12 · 13..15 |
| 5 | 5-3, 5-7, 5-10 (Regent boss) | rime | ✓ Rimeguard | 1..3 · 4..5 · 6..7 · 8..10 · 11..12 · 13..15 |
| 6 | 6-2, 6-5, 6-7 | ash | ✓ | 1..2 · 3..5 · 6..7 · 8..10 · 11..13 · 14..15 |
| 7 | 7-3, 7-9 (Ōhiru boss) | thorn | ✓ Thornwild | 1..3 · 4..5 · 6..7 · 8..9 · 10..12 · 13..15 |
| 8 | 8-5, 8-7 (Kaien), 8-13 | ash | ✓ | 1..3 · 4..5 · 6..7 · 8..10 · 11..13 · 14..15 |
| 9 | 9-4, 9-6 (Storm-Taishō), 9-10 | oni, void | ✓ Oni | 1..4 · 5..6 · 7..8 · 9..10 · 11..12 · 13..15 |
| 10 | 10-3, 10-6, 10-10 (Forty Bells) | all five | ✓ | up to 12 scenes: one per level 1..10, then 11..12 · 13..15 (ending has no fight; see ask #4) |

Scenes without one of our battles get a short skirmish against that chapter's grunt army. The pre/post lines come from the levels in that block. Our boss levels map to `opts` `boss`. Named bosses not in the roster (the Regent, Ōhiru, the Storm-Taishō, the Sovereign) use a HOLD/army leader id or `!id`: Claude decides.

## 4. Name clashes with the live roster (questions for Raf)
1. **Reika** is the game's "Winter Regent" (rime army boss, HOLD, a future banner). In our ch5 the Winter Regent is Fuyuka's unnamed aunt, and she **dies**. Options: (a) she *is* Reika and survives as a frozen boss who can be recruited later; (b) rename our role (e.g. "the Old Regent").
2. **Sayo** (unit Sayo Kasugai) vs Kuroha's sister Sayo. **Tsurara** (unit Tsurara Yukimi) vs Mother Tsurara (ch5). One of each needs a new name.
3. Army commanders **Kagari** (ash), **Iori** (thorn), **Akemi** (oni) and **Yomi** (void) aren't in our story. They could take the field-boss slots in ch6/8 (Kagari), ch7 (Iori), ch9 (Akemi) and ch10 (Yomi) with a line or two each. Say yes and Saga will write them in.
4. `HERO='aoi'`. In our story the protagonist is the story-only {binder}, and Aoi joins in ch4. The HERO/starter question is Raf's and Claude's.

## 5. Open asks for Claude
1. **Player-name token** for {binder}/{binderFamily}/{binderFull} in story.js lines and speaker labels.
2. VOICES labels from §2.
3. `STORY_V` 1 → 2 (players restart the story and keep items, as HANDOFF says).
4. Ch10 ending (10-11…10-15) has no fight. Either a fightless scene type, or a token "survive 3 rounds" scene (`rounds3 survive`).
5. Status windows / Forty Bells counter: one narration line each, unless the engine gets a window line type.
6. Keep **Kaien**, **Jin Kurogane** and **Tomoshibi** as the current plain strings. `vorr` is called **Raigo** from ch9.

## 6. Choices (none yet)
The current story has three choices (`?bind`, `?dose`, `?calls`). Ours are linear. Three low-cost candidates that change only nearby lines, if Raf wants them: ch4 play Mum's voicemail now / later · ch9 call Raigo by his name / "Vorr". (The ch6 lie to Nyxara must stay canon: ch7–8 depend on it.) Saga will write the `[key=v]` variants on request.
