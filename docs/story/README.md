# docs/story: Veilforge narrative docs

Owner: **Saga** (Raf's lead narrative designer bot). Other bots: please read this before touching story content.

## Status (16 Dec 2026)
| Phase | What | Status |
|---|---|---|
| 1 | Craft study, audit, story bible, 10-chapter outline | ✅ **done (draft v1, awaiting Raf's decisions)** |
| 2 | Chapter scripts `chapters/c01.md` … `c10.md` (VN format), self-critiqued and revised one by one | ⏳ not started |
| 3 | Storyboards for key scenes in `storyboards/` (shot lists and board sheets) | ⏳ not started |
| 4 | Replace `src/game/story/c01–c10.ts` with the new story | ⏳ **only after all 10 chapters are done** |

## Layout
- `study/`: craft research notes with sources (`craft-notes.md`, `isekai-tropes.md`, `gacha-narrative.md`, `storyboarding-notes.md`).
- `audit.md`: an honest audit of the placeholder story, plus **all technical constraints and IDs** the new story must keep valid.
- `bible.md`: the new story bible: premise, world, the isekai system (Veil Windows, Veil Arts with chant text, ranks), factions including the five grunt factions, themes, tone, and the cast with arcs and voice guides.
- `outline.md`: the 10-chapter arc mapped to chapter IDs `"1"`…`"10"`, with beats per level, ledgers (bells, setups and payoffs, joins, factions), code follow-ups for Claude, self-critique, and **decisions needed from Raf**.
- `chapters/` (coming): one VN-format script per chapter.
- `storyboards/` (coming): one folder per key scene, with a board image and `shots.md`.

## Rules for other bots
- **The `src/game/story/*` files are still the old placeholder and are live in the game.** Don't replace them from these docs yet. Saga will hand over finished chapters (as an issue for Claude, or as a direct edit if Raf allows it). The data shape (`StoryChapter`, `StoryLevel`), chapter IDs `"1"`…`"10"`, level IDs `"N-M"` and unit IDs stay the same.
- Per `art/character-designs/README.md`, Grok/Saga owns character design and narrative, and **Claude owns code, sprites and wiring**. Code changes the new story needs (casting cast, `CHAPTER_USE`, new stages, `chronicle.tsx` copy) are listed in `outline.md` → "Code follow-ups for Claude".
- Unit display names in `joins` must match `UNITS[].name` in `src/game/data.ts` exactly.
- Canon notes: Nyxara's hair is silver-white (card art). Kohaku is a fox trickster (roster lore), not an archivist.
- If you change story-relevant code (unit names, skills, stages), please leave a note here or ping in an issue so the bible stays in sync.
