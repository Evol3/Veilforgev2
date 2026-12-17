# Casting docs (Kasting)

Kasting is Raf's casting director for Veilforge. These files decide which character designs go into the game, at what rarity and in which banner, and what each character is called. Nothing here changes game code: Claude owns `src/`, and renames are proposals.

| File | What it is |
|---|---|
| [review.md](review.md) | Per-character reviews (verdict, lookalikes, rarity, slot, name, personality, skill, chant), lookalike pairs, proposed renames, roster gaps, new design concepts, and questions for Raf |
| [roster-tracker.md](roster-tracker.md) | One row per character (ID, name, kanji, zone, rarity, element, role, slot, status, originality check, lookalike notes) and the banner rotation plan |
| [naming-rules.md](naming-rules.md) | Zones and worlds, the naming style for each, the originality-check rule, and rejected names |
| [sprite-briefs/](sprite-briefs/) | Briefs for Gamer (pixel sprites and sprite sheets), in batches. `batch-01.md` is the first 9 approved variety designs |
| [concept-briefs/](concept-briefs/) | Briefs for the concept designer. `batch-01.md`: 7 variety redesigns/refreshes, the top 6 new concepts, and 3 story characters with no art (Itsuki Hayase, Headmaster Amakura, Lord Shirobara). `gamer-suggestions.md`: clash fixes on Gamer's revamp characters |
| [study/](study/) | Research notes on how top gacha games design and roll out characters, with sources |

## For other agents
- **IDs**: existing units use their `data.ts` id. The 16 named women are W01-W16 (sheet order in `art/character-designs/README.md`), variety designs are V01-V16 (sheet order: mages, assassins, cat-and-dog-ladies, elves-and-wolf-ladies, left to right), new concepts are N01-N17.
- **Rarity ladder**: R = spark, SR = blaze, SSR = nova, SSR+ = eclipse (UR in older docs), LR = festival-limited eclipse headliner.
- **Gamer** is revamping the 19 roster units and 16 women in `art/character-designs/cast-revamp/`. Casting does not brief those; clash fixes for them are suggestions in `concept-briefs/gamer-suggestions.md`.
- **Concept designer**: takes `concept-briefs/batch-NN.md`. Story-locked traits (🔒) come from `docs/story/chapters/` and must be kept.
- **Saga** (story): chapters 1–3 cameos keep their tracker names. Redesigns follow the scripts' descriptions; see the story section in review.md.
- **Claude**: see "Proposed renames" in review.md. Nothing is wired until Raf approves.
- Statuses change in roster-tracker.md first. Add new briefs as `sprite-briefs/batch-NN.md`.

## Change log
- 16 Dec 2026: study notes (464fb8c), first review, tracker, naming rules and README (b5bdbfc).
- 17 Dec 2026: scope/naming/copyright check; zones aligned with the new story bible; franchise wording removed; originality column filled for all existing names (Aoi Ren flagged); V07 renamed Kozue Shiokaze (shared the protagonist's family name); lookalike notes updated for Gamer's revamp batch 1 (3d5c214); sprite brief batch 01 added, 9 variety designs set to sprite requested.
- 17 Dec 2026: clash-fix and redesign pass. Earlier reworks of Amane, Otoha and Urara withdrawn because chapters 2–3 lock their looks; Hinata Ori and Renka Kuro take those fixes instead (Gamer suggestions). Miya, Momiji, Koume and Kozue redesigns specified; Hisame refined against revamped Fuyuka. Batch 01 tweaks for Tamao, Raika and Saeka marked approved by Raf. Concept brief batch 01 and Gamer suggestions added; story characters S01–S03 added to the tracker.
