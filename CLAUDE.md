# CLAUDE.md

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
- Full checklist: `docs/story/README.md` § Handoff for Claude, and the GitHub issue "Replace placeholder story with new Veilforge story (docs/story)". Chapters land progressively; the README status table and issue comments say which are ready.
