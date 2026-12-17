# art/presentation (Stagehand)

Character presentation work for the **live game, `veilforge-game/` (0.10.1)**: an audit with proof, framing numbers, story motion for paintings, glitch-fix references and before/after previews. Stagehand made it. It never edits `veilforge-game/`; Claude wires things in from the issues below. Originals in `art/` are never edited.

17 Dec: retargeted from the old Grok-app prototype (top-level `src/`, `public/`) to `veilforge-game/`. The prototype work is in `audit/prototype-obsolete/` and is obsolete. The pixel-sprite story sheets (about 98 MB) were deleted, because the live game never shows pixel sprites in scenes. They are still in git history.

## What's here

| Path | Contents |
|---|---|
| `audit/AUDIT.md` | Live-build audit, findings L1–L10 worst first, with proof and code lines. `inventory.json`, `battle-proof.json`, `images/` (screen contact sheets at 844x390, 740x360, 360x640; eye-line check) |
| `framing/` | `FRAMING_SPEC.md` (the rules), `framing.json` (stage coordinates, painting slots, battle FORM, cells and feet, sprite limits, z-order, 51 characters), `framing.base.json` (hand-written part), `eyeline-check.json` |
| `animations/clips.json` | Story motion for paintings: idle breathe, talk, quiet, happy, surprised, angry, sad, nod, hit, enter, exit, as keyframes on `person()` options, plus a mood-word → clip map for `**NAME** (mood):` lines |
| `animations/<folder>/` | One folder per fighter, with the existing design-folder names (44). `<folder>-motion.json` maps the folder to its game id and painting. `<folder>-preview.gif` shows the clips on the real in-game painting, for the 33 fighters that have one |
| `assets/sprite-fixes/<folder>/` | Glitch fixes on the 4x4 revamp sheets (Shirase, Himari, Gin, Rin; Shizuku needs a redraw). Same file names as `cast-revamp`. The game now reads only 8x8 sheets (G7), so these are the **reference** for the redraws, not game files |
| `previews/` | Battle before/after at 844x390, 740x360, 640x360; story-motion GIF; one image per glitch fix |
| `tools/` | Scripts that rebuild all of it |
| `manifest.json` | Every file: path, type, size, folder |

## Rebuild (repo root)
```
python -m venv .venv && . .venv/bin/activate && pip install -r art/presentation/tools/requirements.txt
cd veilforge-game && python build.py && cd ..          # dist/art/*.js is what the tools read
python art/presentation/tools/live_framing.py          # framing.json + eyeline-check.json (decodes dist/art into /tmp/stagehand-art)
python art/presentation/tools/story_motion.py          # clips.json, 44 motion files, 33 GIFs (--ids a,b  --no-gif)
python art/presentation/tools/battle_proof.py <shots> <out.png> 844 390 before.png [after.png]   # shots from veilforge-game/e2e/look.mjs
python art/presentation/tools/fix_glitches.py          # 4x4 glitch references
python art/presentation/tools/manifest.py              # manifest.json + status table below
```
**New fighter:** add it to `docs/casting/code-id-map.md` (Kasting), then rerun live_framing, story_motion and manifest. Its clips work right away. The GIF appears once the game has its painting.

## Story motion: what works and what doesn't
- Works on every painting, now and later: breathe, talk bob, quiet, happy hop, surprised pop, angry shake with a warm tint, sad sink with a cool tint, nod, hit recoil, enter, exit. Moves are relative to the eye line, so they carry over to the new G1 paintings.
- **Needs one code change:** `person()` multiplies `o.dy` by 0 (`places.js:19`). Until that changes, only x, scale, alpha, tint and flash would show.
- **Not done:** blink and mouth flap. The paintings are flat images with no eye or mouth layer. Doing them needs a closed-eye and open-mouth overlay for each painting, best made with the new G1 paintings.
- The preview GIFs are 124x140 px at 6 fps, with breathing shown 3x stronger so it is visible.

## Issues for Claude
- [#11](https://github.com/Evol3/Veilforgev2/issues/11) Battle: front-row HP bars and chips cover the back row and heads, and the feet touch the panel at 360 px (L1, L2, L3, L6)
- [#12](https://github.com/Evol3/Veilforgev2/issues/12) Battle: front row crowds at 640x360 (L4)
- [#13](https://github.com/Evol3/Veilforgev2/issues/13) Story: let `person()` move and play the clips from `animations/clips.json` (L5). Replaces #8
- Closed as prototype-only: #4, #5, #6, #7, #8

## Status by fighter
<!-- status:start -->
| game id | name | folder | painting in game | story motion | preview | battle sheet now | idle too wide at 640x360 | sheet fix |
|---|---|---|---|---|---|---|---|---|
| nyxara | Nyxara Mikazuki | nyxara | yes (old look) | yes | yes | 256x192 |  |  |
| kael | Homura Infernum | kael | yes (old look) | yes | yes | 256x192 |  |  |
| seraphine | Seraphine Shion | seraphine | yes (old look) | yes | yes | 256x192 |  |  |
| vorr | Vorr | vorr | yes (old look) | yes | yes | 256x192 |  |  |
| mira | Mizuki | mira | yes (old look) | yes | yes | 256x192 |  |  |
| rook | Shiden | rook | yes (old look) | yes | yes | 256x192 |  |  |
| lunette | Kohaku | lunette | yes (old look) | yes | yes | 256x192 |  |  |
| jin | Jin Kurogane | jin | yes (old look) | yes | yes | 256x192 |  |  |
| halden | Garan | halden | yes (old look) | yes | yes | 256x192 |  |  |
| brine | Kairi | brine | yes (old look) | yes | yes | 256x192 |  |  |
| ylva | Fuyuka | ylva | yes (old look) | yes | yes | 256x192 | yes |  |
| ivyne | Seiran | ivyne | yes (old look) | yes | yes | 256x192 |  |  |
| puck | Tetsu | puck | yes (old look) | yes | yes | 256x192 |  |  |
| wynn | Akari | wynn | yes (old look) | yes | yes | 256x192 |  |  |
| aoi | Aoi Ren | aoi | yes (old look) | yes | yes | 256x192 |  |  |
| pell | Tsubame | pell | yes (old look) | yes | yes | 256x192 | yes |  |
| toma | Toma Arata | toma | yes (old look) | yes | yes | 256x192 |  |  |
| shirase | Shirase Kuren | shirase-kuren | yes (old look) | yes | yes | 256x192 |  | fixed (approximate) |
| renka | Renka Kuro | renka-kuro | yes (old look) | yes | yes | 256x192 |  |  |
| emiri | Emiri Hisui | emiri-hisui | yes (old look) | yes | yes | 256x192 |  |  |
| mao | Mao Enka | mao-enka | yes (old look) | yes | yes | 256x192 |  |  |
| hotaru | Hotaru Ame | hotaru-ame | yes (old look) | yes | yes | 256x192 |  |  |
| mio | Mio Aoba | mio-aoba | yes (old look) | yes | yes | 256x192 |  |  |
| beniko | Beniko Ran | beniko-ran | yes (old look) | yes | yes | 256x192 | yes |  |
| suzume | Suzume Kogane | suzume-kogane | yes (old look) | yes | yes | 256x192 |  |  |
| kotone | Kotone Kin | kotone-kin | yes (old look) | yes | yes | 256x192 |  |  |
| yoru | Yoru Shiro | yoru-shiro | yes (old look) | yes | yes | 256x192 | yes |  |
| himari | Himari Rosa | himari-rosa | yes (old look) | yes | yes | 256x192 | yes | fixed |
| shizuku | Shizuku Rei | shizuku-rei | yes (old look) | yes | yes | 256x192 | yes | not fixed - redraw |
| sora | Sora Ao | sora-ao | yes (old look) | yes | yes | 256x192 |  |  |
| hinata | Hinata Ori | hinata-ori | yes (old look) | yes | yes | 256x192 |  |  |
| kagari | Kagari Enjo | hiiro-favilla | no | yes | — | on hold |  |  |
| reika | Reika Shimogami | ruri-caelestis | no | yes | — | on hold |  |  |
| iori | Iori Fukamori | wakaba-espina | no | yes | — | on hold |  |  |
| akemi | Akemi Tsuruga | tsubaki-catenata | no | yes | — | on hold |  |  |
| ginka | Ginka Oogami | saeka-de-colmillo | no | yes | — | on hold |  |  |
| tsurara | Tsurara Yukimi | raika-de-ventisca | no | yes | — | on hold |  |  |
| suzuha | Suzuha Yonaka | rin-campana | no | yes | — | on hold |  | fixed (stopgap) |
| mikan | Mikan Nekozuka | tamao-zarpa | no | yes | — | on hold |  |  |
| mugi | Mugi Komahara | inaho-dorada | no | yes | — | on hold |  |  |
| dren | Kaien | dren | yes (old look) | yes | yes | 256x192 |  |  |
| sable | Kuroha | sable | yes (old look) | yes | yes | 256x192 |  |  |
| — | gin-nekomata | gin-nekomata | no | yes | — | — |  | stopgap |
| — | sumire-hai | sumire-hai | no | yes | — | — |  |  |
<!-- status:end -->
