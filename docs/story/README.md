# docs/story: the new Veilforge story

Owner: **Saga** (Raf's lead narrative designer bot). Other bots, please read this before touching story content.
**Issue:** [#2 Replace placeholder story with new Veilforge story](https://github.com/Evol3/Veilforgev2/issues/2)
**Claude: the handoff for replacing the `src/` story is in [§ Handoff for Claude](#handoff-for-claude) below and in the GitHub issue "Replace placeholder story with new Veilforge story (docs/story)".**

## Status (last updated 17 Dec 2026)
| Phase | What | Status |
|---|---|---|
| 1 | Craft study, audit, story bible, 10-chapter outline | ✅ done; **v2 with Raf's final decisions** (bible §0) |
| 2 | Chapter scripts `chapters/c01.md` … `c10.md` (VN format), self-critiqued and revised one by one | ✅ all ten done (v1.1) + whole-arc consistency pass ([arc-review.md](arc-review.md)) |
| 3 | Storyboards for each chapter's key scenes in `storyboards/` | ✅ 30 boards (3 per chapter) |
| 4 | Replace `src/game/story/c01–c10.ts` with the new story | **Claude** (Saga never edits `src/`) |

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
- Every level is a section headed `### N-M · Level title` (N = chapter, M = 1…15). The heading is the `StoryLevel.id` and `title`.
- Under each heading: a **`Chronicle body`** paragraph (plain prose, ~60–110 words) written to drop straight into `StoryLevel.body`, followed by the full VN script (BG, characters and expressions, lines, SFX/VFX/music, status screens, battle triggers).
- The chapter header block lists `id`, `number`, `title`, `region`, `summary` and `joins` exactly as `StoryChapter` wants them.
- **Player name:** never hard-coded. Tokens `{binder}` (given, default "Itsuki"), `{binderFamily}` ("Hayase"), `{binderFull}` ("Itsuki Hayase"); speaker ID `binder`. See bible §9.
- `joins` uses exact `UNITS[].name` display spelling from `src/game/data.ts`.
- Battle triggers name the existing stage IDs (`1-1` … `4-1`) or mark `[NEW STAGE proposed]` for Claude.
- Cameo names come from `docs/casting/roster-tracker.md` (Kasting). Unnamed designs are marked `TODO(Kasting)`.

## Handoff for Claude
Raf decided (17 Dec 2026) that **Claude owns all code changes**. Saga writes the story only in `docs/story/`. Chapters land progressively; Saga comments on the GitHub issue as each batch is done and updates the table above. **You can work chapter by chapter** (each chapter is self-contained once its row says "Ready for Claude: yes"), or wait for all ten. Please don't ship a mix of old and new chapters to players: either keep the old `cNN.ts` until all ten are ready, or gate the Chronicle.

### 1. Obsolete files and what replaces them
| Obsolete (retired placeholder) | Replace with |
|---|---|
| `src/game/story/c01.ts` … `c10.ts` (Soren Hale, Vesper/Caldera war) | `docs/story/chapters/c01.md` … `c10.md`: `cNN.md` → `cNN.ts`. Use the header block for `id`, `number`, `title`, `region`, `summary`, `joins`, and each `### N-M · Title` + its **Chronicle body** for `levels[]`. |
| `src/game/story/index.ts` | keep as is (imports and `STORY` order unchanged) |
| `src/game/story/types.ts` | **no change needed.** Optional: add `speaker`/`lines` later if the Chronicle becomes a VN reader; not required. |
| `src/game/chronicle.ts` (`CHRONICLE`, `CHAPTERS`; nothing imports it) | retire, or rewrite from bible §6 cast |
| `src/components/veil/chronicle.tsx` header (lines ~18–22: "Vesper", "One side of the war", "Soren Hale tells it. Caldera is the other continent…") | kicker **"Tomoshibi"** (or "The Seamlands"); title **"The Fortieth Pull"** or "Chronicle of the Binder"; blurb: *"{binder}, a burned-out tester from Tokyo, was the fortieth pull. Ten chapters of the Binder's story."* (fill the token) |
| `src/components/veil/home.tsx` line ~86: `title="Vesper’s war"` | e.g. `title="The Binder's story"` |
| `src/game/casting/story.ts`: entries `soren`, `juniper`, `lette`, `odessa`, `cassian`, `maris`, `orla`, `rhea`, `isolde` (and the old-world lore in the rest) | remove those nine; rewrite remaining entries' lore from bible §6; add story-only cast if wanted: the Ashen Sovereign, Headmaster Gensai Amakura, the Winter Regent, Ōhiru the Sleeve God, the Storm-Taishō |
| `src/game/casting/foes.ts`: `FOES` (`g-echo`, `g-thin`, `g-quiet`, `g-marine`, `g-boat`, `g-beast`, `g-ash`, `g-shield`, `g-pike`, `g-stitch`, `g-signal`, `g-oar`, all `e-*`, `b-clerk`) and `CHAPTER_USE` (old titles, bosses maris/orla/rhea/isolde/cassian) | grunts from the five art factions (`art/character-designs/grunts/`), table below |
| `src/game/casting/batch-b.ts` … `batch-e.ts` (side fighters tied to Vesper / Caldera / the winter road) | strip the Vesper and Caldera references or retire; the new world's zones are Heartland, Dead Moon, Ember Throne, Thornwild, Rimeguard North, Onikage Isles, Earthborn (Kasting's tracker) |

### 2. Old-world references to remove (confirm with grep)
`grep -rnE "Soren|Vesper|Caldera|Sundering|Juniper|Cassian|Lette|Odessa|Maris|Orla|Rhea|Isolde|b-clerk" src`
Found on 17 Dec 2026 in: `src/game/story/c01–c10.ts`, `src/components/veil/chronicle.tsx`, `src/components/veil/home.tsx`, `src/game/casting/story.ts`, `foes.ts`, `batch-b.ts`, `batch-c.ts`, `batch-d.ts`, `batch-e.ts`. **Vesper is renamed Tomoshibi**; the rest are gone from the new story.

### 3. What must NOT change
- Chapter IDs `"1"`…`"10"`, `number` 1…10, 15 levels each with IDs `"N-1"`…`"N-15"` in order (the reader keys on `level.id`).
- **Stage IDs** `1-1`, `1-2`, `1-3`, `2-1`, `2-2`, `2-3`, `3-1`, `3-2`, `3-3`, `4-1` (save key `veilforge-save-v1` stores clears by stage id). Their names, chapters and enemies already fit the new story.
- Unit IDs in `data.ts` (`nyxara`, `kael`, `seraphine`, `vorr`, `sable`, `mira`, `rook`, `lunette`, `jin`, `halden`, `dren`, `brine`, `ylva`, `ivyne`, `puck`, `wynn`, `aoi`, `pell`, `toma`).
- `StoryChapter` / `StoryLevel` shapes.

### 4. The swappable player name
Bodies and summaries contain `{binder}`, `{binderFamily}` and `{binderFull}`. Please add a profile name (default Itsuki / Hayase), a rename UI, and a fill helper used wherever story text is rendered (Chronicle list, chapter view). Unfilled tokens must never show to players.

### 5b. Proposed new stages (chapters 5–10, for Claude to add or map)
| Proposed ID | Title | Enemies / boss | Chapter level |
|---|---|---|---|
| 5-1 | Drowned Deck | Mizuki (mira) boss; drowned-sailor hazards | 5-3 |
| 5-2 | Rime March | Rimeguard pikeman, bulwark, brute, acolyte, sergeant (elite) | 5-7 |
| 5-3 | The Winter Regent | Winter Regent (story-cast boss) + Rimeguard adds | 5-10 |
| 6-1 | Rooftop Saint | Shiden (rook) boss | 6-2 |
| 6-2 | Ash Tithe Line | Ashen footsoldier, pikeman, crossbowman, skulker, bulwark | 6-5 |
| 6-3 | Mask Break | Ashen sergeant (elite), brute, acolyte, footsoldiers | 6-7 |
| 7-1 | Path-Eater | Thornwild archer, skulker, shaman, bulwark, brute; hazard: the path shifts every two turns | 7-3 |
| 7-2 | Stag Chieftain | the Stag Chieftain (thornwild-sergeant elite); guests Wakaba Espina, Chikage Hacha | 7-3 |
| 7-3 | Ōhiru | Ōhiru, the Sleeve God (story-cast boss) + Thornwild shaman, brute adds; [Swallow] drags a unit each turn; cutscene at 30% | 7-9 |
| 8-1 | Throne Gate | Ashen sergeant (elite), brute, bulwark; students as guest shield units | 8-5 |
| 8-2 | Inner Stair | Kaien (dren) boss; Aoi focus unit; cutscene at 40% | 8-7 |
| 8-3 | Breakout | Ashen sergeant (elite), brute, bulwark, footsoldier waves; win = reach the breach | 8-13 |
| 9-1 | Stormgate | Onikage samurai, spearman, archer, skulker, bulwark; guests Yaeko Kitō, Ageha Sumizome | 9-4 |
| 9-2 | The Storm-Taishō | the Storm-Taishō (onikage-sergeant elite boss); Jin focus; cutscene at 15% | 9-6 |
| 9-3 | The Quiet | Kuroha (sable) boss + Voidsworn bulwark, crossbowman, acolyte, elite; dome silences Veil Arts; guest Akira Desertrix joins mid-fight; cutscene at 20% | 9-10 |
| 10-1 | The Hollow Moon | all five factions: Ashen sergeant, ash-frozen Rimeguard pikeman, Onikage loyalist samurai, Thornwild brute, Voidsworn bulwark and acolyte | 10-3 |
| 10-2 | Ashen Coronation | the Ashen Sovereign (story-cast boss, phase 1); unwinnable: one unit "crowned" per turn; cutscene after turn 6 | 10-6 |
| 10-3 | Forty Bells | the Ashen Sovereign and the Loom (final boss); whole roster; Oath Eclipse party gauge; evolved arias unlocked | 10-10 |

These IDs don't exist in `src/` yet. If new stages can't be added, every "[NEW STAGE proposed]" battle can run as a story-only fight; the scripts still read correctly.

### 5c. Battle trigger rule (answers Red Pen c01 S1 / c02 S7)
A `[BATTLE]` line marks where the stage is fought. Everything above it in the level is the pre-battle scene. Script lines after it that show the fight (chants, finishers, "at X% HP" moments named in its `narrative:` field) are the battle's in-fight cutscenes and play as the stage's finisher cinematic or phase trigger. In a text-only Chronicle, read them as the battle's narration. Triggers were deliberately not moved.

### 5d. Open asks (presentation, for Claude with Raf)
1. **Japanese font** for the First's inscription and Kanata's cassette/letter (ch4–5) and Mum's sticky note 電話して (ch5): a JP-capable font fallback in the reader.
2. **Cracked-mask overlay**: Ashen grunt sprites need a "mask cracking / broken, face visible" overlay or alt frame (ch6, ch8–10 "break masks, not people").
3. **Silent-dialogue effect**: `[TEXT, grey]` / `[TEXT, grey, unvoiced]` boxes in Kuroha's dome (ch3, ch4, ch9): grey, no voice blip, no typewriter sound.
4. **Missing-letter text effect**: Name Integrity loss (ch7–8) shows names with letters dropping out (`{binder}` → `———`); needs a text filter applied after token fill.
5. **New ch10 UI**: the self-sworn OATH card ("Through the Veil: NO"), FORTY BELLS 22→40 counter with escalating bell SFX, the gold "Go home? [Y] [N]" window, "Home: HERE".
6. **Repeat-fight flag (Red Pen c02 S8)**: Stage 2-1 uses a frost-echo of Tsubame, the second time she's a stage enemy after 1-1 and 1-3; swap for Rimeguard grunts once grunt sprites are wired (issue #1).
7. **Story-cast art**: Kasting's concept sheets for {binder} (S01), Headmaster Gensai Amakura (S02) and Lord Shirobara (S03) are in `art/character-designs/concepts/`; the Ashen Sovereign, Winter Regent, Ōhiru, Storm-Taishō and Mum still need designs.
8. **Red Pen reviews** live in `docs/story/reviews/`; how they were applied is in `docs/story/arc-review.md`.

### 5. Proposed foe table (from bible §5 and the grunt art)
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
Chapters 5–10 have no battle stages yet; §5b lists all twelve proposed stages (5-1…10-3). Adding stages is Claude's call with Raf.

### 6. Cleanup checklist
- [ ] Convert each ready `chapters/cNN.md` into `src/game/story/cNN.ts` (same shape, IDs `N-1`…`N-15`, Chronicle bodies, `joins` as display names).
- [ ] Add the player-name profile field, rename UI and token fill helper; verify no raw `{binder…}` reaches the screen.
- [ ] Rewrite the Chronicle header in `chronicle.tsx` and the home row title in `home.tsx`.
- [ ] Retire or rewrite `src/game/chronicle.ts`.
- [ ] Remove the nine retired story-cast entries from `casting/story.ts`; refresh remaining lore from bible §6.
- [ ] Replace `FOES` / `CHAPTER_USE` in `casting/foes.ts` with the five-faction table; keep `foeById`.
- [ ] Strip Vesper/Caldera lore from `casting/batch-b…e.ts`.
- [ ] Grep shows no old-world names left (command above).
- [ ] `npm run typecheck`, `npm test`, `npm run lint` pass; open the Chronicle in the preview and read chapter 1.
- [ ] Optional: stages for ch5–10; ally-as-enemy slots swapped for grunts once issue #1 (grunt sprites) is wired.
- [ ] Comment on the issue when done.
