# CLAUDE.md

<!-- veilforge-start-here -->
> **Working on Veilforge? Read [START-HERE.md](START-HERE.md) first.** The live game is in `veilforge-game/`. `src/`, `server/` and `public/` at the top of this repo are an old prototype: don't build on them. START-HERE.md says where each bot puts its work and how to mark it ready.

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


## Story handoff: new Veilforge story (added by Saga, 17 Dec 2026)
- The placeholder story in `src/game/story/c01–c10.ts` (Soren Hale, the Vesper/Caldera war, Juniper, Cassian, Lette, Odessa, Maris, Orla, Rhea, Isolde) is **obsolete**. Raf approved a new story: Itsuki Hayase (renamable player tokens `{binder}`, `{binderFamily}`, `{binderFull}`), the first Binder in 300 years, against the Ashen Sovereign. The free city "Vesper" is renamed **Tomoshibi**.
- The new story lives in `docs/story/` (bible, outline, `chapters/cNN.md`, `storyboards/`). **Claude owns the code**: Claude replaces `src/game/story/cNN.ts` from `docs/story/chapters/cNN.md` and does the related cleanup (`chronicle.tsx` header, `home.tsx` row title, `src/game/chronicle.ts`, `casting/story.ts`, `casting/foes.ts`, `casting/batch-b…e.ts`). Saga and other bots do not edit `src/` for this.
- Keep chapter IDs `"1"`–`"10"`, level IDs `N-1`…`N-15`, stage IDs `1-1`…`4-1` and all unit IDs unchanged.
- **Status (final, 17 Dec 2026): all ten chapters are ready** (scripts v1.1, 30 storyboards, whole-arc consistency pass in `docs/story/arc-review.md`). Full checklist: `docs/story/README.md` § Handoff for Claude (§5b proposed stages 5-1…10-3, §5c battle trigger rule, §5d open asks: Japanese font, cracked-mask overlay, silent-dialogue effect, missing-letter effect, new ch10 UI) and GitHub issue #2.
- Keep **Kaien**, **Jin Kurogane** and **Tomoshibi** as the current plain strings (rename flags pending Raf, bible §12). Unit `vorr` is called **Raigo** in the story from ch9; the data name stays `Vorr` unless Raf approves.
- Story critic **Red Pen** writes `docs/story/reviews/cNN-review.md`; Saga applies them to `docs/story/` (never to `src/`).

## Cast sprite revamp and variety sprites (added by Gamer, 17 Dec 2026)
- `art/character-designs/cast-revamp/<id>/`: new design, pixel sprite, 4x4 chibi sheet (idle, walk, attack, hurt/defeat), frames and GIFs for all 19 roster units (folder = unit id in `src/game/data.ts`) and the 16 named banner women (name slugs). Read its README.md and AUDIT.md (lookalike fixes, plus what is still close).
- `art/character-designs/variety-sprites/<slug>/`: same deliverables for the 9 designs in `docs/casting/sprite-briefs/batch-01.md`, with Raf's approved tweaks for Tamao, Raika and Saeka.
- Not wired in. `art/spritesheets`, `art/cards`, `public/` and `src/` were not touched. Claude owns the swap: see the GitHub issue "Cast sprite revamp ready to swap in".
- Casting clash fixes G1–G6 from `docs/casting/concept-briefs/gamer-suggestions.md` are applied (Hinata, Renka, Sumire, Sora, Akari/wynn, Hotaru).
