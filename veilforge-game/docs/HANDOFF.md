# Veilforge: project hand-off

**This is the shared logbook.** Several AI models work on this project in turn. Read this file before touching anything, and update it after every change. If it isn't written here, the next model doesn't know it.

| | |
|---|---|
| Owner | Rafael. He has the final say on look, story and rules |
| Version | 0.33.0 |
| Last updated | 24 December 2026, by Claude |
| Main copy | This folder. Work here, not in an old download |
| State | Playable prototype. All checks pass |

## Contents
1. [How AI models share this project](#how-ai-models-share-this-project)
2. [What it is](#what-it-is)
3. [What works today](#what-works-today)
4. [Task board](#task-board)
5. [Decisions already made](#decisions-already-made)
6. [How the code fits together](#how-the-code-fits-together)
7. [Cast](#cast) and [synergies](#synergies)
8. [Working on it](#working-on-it)
9. [Known limits](#known-limits)
10. [Change history](#change-history)

## How AI models share this project

### Before you start
1. Read this file, then [AGENTS.md](../AGENTS.md) for the exact rules and numbers.
2. Read the newest three entries in the [change history](#change-history).
3. Pick a task from the [task board](#task-board). Set it to **In progress**, with your name and the date, and save this file before doing anything else.
4. If someone else's task is in progress and needs the same files, pick another one or ask the owner.

### While you work
- One task at a time, one model per file. `src/view/app.js` and `src/view/page.html` are used by almost everything, so never let two models edit them at once.
- Edit `src`, never `dist/index.html`. It is made from `src` and will be overwritten.
- Never rename a fighter id, and never change the save format without converting old saves.
- If the owner asks for something that conflicts with a decision below, point it out and ask.

### Before you hand over
1. Run `npm run build` and `npm test`. Run `npm run e2e` if you changed anything in `src/view`.
2. Look at the screens you changed at 844x390 and 700x390.
3. Update this file: the task board, anything in it that is no longer true, and a new entry at the top of the change history.
4. Update [AGENTS.md](../AGENTS.md) if a rule, number or folder changed.
5. Say plainly what you did not finish or test. A half-done job that is written down is fine. One that isn't will be broken by the next model.

### Entry to copy
```
### 0.0.0, DD Month YYYY, <your model name>: <what changed in a few words>
- **Asked for:** what the owner wanted, in his words if short
- **Changed:** what is different now
- **Files:** the ones that matter
- **Checked:** what you ran, and the result
- **Not done or not tested:** be honest
- **Next:** what the next model should do or watch for
```
Raise the last number for a fix and the middle number for a new feature. Keep `package.json` the same. Never rewrite or delete old entries.

### Who suits what
| Work | Needs | Files |
|---|---|---|
| Paintings and sprite sheets | A model that makes images | `art/` only |
| Turning art into game files | Python, and a model that can look at pictures | `tools/`, `dist/art/` |
| Rules and balance | Node, strong at logic | `src/core/`, `test/` |
| Screens and animation | A model that can look at screenshots | `src/view/` |
| Story and dialogue | Strong at writing | `src/core/story.js` |
| Testing | A browser it can control | `e2e/`. Reports problems, does not fix them |

## What it is
An original sideways gacha RPG for phones. It runs in a browser with nothing to install, and there is no real money in it.

**The loop:** read the story and win battles, earn gems, summon fighters and weapons, build a squad, win harder battles.

**The story:** Soren Hale, a message-runner at Ash Academy, can call people out of the veil. Every call brings him nearer to his lost sister Juniper, and also opens the door that Cassian Reeve is building. Vesper sews the veil shut. Caldera worships it open.

**Where things are**
- Offline: open `dist/index.html`.
- Online: https://claude.ai/artifact/GSzxFaZQJL1CPCizTbuyrS. Public to anyone with the link. Only Claude can update it, from `dist/`.
- Grok's repos, all public: art in https://github.com/Evol3/Veilforgev2, effects in https://github.com/Evol3/Veilforge-Attacks, sounds in https://github.com/Evol3/Veilforge-SFX. This project has not been uploaded there, because the owner hasn't said yes to that.

## What works today
| Part | State |
|---|---|
| Bosses that change (0.26.0) | Story bosses, tower guardians and the raid boss take up a new rule at 60% and 30% health. Seven rules |
| Music for summons (0.27.0) | Ten pieces of two of the owner's songs that follow the player's cuts, with an entrance for SSR, UR and LR. `src/view/score.js`, cut by `tools/sounds/cues.py` |
| Title screen (0.27.0) | Moon, logo, Press start. `src/view/title.js`. Also in the menu |
| Story words and bells (0.27.0) | Fourteen words explained beside their first line (`src/core/words.js`). `[SFX: a bell]` cues in the chapters now ring and glow |
| Story map (0.25.0) | Every chapter is a road with 15 story nodes and 10 side nodes that fill up daily, a patrol, a trader and one meeting. Coins raise skills |
| Seam Sight (0.24.0) | Every enemy shows a seam to cut, soldiers have jobs, and enemies show whom they will go for |
| Ultimate clips (0.24.0) | The player and the build tool are ready. No finished clip exists yet, so the drawn films still play |
| Daily life | Stamina and player level, daily gifts, gift box, patrol while away, daily, weekly and one-time missions, Veil Pass (bought with gems), a festival for each banner, pop-ups, news |
| Rift Tower | 50 floors, five armies, a guardian every tenth |
| Summoning | Four limited banners that take turns weekly, and a standard one. Guarantees, hints that can lie, a full summon film, history |
| Battles | Turn based, manual only. Timing rings, charged ultimates, status effects, turn order |
| Fighters | 33, two of them raid rewards. Levels, stars, skills, passives |
| Gear | Four pieces a fighter, six sets, from the Reliquary (new daily dungeon) |
| Profile | Time played, wins, days in a row, progress, three favourites, most used fighters, records, 14 titles |
| Shop | Test shop, no real money: offers, gems, season road, supplies, looks, recruits, purchase list, monthly limit |
| Stars | Three on each of the 16 road battles, with gifts |
| Weapons | 7 types, 54 weapons, own banner and pity, tokens, drops, levels |
| Synergies | 15, each with a passive, a squad skill and a joint ultimate |
| Story | 10 chapters, 66 fights, 3 remembered choices |
| Events | Festival, daily element trial, weekly raid, patrol, missions |
| Saves | Kept in the browser. Older saves convert by themselves |

## Task board
States: **Free**, **In progress** (name and date), **Waiting on owner**, **Done** (move it to the change history).

| # | Task | State | Notes |
|---|---|---|---|
| 1 | Better poses for the fighters whose sheets repeat one pose: Akari, Fuyuka, Kohaku, Kairi, Garan, Seiran, Mizuki | Free, for a model that makes images | Most useful: hurt, knocked down, a second attack. Six-pose sheet, see [SPRITE-SHEETS.md](SPRITE-SHEETS.md). Nyxara, Homura and Seraphine are finished, no more needed |
| 2 | Pixel sprites for the story creatures: Thread-Hand, Low Walker, Drill Echo, Roll-Caller, Glass Fever, The Door, and for Rhea, Maris, Orla and Isolde | Free, for a model that makes images | They still use the old code-drawn look. The soldiers are done |
| 3 | Owner to say whether the new battle sprites are right | Waiting on owner | In the game since 0.5.0 |
| 4 | Redo two sprite sheets: Gin Nekomata and Sumire Hai | Free, for a model that makes images | Both came out as Nyxara: white hair and a crescent moon on the forehead. Gin needs cat ears, an eyepatch and a greatsword. Sumire needs lavender hair, a grey coat and a greatsword. They go in the game as soon as the sheets match `art/women/` |
| 4a | Bigger solo paintings of the 14 sword women, at least 800x1200, head near the top | Free, for a model that makes images | Their paintings were cut from sheets at 320x720, so they look soft. Save as `art/portraits/<id>.jpg` and run `tools/portraits/women.py`. A wide ultimate painting (1440x701) would help too |
| 4b | Listen to the new sounds | Waiting on owner | All 71 from Veilforge-SFX are in since 0.9.0, on by default. Nobody has judged them by ear yet. Settings can go back to Classic |
| 4e | The new story | **Done in 0.11.0** | Run the import again when Saga changes a chapter |
| 4f | Painted backgrounds | Free, for a model that makes images | The 15 places are painted in code (`tools/places`). A painted picture, 1600x840 with no people in it, the horizon 36 to 40% down and the vanishing point 70% across, can replace any of them as `art/places/<name>.jpg` |
| 4g | Sounds for the 27 newer effects (weather, status, summon) | Free, for Echo SFX | The game uses the nearest sound for now |
| 4h | Owner to say whether stamina feels fair | Waiting on owner | 100 to start, one every 5 minutes, 5 a fight, given back if you lose or leave. Chapters 1 and 2 are free |
| 4c | Battle sprites and paintings for the 16 fighters on hold | Free, for the Grok bots | **The most useful art job.** Everything else about them is in the code. Full brief in [ART-REQUESTS.md](ART-REQUESTS.md) |
| 4i | Owner to approve the 239 weapons | Waiting on owner | Not in the game |
| 4j | Weekly boss with phases, guided start | Free, for Claude | Top of [ROADMAP.md](ROADMAP.md). Gear is done in 0.22.0 |
| 4k | Owner to confirm the shop's prices and what is sold | Waiting on owner | R6 on the message board. All of it is in `src/core/shop.js` |
| 4l | Six more songs | Waiting on owner | They are over the 10 MB that Claude can fetch from Drive. MP3 versions would fit |
| 4d | Signature effects for SR and R fighters | Free, for Forge FX | They use the shared effect for their element now |
| 5 | Paintings for Soren, Juniper, Cassian, Rhea, Maris, Orla, Isolde, Odessa | Waiting on owner | Until then they speak by name only. Keep them out of summons until the owner decides |
| 6 | Owner to say whether the new rates and weekly turns feel right | Waiting on owner | Banner fighter 2% (UR) or 1% (LR), guaranteed within 120. Was LR 0.1, UR 1.9 |
| 7 | Test on real phones: speed, heat, sound, touch | Waiting on owner | Only tested in a desktop browser at phone sizes |
| 8 | Owner to read the dialogue in chapters 2 to 10 | Waiting on owner | Claude wrote it from the agreed outline |
| 9 | Grow the cast towards about 100 | Free, after 2 | Needs art first |
| 10 | Choose an engine for a store release | Waiting on owner | Unity and Godot were discussed. `src/core` has no screen code, so it can be ported |
| 11 | Server for accounts, purchases and the clock | Free, after 10 | Saves and dates are on the device now and can be edited |
| 12 | Check rights to AI-made art, and each country's rules on paid random items | Waiting on owner | Before any public release. Needs a professional |

## Decisions already made

**Who makes what (owner, 16 December):** Claude does code, rules, fights and ultimates. The Grok bots do characters, sprites, paintings, effects, sounds and story. Claude doesn't make art unless the owner asks, and lists what is needed in [ART-REQUESTS.md](ART-REQUESTS.md).
Do not undo these without asking the owner. Add a row when the owner decides something new.
1. **No Auto battle.** The player chooses every action and taps every ring.
2. **Original only.** Dokkan Battle, Legends and Mirrors High are references for feel, never for names or art. Nothing from Shadow of Asteria belongs here.
3. **Story scenes show painted characters only.** Anyone without a painting speaks by name alone.
4. **The hub is a menu with a transition**, not a character walking around.
5. **No picture is laid over a second copy of itself.**
6. **Weapon pity and fighter pity never touch.** A squad with no synergy must be able to clear the story.
7. **Rejected art:** Grok's first sprite sheets (the early ones), and sprites warped from portraits. The magenta sheets in `art/spritesheets/` are newer and are not the rejected ones.
8. **Wanted sprite style:** Akari's. See [SPRITE-SHEETS.md](SPRITE-SHEETS.md).
9. **The main menu stays sparse:** one fighter, five words, one small moving card and a row of small icons (news, gifts, missions, daily gift and pass, shop). The owner found an early version over-populated, then asked for these icons himself. Anything else goes behind the menu button.
10. **Limited fighters are exclusive.** Nyxara, Homura, Seraphine and Vorr appear only on their own banner, never on another, in the standard pool or in the shop. A test checks it.
11. **On a banner, the fighter's animation comes first.** Text steps aside while they show their skills and ultimate. The summon buttons always stay.
12. **Signature effects belong to one fighter each.** The owner checked this himself. The link comes from `character_id` in the effect's own notes, and a test fails if two fighters share one.
13. **The box style.** Panels, buttons and cards use the framed boxes from the owner's battle mock-up, in `tools/frames.py`. No flat rounded web-style boxes.
14. **Bright, not dark.** Menus stand in places from the game. A fighter only appears behind a menu that is about them, so nothing is spoiled. Banners may show their fighter.
15. **Full odds on every banner,** for each rarity and each fighter, worked out from the real rates by `oddsOf()`.
16. **Stamina** limits how much is played in a day. It never blocks raids, practice, chapter one or cleared floors.

## How the code fits together
`build.py` joins everything in `src` into one page, `dist/index.html`. There is no framework and nothing to install.

```
src/core  (rules, no screen)  ->  src/view  (draws what the rules decided)  ->  dist/index.html
art/      (paintings)         ->  tools/    (cut, shrink, animate)          ->  dist/art/*.js
```

### Rules: `src/core`
| File | What it decides |
|---|---|
| `data.js` | Fighters, elements, stages, and story people who can't be summoned (`NPCS`) |
| `extra.js` | Fighters added by `tools/import_cast.py`. Empty now. Never edit by hand |
| `kits.js` | Every skill, passive and status effect. Screen text is built from its numbers |
| `gacha.js` | Summon rates, pity, 50/50, hints, the seeded random generator |
| `weapons.js` | Weapons, traits, their banner, drops |
| `synergy.js` | The nine synergies and the wildcard |
| `battle.js` | Turns, damage, status effects, what enemies do |
| `story.js` | Every scene and story fight, as plain text |
| `events.js` | Trials, raid, missions |
| `life.js` | Stamina, player level, gift box, weekly and one-time missions, festival, Veil Pass. Prices and rewards are at the top of each part |
| `news.js` | The news page and planned maintenance (`CARE`). **Add an entry with every release** |
| `tower.js` | The 50 floors |
| `habits.js` | Daily gifts, patrol, three saved teams, suggested squad, settings |
| `effects.js` | Who owns which signature effect, and their chant. Written by `tools/effects/effects.py` |
| `flow.js` | The steps of a summon |
| `save.js` | The save file, converting old saves, rewards |

### Screens: `src/view`
| File | What it shows |
|---|---|
| `page.html`, `skin.css` | Layout, then the box style and colours on top. `tools/frames.py` draws the boxes |
| `places.js` | The painted places, and which screen, chapter or fight uses which |
| `office.js` | Stamina, gifts, missions, pass, news and pop-ups |
| `weather.js` | Weather, vibration, and the new sound set (`SX`) |
| `app.js` | Menus, buttons, swiping, starting fights, the main loop |
| `hub.js`, `vn.js`, `arms.js` | Hub and full menu, story scenes, weapons screen |
| `fight.js` | Battles: rings, charging, the skill buttons |
| `ult.js`, `joint.js` | Ultimates and joint ultimates |
| `cinema.js`, `veil.js` | The summon film, and the sea, curtain and flight it happens in |
| `banner.js` | The summon screen's show: portrait, skills, ultimate |
| `sprite.js`, `art.js` | Battle sprites, and loading paintings when needed |
| `effects.js` | Draws the pixel effects. `V.x` puts one on the stage |
| `gl.js`, `v.js`, `fx.js`, `scenery.js` | Drawing, camera, effects, backdrops |
| `audio.js`, `sound.js` | The music player, and which sound goes with which moment |

### Things that catch people out
- All files share one space after the build, so two files can't use the same top-level name. `export` must start its line.
- Text typed by hand in `app.js` for a skill will go out of date. Change the numbers in `kits.js` and the text follows.
- The stage is turned on its side on an upright phone, so "left" and "down" are swapped there. Use `moved()` in `app.js`.
- Any drag over 12 pixels cancels the tap under it. This stops a swipe from spending gems. Keep it.

### Art files: `dist/art`
| File | Contents | Size |
|---|---|---|
| `<id>.js` | Cut-out, backdrop and full painting | 640x960, 480x720, 800x1200 |
| `t-<id>.js` | Small card picture | 320x480 |
| `f-<id>.js` | Ultimate painting | 1440x701, or 800x1800 (tall) for the sword women |
| `s-<id>.js` | Battle sprites, 8 columns by 8 rows | 256x192 a frame for the 73 ids in `HI`, 112x84 for story creatures |
| `x.js`, `x-<id>.js`, `x-air.js` | Shared pixel effects, one fighter's own, and weather | as drawn |
| `p-<place>.js` | Places | 1280x672 |
| `t-army<letter>.js` | Portraits of one army, eight together | 320x480 |
| `sfx.js` | The sound effects, AAC | 3.1 MB, loads after the first touch |
| `scene.js` | The old sky, still used in some ultimates | 806x1200 |

Sprite rows: idle 6, walk 8, attack 7, first skill 6, other skills 6, ultimate 8, hurt 3, knocked down 6. All face right, with the feet at 105,173 (46,76 in the small ones).

### Save file
Kept in the browser as `veilforge.v4`. Older `veilforge.v3` saves are converted on first load and the old copy is left alone.

| Field | Meaning |
|---|---|
| `gems`, `shards`, `dust`, `ore`, `tok` | Summoning, recruiting and stars, training, weapon levels, weapon tokens |
| `units`, `squad` | Owned fighters by id, and up to five chosen |
| `pity`, `log`, `pulls` | Fighter banner pity and history |
| `w`, `eq`, `wp`, `wlog` | Weapons, who holds what, weapon pity and history |
| `wild` | The synergy chosen for a wildcard |
| `story` | Progress, scenes read, a scene still to finish, choices |
| `cleared`, `ev`, `daily` | Stages, events and missions, last daily gift |
| `st`, `stAt`, `pxp`, `tea`, `brew`, `buys`, `buyDay` | Stamina, when it was counted, player experience, refills, gem refills today |
| `got`, `wk`, `wdone`, `goals`, `fest`, `pass`, `seen` | Gifts taken, week's counters, missions taken, festival, pass, news and pop-ups seen |
| `tower`, `gifts`, `patrol`, `team`, `teams`, `opt` | Floor, daily gifts taken, patrol start, saved squads, settings |

## Cast
The id is used in file names and saves. **Never rename an id**; change only the display name.

| Fighter | Id | Rarity | Element | Signature weapon |
|---|---|---|---|---|
| Nyxara Mikazuki | `nyxara` | LR | Void | Moonfall (blade) |
| Homura Infernum | `kael` | UR | Fire | Ember Arm (heavy) |
| Seraphine Shion | `seraphine` | UR | Grass | Margin Quill (focus) |
| Vorr | `vorr` | UR | Storm | Star Anchor (chain) |
| Mizuki | `mira` | SSR | Water | Tidewright Rapier (spear) |
| Shiden | `rook` | SSR | Storm | Ash Repeater (ranged) |
| Kohaku | `lunette` | SSR | Grass | Nine Ribbons (dagger) |
| Jin Kurogane | `jin` | SSR | Fire | Twin Rain (blade) |
| Garan | `halden` | SSR | Grass | Hundred-Year Beads (focus) |
| Kairi | `brine` | SR | Water | Kraken Hook (heavy) |
| Fuyuka | `ylva` | SR | Water | Grown Bow (ranged) |
| Seiran | `ivyne` | SR | Void | Measured Glass (spear) |
| Tetsu | `puck` | SR | Fire | Doorstop (heavy) |
| Akari | `wynn` | SR | Grass | Chapel Lantern (focus) |
| Aoi Ren | `aoi` | R | Fire | Academy Steel (blade) |
| Tsubame | `pell` | R | Storm | Errand Wings (spear type, drawn as two curved blades) |
| Toma Arata | `toma` | R | Storm | Compass Knife (dagger) |
| Kaien | `dren` | SSR | Water | Split Chain (chain) |
| Kuroha | `sable` | UR | Void | Mute Hook (dagger) |
| Shirase Kuren | `shirase` | UR | Fire | Kuren, the Last Petal (heavy) |
| Renka Kuro | `renka` | UR | Void | Parade Ruby (heavy) |
| Emiri Hisui | `emiri` | SSR | Grass | Hisui Greatsword (heavy) |
| Mao Enka | `mao` | SSR | Void | Loud Pink (blade) |
| Hotaru Ame | `hotaru` | SSR | Storm | Lantern Cleaver (heavy) |
| Mio Aoba | `mio` | SSR | Water | Lakebed Sword (blade) |
| Beniko Ran | `beniko` | SSR | Fire | Forge Heart (heavy) |
| Suzume Kogane | `suzume` | SR | Fire | West Road Pair (heavy type, drawn as two long knives) |
| Kotone Kin | `kotone` | SR | Storm | Gold Leaf (blade) |
| Yoru Shiro | `yoru` | SR | Void | Midnight Post (heavy) |
| Himari Rosa | `himari` | SR | Grass | Briar Cross (heavy) |
| Shizuku Rei | `shizuku` | SR | Water | Cold Drop (heavy) |
| Sora Ao | `sora` | SR | Storm | Lightning Rod (heavy) |
| Hinata Ori | `hinata` | R | Grass | Orchard Steel (blade) |

Names, looks and rarities of the sword women are Grok's. Elements, skills, weapons and partners were chosen by Claude and can change.

**Ashen Legion**, Caldera's soldiers, enemies only: `foot`, `pike`, `wall`, `bolt`, `skulk` (R), `acol`, `serg` (SR), `brute` (SSR).

Kaien and Kuroha are raid rewards and cannot be summoned.

## Synergies
| Synergy | Who | Joint ultimate |
|---|---|---|
| Ash Academy | Aoi, Tsubame, Toma | Final Bell |
| Stolen Pages | Seraphine, Kohaku | Forged Ending |
| Saltwife Crew | Kairi, Tetsu | Kraken Engine |
| Two Lost Gates | Jin, Homura | Ash and Rain |
| Winter Road | Fuyuka, Garan | The Shrine Wakes |
| Two Mercies | Akari, Seiran | Last Light |
| No Names | Vorr, Shiden | Thunder Report |
| The Quiet Court | Kuroha, Kaien | Silent Tide |
| Black Tide | Mizuki, Kairi | Drowned Moon |
| Crimson Court | Shirase, Renka | Red Eclipse |
| Evening Fires | Hotaru, Beniko | Sunset Anvil |
| Loud and Quiet | Mao, Mio | Neon Undertow |
| Rose and Jade | Emiri, Himari | Garden of Blades |
| Cold Front | Sora, Shizuku | Frozen Lightning |
| Long Watch | Suzume, Yoru, Hinata | All Three Shifts |

Nyxara is a wildcard and can stand in for one missing person.

## Working on it
| Task | Command | Needs |
|---|---|---|
| Build the game | `npm run build` | Python 3 |
| Test the rules | `npm test` | Node 22 or newer |
| Check difficulty | `npm run balance` | Node |
| Click through the game | `npm run e2e` | Node, then `npm install --no-save playwright` and `npx playwright install chromium` once |
| Remake art | see [AGENTS.md](../AGENTS.md) | `pip install -r requirements.txt` |

Always build after changing anything in `src`. The game in `dist` does not update by itself.

| To change | Edit |
|---|---|
| Names, stats, rarities | `src/core/data.js` |
| Skills and passives | `src/core/kits.js` |
| Summon rates and pity | `src/core/gacha.js` |
| Weapons and their banner | `src/core/weapons.js` |
| Story text and fights | `src/core/story.js` (plain text, explained at the top) |
| Colours and boxes | `tools/frames.py`, `src/view/skin.css` |
| Layout | `src/view/page.html` |
| News, maintenance | `src/core/news.js` |
| A gift to every player | `SENT` in `src/core/life.js` |
| Stamina prices | `COSTS` in `src/core/life.js` |
| Ultimate animations | `src/view/ult.js`, `src/view/joint.js` |

## Known limits
- Fonts load from Google, so offline play uses a plainer font.
- Saves belong to one browser. Use Settings to copy a save to another device.
- The separate "Veilforge story" document still has the old character names. `src/core/story.js` is the correct version.

## Change history
Newest first. Add yours at the top. Versions before 0.4.0 were written up afterwards, so they are summaries.

### 0.38.0, 26 December 2026, Claude: the drake, Nyxara and Vorr are live
Released on the owner's word (26 Dec, 10:31): what the preview held (listed under “Preview after 0.37.0” and in the notes on Nyxara and Vorr further down): Nyxara's new look (held back from 0.37.0) with her twelve redrawn moves, Vorr's redrawn moves with Star Chain, and every move of the Spire Drake. “Preview only” below is out of date since then.

### Preview after 0.37.0, 26 December 2026, Claude
- Every move of the Spire Drake is drawn now. His roar is the row `aura` (and `win`): `Drake.roar(u)` plays it with sound (`kael-dragon`), rings and glass when the fight opens, at each change of rules (`turned`) and when he wins. His bar and signs are hidden meanwhile (`v.roar`, `body[data-roar]`), because his head would be behind them. `walk` and `up` (from the stagger's last picture) have their own clips. The sheet is full (8,082 of 8,190 rows), so `sharp` went from 1.6 to 1.5. `wind` in `ult.js` shows `cast` instead of `aura` for him. Preview only.
- The Spire Drake's fire breath (`cast`) has its own clip: the chest lights up as a warning, the fire starts at the open jaw (`Drake.mouth`, `Drake.chest`). The move ends 0.67 s after the hit, because the next turn starts then and puts him back in his stance. His power-up (`aura`) borrows the breath in. Preview only.
- His wing beat (`cast2`) has its own clip too. The frames are 2132 x 1044, so the move has its own `feet`, and `"room"` in `drake-film.json` widens the sheet's cell (new option in `tools/motion/film.py`). The glass flies when the wings come down. Preview only.
- His ultimate, Falling Cathedral, has a scene of its own (`Drake.scene`, 3.4 s, called from `SET.drake`): crouch, leap before the moon, a stained-glass window opens behind him (`Drake.rose()` paints it on a canvas, no download) and bursts as he comes down. The pictures come from the move `leap`, by number; `ult` 3 to 6 are the ones the blow shows. Fighters with `lies` skip the pixel effects of the wind-up and the blow, `Drake.crash` stands in. Preview only.
- He falls (`ko`): `"lies"` in `drake-film.json` keeps a fallen enemy on the floor instead of turning it to ash, and `F.fall()` holds the camera and the result until the body lands. Preview only.
- He staggers (`heavy`) when his guard breaks, stays down until he has lost his turn, then rises (`up`, the stagger backwards until its own clip is there). Other hits only make him flinch. Preview only.
- His stance shows 39 of its 58 pictures (`skip`) to save room; his sheet is 7,797 high.
- Sheets may be 8,190 high now (`gl.js` shrinks what a computer can't take). `tools/packed.py` makes a phone page 4,092 wide when 2,046 would get too tall.

### 0.37.0, 26 December 2026, Claude: the showcase fight is live
Released on the owner's word (26 Dec, 00:00): the showcase fight, lighter fighter sheets, Saeka's cutscene “The fall”, Lunar Fang and Nyxara's Crescent Step. **Held back:** Nyxara's new look (figure, face, card), because her redrawn battle moves aren't in and she would change clothes when a fight starts. It stays in the preview; on `main` her files are the 0.36.0 ones (`art/cards/t-nyxara.js`, `dist/art/nyxara.js`, her lines in `faces.js`) while `art/looks/` and `cast.py` already have the new one.

### Showcase fight, 25 December 2026, Claude (branch `claude/showcase-fight`)
- **Asked for:** layered backgrounds, 2.5D, particles and fighting effects that make it feel like a published game (owner, 25 Dec, 19:50 to 19:57). He said yes to one showcase fight as the standard for the rest.
- **Lighter fighters:** `tools/packed.py` (run by `build.py`) stores the redrawn fighters' sheets as ASTC, in two pages: what a fight needs at once, and the rest, which arrives while it runs. Five redrawn fighters: 1,106 MB of graphics memory before, 295 MB after, on a simulated phone. Never measured on a real one. Browsers without ASTC get the WebP sheets as before.
- **A place with depth:** `src/view/deep.js`. `tools/motion/deep.py moonroof` splits the painting into sky, city, towers and ground; outlines are in `art/deep/moonroof.json`. The camera swings and pushes in, each layer moves by its depth, and the floor turns row by row, so the fighters never slide. `DEEPS` lists the places, `DSET` their light and fires. Graphics on "save" gets the flat painting.
- **It answers:** `blast()` calls `Deep.light()`, so every blow lights the stones and the fighters nearby, throws the embers and pushes the camera. `Deep.heat` follows the chain of perfect taps: the fires grow and the sky turns red.
- **The fight:** Events, tab Showcase (`duel` in `UI.game`). Saeka alone at level 40, free, pays nothing.
- **The boss:** Spire Drake (`drake`), picked by the owner (25 Dec, 20:21) from three pictures. Its stance, claw attack and hurt are drawn (`art/motion/drake-film.json`, frames from the owner's PC); its other moves borrow those pictures, and its ultimate uses the shared scene, until their clips are there. `src/view/drake.js` draws its fire breath (`cast`) and the glass from its wings (`cast2`).

### Preview after 0.36.0, 25 December 2026, Claude
- **Nyxara's new look (20:45).** Rafael had her painted again in Saeka's ink style and picked full body number 6 and portrait A (`nyxara_mm_full_6` and `nyxara_mm_bust_1` in Drive). `art/looks/nyxara.png` and `art/looks/nyxara-card.jpg` are the sources, `LOOK` in `tools/cast/cast.py` builds her figure, face and card from them and leaves her battle sprite alone; `CARDEYES` in `faces.js` says where the eyes are on a card that is a painting of its own. Her battle moves are still the old look until the new ones (`nyxara2_*`) arrive. The other fighters can follow the same way: one line in `LOOK`.
- Nyxara's Crescent Step (`cast`) has its own clip, so every move of hers is drawn now. Preview only.
- Saeka's ultimate is called **Lunar Fang** now, not Aurora Hunt (owner's choice, 25 Dec, 18:32), like she shouts.
- Saeka's new cutscene “The fall”: shot in `art/cinematics-src/saeka-fall/`, sounds under `fall` in `tools/motion/clipcut.py` (it takes several voice lines with their seconds now). Lines at 0.65 (`clip1`), 3.1 (`clip2`), 6.25 (`clip3`). In the preview since the owner's yes (25 Dec, 17:37), not live.

### 0.36.0, 25 December 2026, Claude: the whole preview is live
Released on the owner's word (25 Dec, 15:58): everything under “Part of 0.36.0” below. Saeka's cutscene is still the old one, without a voice, until “The fall” is done.

### Part of 0.36.0, 25 December 2026, Claude: fights that answer back, and fighter bios
- **Asked for:** revamp the combat, the mechanics and the enemy AI "as it progresses", ways to stand out, and a bio per fighter without spoilers that grows with the story.
- **Cunning:** `src/core/mind.js`. Five levels, 0 to 4, by chapter (`mindOf`) or per event. 0 acts on impulse, 1 weighs its moves, 2 goes for one fighter together, 3 expects the third copy of the same kind of attack (30% less, unless a seam is cut) and holds ultimates while the squad guards, 4 covers a Broken friend and hides its beat. The badge over an enemy still always tells the truth.
- **Wishes:** `src/core/asks.js`. A fighter asks for something at the start of a turn, at most every other round. Yes acts at once and does not use the turn, no gives a spark. Winning after a yes or no adds friendship. Off for story parts 1 to 8.
- **Clash:** `Battle.clash()`. When an enemy lets go of its ultimate, a charged ally can throw theirs against it. Tapping decides it; `CLASH_WIN` turns it back, less still softens it.
- **Launch:** a Broken enemy flies up while the follow-ups hit, and is slammed down at the end.
- **On screen:** `src/view/will.js`. The clash, the asks, the launch and an expected blow have sounds of their own.
- **Bios:** `src/core/bios.js`, `src/view/bio.js`, the Story tab of a fighter.
- **Sounds:** the fight sounds are stereo now, Saeka has her own set, and Rift Runs play the owner's song Velum Scinditur. Made on branch `claude/sound-overhaul`, not yet judged by the owner.
- **26 Dec, Vorr's own moves (preview only):** redrawn from the owner's design picture. Frames in the owner's Drive as `vorr_<move>_frames*.zip` (24 a second, foot line 846, feet x 535; larger pictures: drag x -92 y +134, anchor y +304, ult x +267 y +578, launch and rise x +330 y +134). Picks: `art/motion/vorr-film.json`. Hits: combo 19, 37, 46; chain throw 20; Anchor 31; ultimate 45. New in the engine: `far` in a film file keeps a fighter at a distance for one move (Chain Drag), `haul()` drags the target over to him and back, `anchor()` puts his chain ring round his own side. His blows and light are blue like his painted lightning, not storm yellow (`ownc()`). `SET.vorr` is the new Star Chain scene: into the storm, three strikes, everything down on the enemy line. Effects: `vorr-bolt`, `vorr-ring`, `vorr-burst` (`"cut"` in the glow list means the picture is already cut out).
- **25 Dec, 15:34, the owner picked Saeka's shouts:** 1 B, 2 B, 3 A, 4 A, 5 A. 5 A is her ultimate line in a fight. `ginka-clip1..4` are the lines for the new cutscene (charm, 4 A, 1 B, 3 A) and stay silent until it is in (`"at": []`); 2 B is kept as `art/voices/saeka-fang-2b.wav`.
- **26 Dec, Nyxara in her new look (preview only):** all twelve moves drawn again from picture number 6 (`art/looks/nyxara.png`), frames in the owner’s Drive as `nyxara2_<move>_frames*.zip`. Unpack to idle, dash, combo, step, skill, power, ult, flinch, slide, launch, rise, win. `film.py` sorts file names as text, so numbers from 100 up need all names padded to three digits (combo, ult). Then `film.py nyxara <folder> 88`. Picks in `art/motion/nyxara-film.json`; the light cuts land at 0.17 and 0.46 s, the last at 0.81 s. `cross` keeps the picture numbers that `SET.nyxara` in `ult.js` counts on (0 to 2 stand, 3 to 7 rise, 8 to 13 hang, 14 to 17 fall, 18 to 26 kneel and stand). Effects unchanged. Goes live together with her card and menu figure, on the owner’s word.
- **25 Dec, 15:00, Nyxara redrawn (preview, 0.36):** `art/motion/nyxara-film.json`, frames from the owner's PC (Drive “Saeka sprite sources”), both blades in every move. Her three cuts leave `nyxara-crescent`, Crescent Step `nyxara-mark`, Veil Cross `nyxara-cross`. Moonfall (`SET.nyxara` in `ult.js`) is her own scene: she rises before the dead moon, falls as one cut, a moment of nothing, then the moon breaks (`nyxara-moon`). Every move has its own clip except Crescent Step (`cast`), which borrows the middle cut of the combo until its clip arrives.
- **25 Dec, 11:44 and 13:49, the owner:** Saeka's voice is `art/voices/saeka-master.wav` (“Voice 3”), introduction in; her attack lines are being picked again with more anger. Her new cutscene is idea B, “The fall”; the old one stays until it is done.
- **25 Dec, 10:41, the owner:** happy with Jin's cutscene, Seraphine is okay for now. Saeka: none of the five new voices (A to E), and her cutscene probably needs rework (direction asked; test stills are being painted). Her cutscene has no voice in the preview until he likes one (`"at": []`).
- **Voices:** a cutscene can have several lines at their own second (`clip1`, `clip2`… and `at` in `art/voices/lines.json`, played by `Voice.clip()`). The owner picked the takes for all twelve (25 Dec, 02:25): new ones for Jin, Seraphine, Aoi, Shirase, Ruri, Tsubaki, Kuroha and Nyxara's introduction, the old ones for Homura, Vorr, Renka and Nyxara's ultimate. He turned down all three for Saeka and chose his own recording (`saeka_voice_locked.wav`) as her voice. He picked takes 2, 2, 2 and introduction 1, but says the cutscene is still not her, so her voice stays open. An empty `"at"` keeps a cutscene silent.
- **Checked:** 235 rule tests, all browser suites, new `e2e/will.mjs`. Story and tower win rates are practically the same as before, so `tuning.js` was not rebuilt. Fixed on the way: planning with nobody left standing froze a lost fight.

### 0.35.0, 25 December 2026, Claude: the whole preview is live
Released on the owner's word (25 Dec, 00:21): everything marked "Part of 0.35.0" below, Homura's cutscene included.

### Part of 0.35.0, 25 December 2026, Claude: fighter showcase, cut frames, painted rarity frames, the blow after an ultimate
- `src/view/hall.js`: the Fighters screen shows one fighter at a time in their home place, with their name as a texture (`hall.n`) and `Hall.sign` (the emblem of their element) behind them. The row at the bottom holds everybody, "All" (`hgrid`) opens the wall with filters. The fighter page uses the same stage. A swipe on the figure turns to the next one.
- `src/view/frame.js`: `Frames.cut(r)` is the fighting-game frame (`.tk`, two corners cut off) for choosing fighters: fighter row, wall, party, Rift camp. `Frames.of(r)` is the drawn ornate frame (`.rf`), `Frames.big(r)` the painted one (`.pf`) for large cards, with the drawn one until `art/frames.js` has loaded. Painted frames are cut by `tools/cardframes.py <folder>`.
- Party and Rift panels: heads rise over the frame. `HAIR` in `art.js` measures where each head begins, `.hed` is a second copy of the picture that shows only that part.
- `fight.js`: `brace()`, `scar()` and `this.blow` own the moment after an ultimate: white cuts fly apart (`Clip.white`), name band with the eyes (`slate`), dark place with the emblem behind the enemies, one impact frame in black and white, craters, total damage. `body[data-blow]` hides bars and cards meanwhile. Reduced motion gets no impact frame.
- Class names are shared by the whole game: `.hall`, `.pop` and `HEAD` were taken. Search before naming.

### Part of 0.35.0, 24 December 2026, Claude: party panels, swiping, darker menus
- **Party screen** (`party.js`, owner: "the new sprites look a bit out of place"): no field and no sprites any more. Five tall slanted panels, three in front and two at the back, each with the fighter's own half-length picture (`hd` in `dist/art/<id>.js`, loaded by `bust()` in `art.js`, `data-bust` in the page). Tap a panel, then a card; dragging still works. The Rift Runs team uses the same panels.
- **Swiping** (`UI.near`, owner: "every time I swipe it goes to a different page"): a swipe stays in the open menu. Rows of cards roll on after a throw (`glide`). The fighter list is one long row instead of pages. Tested on every screen in `e2e/run.mjs 1`.
- **Menus**: ink-dark instead of violet, dark slanted buttons, one bright button on a screen, pictures on the hub's tiles (`Hub.art`), locked battles show their enemy in grey. The rules are the last block of `skin.css`.

### Part of 0.35.0, 24 December 2026, Claude: Aoi's moves without doubled drawings
- Aoi's strike (three cuts), getting up and heavy hit use the redrawn `aoi_combo_redo`, `aoi_rise_redo` and `aoi_slide_redo` frames (Drive, "Saeka sprite sources"), folders `co`, `ri` and `sd`. His ultimate in `ult.js` names three pictures of the strike by number (10, 17, 24): change them with the row.
- **All 69 weapons have painted pictures (25 Dec, preview only):** `art/items/weapon_<id>.png`, `items.py`. Shown names changed to fit the pictures: West Road Pair (Suzume), Errand Wings (Tsubame); ids and types are the same. All 37 ability cards have one too (`card_<id>.png`).
- **Seraphine, the seventh drawn fighter (25 Dec, preview only, not yet judged):** `art/motion/seraphine-film.json`; frames in the owner's Drive as `seraphine_<move>_frames*.zip`, unpack each to idle, dash, combo, line, mend, power, ult, flinch, slide, launch, rise, win, then `film.py seraphine <folder> 88`; effects `seraphine_fx.zip`, `glow.py`. She steps up to the enemy now (no longer in `RANGED`) and strikes three times with the quill. Heal = `mend` (`helpOf` gives her `cast`), pages (`seraphine-page`) and petals (`seraphine-petal`) on her side; Unwritten Line leaves `seraphine-line`. `OWNX` has a new key `e`: what a fighter's weapon leaves in the air. Her ultimate (`SET.seraphine`, 3.6 s, `moonlake`): pages rise, she writes in the air, one stroke, and while the ink is wet everything is paper and silhouettes; then petals. A new drawn fighter must be added to `MOTION` in `sprite.js`, or they run off the screen. `skip` for `idle` keeps every second drawing so the sheet fits.
- **Jin's cutscene (25 Dec, preview only, waiting for the owner's verdict):** `dist/art/c-jin.mp4`, 7.2 s, one shot, ends white. Silent take `art/cinematics-src/jin-one-shot/1.mp4`, sounds by `clipcut.py jin ../art/cinematics/jin/ult.mp4` (the rain stops with the drops at 1.5 s; the cut at 5.04 is slashes, no ringing metal), then `tools/clips.py`. His voice is `jin-clip1` at 1.6 s. Known: the picture is soft for a moment in the cut, and the town behind him changes under the white flash.
- **Homura's cutscene** (`dist/art/c-kael.mp4`, 7.2 s, one shot, ends white): the silent take is `art/cinematics-src/homura-one-shot/1.mp4`, sounds by `clipcut.py homura ../art/cinematics/homura-infernum/ult.mp4`, then `tools/clips.py`. The owner approved the four key pictures, not yet the clip.
- Aoi's ultimate is one flowing take now (`u1`, `aoi_ultone_redo`): the row `cross` holds pictures 0 to 28 (standing up again, 29 to 41, isn't shown) and `SET.aoi` runs through them.
- First Form is put together: the new wind-up (`fo`, `aoi_form_redo`), his old level cut and lunge (`af`), and the strike's last pictures (`co`) to stand up again. It hits twice, at .46 and .80.
- Jin's power-up (`pw`, `jin_power_redo`) fall (`la`, `jin_launch_redo`) and getting up (`ri`, `jin_rise_redo`) are new too. His ultimate (`u1`, `jin_ultone_redo`, 82 pictures) is one take now: calm walk (sheet pictures 0-22), draw back 23-27, the double cut 28, held 29-33, lowering 34-39; `SET.jin` names these numbers.
- **Nyxara fights with both blades** (owner's choice, 24 Dec 21:59): long sword in the right hand, crescent sword in the left, as in `cast-revamp/nyxara/design.png`. The one-sword text in `MOVES.md` no longer counts for her. Combo: crescent up, long sword level, both down. Crescent Step: hook and draw cut. Veil Cross: arms crossed, opened into an X. Borrowed Moon: blades joined overhead into a ring. Moonfall: rises, both blades as one moon, falls in one arc. Being drawn, not in the game yet.
- Long video takes repeat drawings. Render at about double length and drop the repeats.

### 0.34.0, 24 December 2026, Claude: Homura and everything from the preview
- Released on the owner's word (24 Dec 18:29). This and the next section list what came with it. The owner has not judged every part one by one: card rules, voices and the painted weapons are first versions, so expect changes.
- Homura has all thirteen moves, getting up included (`kael_rise`).
- `art/motion/kael-film.json`: stance, walk, strike, Ember Fist, Throne's Decree, ultimate, knocked out and flinch from the pictures drawn on Rafael's PC.
- His painted fire: `kael-claw` (sword arc), `-spark` (Ember Fist, hits), `-lava` (Throne's Decree, one arc to each enemy), `-aura`, `-slam`, `-dragon`. `OWNX` in `effects.js` says which of them stands in for his old pixel effects.
- `SET.kael` in `ult.js`: Dragonwake in the throne hall, which turns to its burning version (`throne_boss`) when his claw hits the floor. His painted dragon (`kael-dragon`) climbs out behind him, roars and burns away, and stone slabs (`kael-slam`) break up under the enemies.
- `tools/motion/film.py`: 28 more rows above the frame (`HEAD`), so a raised fist or sword is no longer cut off. Feet and size stay the same.
- `tools/motion/glow.py`: `green` for effects drawn on green, `body` for a solid figure on black.

### Part of 0.34.0, 24 December 2026, Claude: moves, particles, card intro, voices, card rules
- **More fluid moves (24 Dec, owner: "make sure that the sprites match up and the animation works well! Fluid"):** `"flow"` in `art/motion/<id>-film.json` shows every drawn picture between the chosen ones (stance 9 to 23 pictures a second, moves up to about 20), without moving a hit. `"skip"` leaves out wrong drawings. The full row is called `<move>~` and only `fight.js` plays it (`flow_`); the scenes of the ultimate name pictures by number and keep the short row. `python3 tools/motion/check.py [ids] --sheet <folder>` measures every move: jumps, repeats, joins to the stance, ground line, height. Run it on every new fighter. `G.fits` gives phones with little memory the sheets at two thirds. Aoi's and Jin's clips repeat every second picture. Aoi's `ap` (guard) now uses `aoi_power_smooth2_frames` from the owner's Drive; the rest is being drawn again on the owner's PC, without painted sword trails.
- **Saeka's ultimate as one shot (24 Dec 14:28, waiting for the owner's verdict):** `clipcut.py one` lays the sounds under one unbroken 8 s take made from his four pictures. The take is not in the repo yet: it goes in `art/cinematics-src/saeka-one-shot/1.mp4` (draft: project file `saeka-ult/saeka-ult-one-shot.mp4`). A snap at 3.2 s and a jerky X are being fixed. No growl or voice in it.
- **Saeka is UR (24 Dec, owner's word, 12:28):** `ginka` in `data.js` (1290/204/96/118), a second passive (Second Claw), harder Iron Claws and ultimate, and her own ultimate card `off-the-leash`. She scores 110 in `test/rarity.mjs`' fight, level with Renka. She comes from the Standard Veil, whose UR 1% is now shared by three. A banner of her own is the owner's choice, not decided. Players who own her keep her, with the new rarity. The news entry and the release steps wait for his word to go live.
- **Painted element bursts (24 Dec):** `dist/art/x-fx.js` holds seven painted effects of 15 frames every fighter shares (`fx-fire`, `fx-splash`, `fx-leaves`, `fx-void`, `fx-bolt`, `fx-ring`, `fx-dust`), made by `tools/motion/sheets.py` from `fx_<name>_sheet.png` in the owner's Drive. `blast()` in `particles.js` puts one at the heart of each burst, with fewer loose particles around it. Smoke and embers were drawn too, but their shapes are not good enough.
- **Sounds the owner sent back (24 Dec, 11:39):** 26 of the new ones "don't fit yet". He kept steel, drums, coins and hard hits. What fell out was wood, leather, cloth, bubbles and shimmer, and hits where a punch buried the element. `tools/sounds/options.py` makes three versions of each (steel and drum; glass; clean, air and deep bass) for his sounds page. At 11:57 he picked 19 of them: they are in `real.py`, don't change them without asking. None fitted for `buy`, `level`, `unlock`, `drink`, `reveal-blaze`, `charge-full` and `fire-hit`: `options.py` holds a second round of three each, and the game still has the old ones until he picks.
- **Jin, the fifth drawn fighter (24 Dec):** `art/motion/jin-film.json`; frames in the owner's Drive as `jin_<move>_frames*.zip` (the newer set, idle in four parts), same way as Toma, his skill folder is `talon`. His ultimate (`SET.jin`, 3 s, in the `storm` place): the painted rain stops in the air, he walks through it with four small cuts, one double cut turns everything red and black, and the blow lands when the rain falls again. Effects `jin-rain` and `jin-cut` made by glow.py.
- **Saeka's clip, the owner's verdict (24 Dec 08:52):** likes the animation, but not "the random attacks", and it is "not one full motion". It is being redone as a single take without cuts and with one attack only, the X. Show it to him before it goes in. At 09:00 he called her face animation "cinema level": that shot stays unchanged. At 09:04 he asked for attacks like in her in-game ultimate (three connected claw swings, then the X), more attack effects, and an X that goes into white so it runs on into the fight.
- **Clips end in white (24 Dec):** after a clip there is no `blow` shot any more. `Clip.white()` lays the same white over the fight and lifts it, the fighter already stands at the enemy in the last pose of the ultimate, the hit lands in it, and `F.slate()` shows the name. A tapped-away clip still gives the full drawn scene. So every clip must end in pure white. Test: `e2e/clip.mjs`.
- **Sounds, second overhaul (24 Dec, 10:08: "the ta daaa sound is so jarring I want to rip my ears out").** Causes: a brass fanfare on wins and top reveals; one reveal sound for about 30 menu moments; chords still made in code while the recordings loaded. Now there is no brass, harp or jingle, and no sound made in code at all (the "Classic" setting is gone). `src/view/sound.js` lists which sound goes with which moment; add a new moment there, never reuse `Snd.reveal`, which is for summons only. Soft notes are only E and B (`tone` in `real.py`), so menus don't clash with the music. Hits have a sharper start and a shorter tail (`shape`), and deep tones are turned into overtones a phone can play (`bass`). When big sounds land together, the first keeps the room (`SX.play`). `node e2e/heard.mjs` lists every sound the menus, a fight and an ultimate ask for. He judges them by ear on a page of their own (source not in the repo).
- **Look of the clips (24 Dec, 09:12, from a reference clip of the owner's):** "less cgi looking". Hand-drawn 2D anime: flat hard-edged shading, bold line art, teal and pale yellow fire as drawn shapes, one or two frames in flipped colours on a hit, held poses with fast snaps. Her approved outfit and the face shot stay, and it remains one motion without cuts.
- **Toma, the fourth drawn fighter (24 Dec):** `art/motion/toma-film.json`; frames in the owner's Drive as `toma_<move>_frames*.zip`, same way as Tsubame, his skill folder is `ink`. The run in battle comes from the skill's sprint. His ultimate (`SET.toma`): the map he throws swallows the screen, he draws a line through the enemies' ink shapes, stamps a red X on them and walks off while it goes up. His painted effects (`toma-map`, `toma-line`, `toma-x`, `toma-slam`, made by glow.py) are in; `<id>-line` is laid on the floor during a first skill if a fighter has one. Not yet judged by the owner.
- **Tsubame (`pell`), the third drawn fighter (24 Dec):** all eleven moves drawn on the owner's PC (`art/motion/pell-film.json`, frames in his Drive folder as `pell_<move>_frames*.zip`; unpack each move to a folder named idle, dash, combo, talon, power, ult, flinch, slide, launch, rise, win, then `film.py pell <folder> 82`). `combo` in a film json may hold more than three times: the first is skipped, each later one is a light cut. `film.py` takes a stance of 11 to 19 frames. Her ultimate shows her throwing both blades into the storm; they come back as a hawk of wind (`SET.pell`, no clip, she is an R). Checked frame by frame, not yet judged by the owner.
- **A place that is really filmed (first test: `alley`, story 1-6).** `tools/motion/loop.py` takes only the moving parts of a small looping H3 film and keeps the sharp picture for the rest (0.3 MB). `LOOPS` and `Loop` in `places.js` pour it over the painting; battery saver, reduced motion or a missing film leave the still. One film took the PC 95 minutes, so decide with Raf which places deserve one.
- **Voices for eleven more fighters** (Nyxara, Homura, Seraphine, Vorr, Shirase, Renka, Ruri, Tsubaki, Kuroha, Jin, Aoi), invented and spoken by Qwen3-TTS on Raf's PC, named in Credits. The takes in `art/voices/` are a first pick by measurement: Raf chooses. Swap the wav, run `tools/sounds/voices.py`, build.
- **Chapter 1 has its own places**: new paintings of `office`, `hall` and `moonlake`, and new places `roof` (1-5), `alley` with `alley_boss` (1-6, 1-7), `dockship` (1-9 to 1-12) and `raid` (1-13, 1-14), placed through `PAINTINGS` in `story.js`. They are fought on as they are, so `office` and `moonlake` left `ARENA`. Story scenes show more of the painting now (`vn.js`: horizon at .44, zoom 1.09).
- **Weapon screens.** The banner tab shows the weapon's owner (`withPerson`), and the pull result has its own layout (`[data-m=wsum]` at the end of `skin.css`): it had lost its styles and the headline sat on the weapons.
- **Sounds of its own for the sealed card** (`seal-land`, `seal-beat-a/b/c`, `seal-break`, `seal-shatter`) and a deep layer under the blow of UR and LR ultimates (`ult-quake`). All from the same CC0 recordings, in `tools/sounds/real.py`. Raf has not heard them yet.
- **Saeka's ultimate clip** (not in the game: Raf judges it first). The eight shots are in `art/cinematics-src/saeka-de-colmillo/`; `python3 tools/motion/clipcut.py ginka out.mp4 [voice.wav]` cuts them together (5.3 s) with sounds and a flare on each hit. After his yes: write it to `art/cinematics/saeka-de-colmillo/ult.mp4` without the voice, run `tools/clips.py`, build, and set her ultimate's place to `moonroof`.
- **Painted pictures for weapons and cards (first ten: six weapons, four cards; Raf judges the style before the other 95 are painted; the briefs are in his Drive).** Put `weapon_<id>.png` (on plain green) and `card_<id>.png` (3 by 4) in `art/items/`, run `python3 tools/motion/items.py`, then build. `cimg` and `pic1` in `src/view/cards.js` and `wicon` in `arms.js` show the picture and keep the old symbol for whatever has none. Technique cards show theirs in the hand too. Six cards in hand no longer cover the squad.
- **Particles** (`src/view/particles.js`): every element throws its own things. Fire leaves flames, embers and smoke, water splashes and falls back, grass throws leaves, storm crackles, void bursts into dark splinters, steel sparks and grit. `blast(el,x,y,{pw,gy,dir,dirt})` is the one call. New shapes `smoke`, `flame`, `shard` in `gl.js`. Battery saver and reduced motion halve the count.
- **Card intro** (`src/view/cardin.js`): before a fighter's film, a sealed card falls out of the light. SSR takes two heartbeats and UR three, and each one turns the light a colour closer to the true rarity. Then the card breaks and the fighter's shadow steps out. It takes the place of the short silhouette in `Show.Reveal`. LR keeps its own moon film. A tap skips it. Both card pictures are drawn in code, once.
- **Ability cards** (`cards.js`, `battle.js`): the general cards no longer just add a few percent. Most now carry a rule (`twist`): a perfect tap pays back a spark, lightning jumps to two more enemies, poison spreads, Verdict Ray burns every spark for damage, Sanctuary raises a fallen ally, Rift Devourer steals energy. Names, rarities and slots are the same, so saves are untouched. Checked with 200 even fights per card: a UR card is worth clearly more than an SR one. Rafael has not judged the list yet.
- **Paintings that move** (`STIR` in `places.js`, shader `FB` in `gl.js`): lamps and fires flicker, water ripples, leaves sway, hot air shimmers and clouds pass, all inside the painting itself. One line of five numbers per place. No download. Off in battery saver and reduced motion. `moonroof` (Saeka's burning city) is in, but nothing uses it until Rafael has judged her clip.
- **Attacks with weight** (`dash` and `heft` in `fight.js`): every fighter sinks back, leans into the run, kicks up dust, draws back and throws the whole body into the blow. Fighters with drawn moves only get the dust. A ring no longer starts as a white disc, so a blow doesn't hide who it hits.
- **Voices** (`src/view/voice.js`, `tools/sounds/voices.py`): a fighter can speak on the reveal and on the ultimate. Put `<id>-ult.wav` and `<id>-reveal.wav` in `art/voices/`, their words in `lines.json`, run the tool and the build. The words on screen follow the voice. Each fighter is a small file of their own (about 70 KB), loaded when needed. Settings has a Voices switch. Only invented voices or Rafael's own. Saeka's first takes are in as a placeholder until he picks.
- Rafael asked (24 Dec, 01:58 and 02:02) for: new places for all of chapter 1, more sounds, animated summon scenes for the most important cards, better animated attacks, moving places, voices on ultimates and reveals, painted pictures for every weapon, and a complete overhaul of the ability cards.
### 0.33.0, 24 December 2026, Claude: Saeka UR, the picked sounds
- **Saeka is UR** (owner's word, 24 Dec): stats, second passive `Second Claw`, ultimate multiplier 1.5, signature card `off-the-leash`. She stays in the standard pool until the owner has decided whether she gets a banner of her own.
- **Second sound overhaul:** 120 recorded sounds with the 19 the owner picked. `sound.js` names a sound for every moment (`cue`, `Snd.ui`, `Snd.reveal`, `Snd.thrown`), nothing is made in code any more, and the setting New/Classic is gone. Seven sounds are still being chosen (buy, level, unlock, drink, reveal-blaze, charge-full, fire-hit).
- **Sounds are MP3 now, not M4A.** Files with M4A inside can't be reviewed on the public page, and one such file locks out everybody outside the owner's account (0.31.0 and 0.32.0 had that). Read the warnings after every publish.
- The other drawn fighters (Tsubame, Toma, Jin), painted effects, card rules, voices and new places are still in the preview branch `claude/0.30-motion-sheets` only.

### 0.32.0, 24 December 2026, Claude: Saeka's cutscene
- **Live** on Rafael's word, 24 December 14:41 ("Actually put it live"). Only the cutscene and what it needs: the rest of branch `claude/0.30-motion-sheets` (redrawn Tsubame, Toma and Jin, his 19 sounds, new card rules, voices, painted cards, chapter 1 places, Saeka as UR) is still a preview.
- `dist/art/c-ginka.mp4`, 8 s, one unbroken shot made with MiniMax H3 from his four pictures, source in `art/cinematics/saeka-de-colmillo/ult.mp4`. A clip ends in pure white, `Clip.white()` carries it into the fight and the hit lands in it. A tap skips it: the fighters then act the ultimate out, now over the same burning city (`moonroof`).
- The sounds are now in eight files, `sfx-1.js` to `sfx-8.js`: a public page with hundreds of data: addresses in one file can't be reviewed, and then nobody outside the owner's account can open that version. Keep that in mind for every file, and read the warnings of a publish.
- Music stays low for the whole clip, and the general sting is left out when there is a clip.

### 0.31.0, 24 December 2026, Claude: Aoi's ultimate, new sounds, credits
- **Live** on Rafael's word, 24 December 01:30.
- Aoi's ultimate opens with a drawn face build-up (`aoiFace` in ult.js, seven pictures in `aoi-eyes`): calm, eyes open, narrow, clenched teeth, then a dive into the eye until it burns. All MOSS drawings, no H3. `set` is now 4.95 s and the film's own times start after 1.65 s.

- **New sound effects (24 Dec).** 93 sounds in 264 versions, built from 208 public domain recordings (`tools/sounds/real.py`, list in `art/sounds/SOURCES.md`), replace every beep made in code and the old 71 sounds. All fighters' own effects now have a sound; before, most basic attacks and skills had none. Chosen by measurement, so Rafael's ear decides. The last step of the mix (`unlock` in audio.js) is now a gentle limiter: the browser's own setting flattened every hit.
- **Licence of the moves (settled).** Fighters' movement frames are made with MiniMax H3. Its licence leaves out the UK, but MiniMax approved the owner's own request in writing on 24 Dec 2026 (he has the email), so H3 may be used for new moves. It asks us to say what is made with AI and pass its use rules on: that is the line in Settings and the Credits window (`credits` in app.js). Don't remove them. Before real money is taken in the game, ask MiniMax whether that is covered. Wan 2.2 was tested beside it: good for a big cut, weaker for a crouch.
- Aoi's ultimate has a close-up of the eyes before the last cut, a painted flame that rips across the whole screen, and a blast (`aoi-eyes`, `aoi-rip`, `aoi-blast`). `set` is 3.6 s. `glow` in the film json takes finished stages with `px` (see `sheet` in glow.py). If `film.py` runs again, `set` comes from the json.
- Drawn body clips from the owner's PC are in: fire charge, wind-up, full cut and a one-knee landing (`cross` and `ult`, source folder `nu`).

### 0.30.0, 24 December 2026, Claude: moving fighters and painted places
- `PAINTINGS` in `src/core/story.js` swaps a general place for one painted for that part (wreck, throne, siege, undercroft, grove, icethrone). A row only works once the place has weather in `AIRS`; the painting also needs its `HORIZ` line.
- The tower, Reliquary, rift and later road battles now walk through several places (`WAYS`, `ROADS` in `src/view/places.js`). Unpainted names are skipped.
- `Living` already has the moving parts for all six.
- Aoi has painted fire: `glow` in `art/motion/aoi-film.json`, built with `tools/motion/glow.py aoi <folder>`. Pictures on black can now stand on the ground, be mirrored, and a curved cut can sweep.
- A tap on an ultimate clip skips it, and the fighters then act the move out themselves (`toSet` in ult.js). The owner asked for this. `node e2e/clip.mjs clip.webm` checks it.
- `place.py` softens the brightest parts of a painting. Places painted with a calm floor are in `OILS` (places.js) and get less softening in a fight. Second paintings for bosses are in `BOSSP` (living.js).

- **Checked:** 222 rule tests, all browser tests at 844, touch, Rift Runs and the two moving fighters' falls at 700 too, and a robot new player to part 18.
- **Live** on Rafael's word, 24 December 00:40.

### Part of 0.30.0, 23 December 2026, Claude: motion sheets
- **Asked for:** the movement and impact of the owner's concept sheets, for the fighters we have.
- **Changed:** Saeka has 38 new frames: dash, three-hit combo, spin and slam, special. Craters, flying stones and dust for heavy blows, and speed lines on every dash. Tools in `tools/motion/`.
- **Second sheet (18:00):** a flinch, a knockback slide, a launch and fall, getting back up, and a win pose, from the owner's sheet of fallen poses.
- **Known limits:** her sheets are small copies, so both were redrawn four times larger by an upscaler (`tools/motion/upscale.py`) after the owner found the sprite poor. A few specks of backdrop remain by the arcs of light. Single large poses drawn on the owner's PC (MOSS, 1024 x 1024) are the likely next step.
- **Third version of Saeka (19:55):** drawn and animated on the owner's PC, much better than the Gemini sheets. The combo is a real clip, the other moves are single drawn poses until their clips arrive.
- **Fighters stand out from the place (20:15), asked for by the owner:** in a fight the place is softened, paler in the middle and darker at the edges (`calm` in `G.bg`, `CALM` in places.js), every fighter has a thin light along the top edge (`rim` in `spr`), and the falling specks are fainter. Same for all stages. Menus and story pictures are unchanged. Preview, not live.
- **Aoi's ultimate, second version (23:45):** the owner found the first one soft (it had a slow breath and a bow). Now: crouched and burning, six fast cuts from both sides, one that goes through everything, and the explosion behind the back. No bows for Aoi, also not after a win. `raw` in a film json leaves out the portrait shots and uses the fighter's own fire colour. The owner said (23:34) to put 0.30 live once more, varied, story-fitting and moving backgrounds are in.
- **Places that move (23:20), asked for by the owner:** `src/view/living.js` draws moving parts over a battle place (lightning, fog, lantern flicker, embers, light shafts, water glints, petals), all from the clock, no download. A boss with a new rule, or the leading enemy at half its health, calls `Living.rouse()`: the place turns darker and redder, or fades to its second painting `p-<name>_boss.js` if the name is in `BOSSP`. `G.bg` takes `alpha` for that fade. 14 repainted places and 6 boss versions are being painted on the owner's PC (bg_*.png in his Drive folder); add each with `tools/motion/place.py`, then its horizon in `HORIZ`.
- **Aoi, the second drawn fighter (22:50, in progress):** `art/motion/aoi-film.json`, drawn on the owner's PC like Saeka. New in a film json: `gap` (seconds between the cuts of a first skill that stays on the ground: each hit gets its own slash, no ground slam) and `reach` (how far from the enemy the fighter stops; 34 if left out, 50 for a katana). `F.edge()` draws the fighter's own `<id>-claw` or, until that exists, the ordinary slash in the element's colour. `set` is the length of the ultimate's own scene (`SET.aoi`), `tall` where the health bar sits. All moves are drawn; the flame effects (glow section) are still to come. The owner's order: Aoi, Pell, Toma, then the rest of Jin, then a play test, and only then a low side-on camera (first try on branch `claude/side-camera`, his reference is in the project files).
- **Sharper and bigger (20:40), after the owner asked about showing her detail:** film sheets are now trimmed and packed at 1.5 times the detail (`sharp` in the film json, `at` in films.js), in less memory than before. A small strip for the pages is in the same file (`ART.l`). All fighters stand 22% larger (`DEEP`, bosses 5.4), the camera goes nearly twice as close in attacks (`lens`), and strong phones draw at up to 2200 pixels wide; Auto graphics still steps down on slow ones. Her dash, knockdown and getting up are drawn clips now. Preview, not live.
- **Leap slam and win pose (20:45):** both are drawn clips now. Still single poses: knockback (`heavy`), the howl (`aura`), the rake (`cast2`) and the ultimate, clips to come.
- **Her own ultimate scene (20:50):** `SET.ginka` in ult.js replaces the general blade scene: a howl, three passes with the claws, arms crossed, then the X. The X slash (`ginka-cross`) is used nowhere outside her ultimate. First take of the drawn ultimate frames, a livelier one is coming.
- **Painted effects and a new place (21:00):** claw trail, X and hit spark are paintings now (`tools/motion/glow.py`, "glow" in the film json; `claws.py` is the older drawn version). Knockback and the howl are drawn clips. So are the ultimate (`cross`, used only by her scene; the eight `ult` frames are for the shared shots) and the somersault in the leap slam. `film.py` stores a picture used by several moves once. New place `aurora`, a bright snow forest from the owner's PC (`tools/motion/place.py`): stage 4, the Rimeguard battles and Saeka's ultimate. On bright snow the light edge is weaker (`rim`), because it hides the claws. The second painting, with a higher horizon, is in use since 21:15. Her aura, crater and dust are paintings too.
- **Next:** the rest of her clips, then the other fighters. Sheets from Gemini only for the moves. Prompt and moves: https://claude.ai/artifact/HrvwfJrspSijusKbXmevv2

### 0.29.0, 23 December 2026, Claude: Rift Runs and the leaderboard
- **Why:** first in the study of other gacha games. The owner liked it, asked for a leaderboard in the profile, and asked for the release.
- **Changed:** a new mode under Events. Three fighters, a road that forks, one of three blessings after each fight, 32 blessings, eight odd events, campfires, allies and guests, ten depths, a weekly reward track. Windows are now centred when they hold long text. A Leaderboard tab in the profile: ten story rivals who climb through the week, your own best runs, and friends added with a score code.
- **Checked:** rule tests, all browser tests at 844, the new one at 700 too, and a robot player for the difficulty.
- **Not done:** scores from all players. The public page can't save visitors' data, so that needs the server in docs/SERVER.md, which the owner decides on.

### 0.28.0, 23 December 2026, Claude: roads that fork, friendship, the Longest Night
- **Asked for:** maps with forks, keys and lasting uses for coins; friendship levels; an event with its own map.
- **Changed:** one fork a day on every chapter road, keys and weekly vaults, a camp with five things to build. Friendship with five levels for every fighter, treats, gifts, and a first scene for ten of them. An event from 23 December to 10 January with 16 places, eight lamps, three scenes and a shop.
- **Checked:** 202 rule tests, all browser tests at 844, the new one at 700 too, a robot new player to part 18, and a robot player for the event's difficulty.
- **Live** on Rafael's word, 23 December. Friendship scenes 2 and 3 are Gemini's.

### 0.27.1, 23 December 2026, Claude: chapter 1 staged, menus one at a time
- **Asked for:** an honest view of the new chapter 1, and improvements to the game.
- **Changed:** chapter 1 has its three choices, with replies, and Kairi remembers one of them in 1-13. Five new places: Tokyo office, bell hall, moon under the lake, and night versions of the Academy and dock. Fighters appear when the narration describes them. New players start with Story only; Party, Fighters and Shop open after 1-3, Summon after 1-4, Battle after 1-7, Events after 1-8, Weapons after 1-10. Old saves are not affected.
- **Files:** `tools/story/import.py`, `tools/places/rooms.js`, `story.js`, `save.js`, `vn.js`, `hub.js`, `app.js`, `places.js`, `c01.md`.
- **Checked:** 190 rule tests, all browser tests, a robot new player to part 18, pictures at 844 and 700 wide.
- **Released:** on Rafael's word. `STORY_V` was not raised, so nobody's reading restarts.

### 0.27.0, 23 December 2026, Claude: music for summons, a title screen, story words and bells
- **Why it was silent:** `UI.pull` and `Arms.pull` stopped the hub song and started nothing. They now start `Score`.
- **The score** (`tools/sounds/cues.py`, 2 MB in `dist/art/m-pull.js`): the owner did not like a first version composed in code, so it is now cut from his songs. Decree of the Frozen Peak has a hush and three steps up to its top; `Score.go()` jumps to the next step on each cut, always from a downbeat. An LR arrives to the last chorus of Crown of Cold Iron. It loads on the summon and weapon screens and is dropped on leaving. The Music switch and Sound switch both apply.
- **The opening** (`dist/art/m-title.js`, 1.4 MB): Crown of Cold Iron from its first bar. The veil parts on the first tap, the name lands on the second hit, the light on the third, and the whole orchestra comes in at 14.8 seconds. Press start ends it on the song's last chord.
- **The film:** the gate breathes on the beat, the prompt counts the three cuts, a heart beats under the shadow, stars climb a scale, and the results play as notes. Odds and length did not change.
- **Title screen:** the first touch unlocks sound in browsers. Pressing twice skips the dive. Tests go through it in `e2e/open.mjs`; pass a third argument to stay on it.
- **Story:** `import.py` now carries bell cues as `['*','bell']`, or `felt` for a silent one. Status windows about killing, a refused oath or a sealed name have a red edge. No story text changed, so `STORY_V` stays.
- **Checked:** `e2e/title.mjs`, `e2e/storycues.mjs`, `test/words.test.js`. The music was checked by measuring it (pitch, loudness, clipping), not by ear.

### 0.26.0, 23 December 2026, Claude: bosses that change mid-fight
- **Why:** the assessment found that no boss ever changed how it fought. Live since 23 December on Rafael’s word.
- **Files:** `src/core/turns.js` (rules, numbers, and which boss has which), `change()` in `src/core/battle.js`, `turned()` in `src/view/fight.js`, `test/turns.test.js`, `e2e/turns.mjs W H tag` (pictures of all seven).
- **Rules:** one at a time, the new one replaces the old. A Broken boss waits. With a round limit the change also comes after 40% and 70% of the rounds, because the raid boss never gets down to 60%.
- **A fighter's element is now `u.el`** in a battle, not `byId[u.id].el`, because a boss can change it.
- **Balance:** plain squads win story boss fights a little less often than before. `tuning.js` was not touched. The raid boss takes between 6% less and 9% more damage.
- **Not done:** the sixteen road battles have no changes yet.

### 0.25.0, 23 December 2026, Claude: the story map, coins and skill levels
- **Asked for by Rafael:** visual novel scenes in places on a map, like the board maps of older fighting and card games, with items, a cash currency and sometimes gems on the nodes, so that there is more to do with stamina.
- **Files:** `src/core/trail.js` (rules and every number), `src/core/meets.js` (the ten meetings), `src/view/trail.js` (screen), `test/trail.test.js`, `e2e/trail.mjs W H tag` (pictures), `e2e/road.mjs` (a hand on the map).
- **The road:** story nodes are passed once, in order, and never need a side node. A side node must be cleared to walk over it, except the trader. The hoard is only reached past a guard.
- **Costs:** 3 stamina for a cache, 5 for a fight, nothing in chapter 1. A whole road is about 31 stamina and pays about 1,100 coins in chapter 2 and 2,400 in chapter 10.
- **Coins:** `S.coins`. Any won fight also pays 6 for each stamina. They buy skill levels (3% more for each, up to level 10, one level for every 4 fighter levels) and the trader's goods, with one Veil Tea a day in all.
- **Save:** `S.trail` (places, what is done today, once-only gifts), `S.sk` (skill levels), `S.seen.map`.
- **The patrol** (found by Rafael in the preview): its first place was worked out from where you stand, so it leapt across the map at your first step, and it slid in its standing pose. `pinRoam` now writes its place down before anything moves, it walks and faces its way, and slipping past sends it walking off (`awayPath`). `e2e/road.mjs` films it.
- **The old list** of parts is behind the List button.
- **For the writers:** meetings are the one place where Claude wrote dialogue. Gemini may rewrite them in `src/core/meets.js`.

### 0.24.0, 23 December 2026, Claude: Seam Sight, clips and calmer story scenes
- **Asked for by Rafael:** study the whole game, make the gameplay deeper, play ultimate scenes in battle, and fix dialogue that feels rushed. Assessment: https://claude.ai/artifact/GyGZHnefwvprYRer3XEntx
- **Why seams:** in about 23,000 test fights a player choosing moves at random won as often as a careful one (99%). With seams and an ordinary R and SR squad it is 95% careful against 85% random with decent taps, and 89% against 51% with weak taps.
- **Files:** `src/core/seams.js` (rules and numbers), `src/core/battle.js` (`reseam`, `job`, `helper`, `takeAim`, `read`), `src/view/fight.js` (badge, aim face, marked cards), `UI.seamHelp` in `src/view/app.js` (shown once, `S.seen.seam`).
- **On or off:** a fight has seams only with `opts.seams`. Everything has it except story fight 1-3, the first one.
- **Clips:** `tools/clips.py` turns `art/cinematics/<fighter>/ult.mp4` into `dist/art/c-<id>.mp4` and writes `src/core/clips.js`. `src/view/clip.js` plays it before the blow. Missing, slow or broken clips give way to the drawn film. Tap to skip.
- **Story:** the importer opens a part with up to two sentences of its Chronicle body when the script has no narration first, and keeps short directions such as "quiet" beside the name (field `how`). Text is a little slower and pauses after sentences. No line of the story was rewritten: Gemini has that job.
- **Balance:** `src/core/tuning.js` made again by `test/encounters.mjs`. Tower, trials and rarities checked. The raid boss takes about a third more damage than before.
- **Checks:** `test/seams.test.js`, `e2e/seams.mjs W H tag` (pictures), `e2e/clip.mjs <test clip>` (Chromium here can't play MP4, so give it a WebM).
- **Known:** `e2e/plates.mjs` reports one small overlap at 1024x768 in the biggest story fight. 0.23.0 has it too.

### 0.23.0, 23 December 2026, Claude: the player's profile
- **Asked for by Rafael:** a profile with progress, favourites that can be changed, the most played fighter, hours in the game and the usual rest.
- **Files:** `src/core/profile.js` (rules), `src/view/profile.js` (screen), `test/profile.test.js`, `e2e/profile.mjs` (pictures), part 8 of `e2e/run.mjs`.
- **Where it opens:** the level badge on the hub, and Profile in the menu. It is not one of the nine swipe screens.
- **Save:** new field `S.me`. Older saves start at zero, because earlier fights and hours were never written down.
- **Time played** counts only while the game is on screen and somebody has touched it in the last five minutes.
- **A raid** counts as a battle fought but not as a win or a loss. A battle that is left isn't counted.

### 0.22.0, 23 December 2026, Claude: a shop, gear, stars and Rafael's music
- **Asked for:** "flesh out the games ui, the game engine and begin to flesh out adding things that can be monetised a shop and so on", with the new music in Drive.
- **Changed:** The shop is new: offers, gem packs, a four-week season road, supplies, looks (timing ring, veil cut, hub music) and recruits, with a purchase list and a monthly limit. It is a test shop and takes no money. Fighters wear gear, won in a new daily dungeon, the Reliquary. Road battles have three stars. Ten of Rafael's songs replace the old music, except the first hub song, which stays as "Classic".
- **Files:** `src/core/shop.js`, `gear.js`, `marks.js`, `music.js`, `src/view/shop.js`, `gear.js`, `tools/sounds/tracks.py`, `e2e/shop.mjs`, `e2e/all.mjs`.
- **Checked:** 139 rule tests, all seven click-through parts with zero console errors, touch tests, every new screen looked at in 844x390 and 700x390. A robot player tried every star goal and every hall of the Reliquary.
- **Fixed on the way:** `npm test` also started the balance tools, which rewrote `data.js` and `tuning.js` without saying so. It now runs only the tests. Both files are unchanged in this release.
- **Not done or not tested:** Nobody has listened to the loops: they were cut by measurement, and each song was given its place by its title and style. Not tried on a real phone. Real payments, refunds and age checks do not exist. Halls three and four of the Reliquary may be too easy for a full level 24 or 35 squad: the robot player won every time.
- **Next:** Prices (R6), then the weekly boss with phases.

### 19 December 2026, Claude: status check, notes brought up to date
- Checked every repo. No new commits since 18 Dec 22:00 from anyone.
- START-HERE.md has a new "What's being worked on" table: every open job, who has it and where it is tracked.
- Closed issues #1, #2 and #3: they were finished in 0.7.0/0.8.0, 0.11.0 and 0.20.0.
- Still not in the game: 26 MOVES.md gap effects, Gin's and Sumire's basic attacks, and 24 of Echo's sounds (summon reveals, level and star up, some status sounds, stage intro and outro, weather). Listed in START-HERE.
- Bionic's pull request #15 waits for the fixes asked on 18 Dec.

### 18 December 2026, Claude: the women, one picture each
- The four sheets in `art/women/` (repo: `art/character-designs/women/`) are cut into 16 pictures, one per woman, named after her: `art/women/individual/<name>.png`, 314 x 720 each. The sheets are unchanged. `individual/README.md` lists name, rarity and sheet for each.
- Nothing in the game changed.

### 0.21.1, 17 December 2026, Claude: second look at the tester's list

Found by testing with real touch events, a careless robot and every battle layout.
- **Strategy:** random cards at random enemies still won almost everything. New `BLOW`: an armoured leader at full energy gathers power for a turn (`wind`), then their ultimate also takes 34% of everyone's full health. Break them first and it is lost. Perfect block takes a third of it, Guard halves it. `WARD` is 40%, also on story bosses from chapter 3. Battles are tuned to last 5 to 9 rounds.
- **Touch:** a diagonal drag from the bench did nothing, because only a steep one counted. Now a card lifts as soon as the finger leaves the bench. A missed drag no longer changes screen.
- **Overlap:** an enemy's effects sit at their feet, floating words stack, and the chain counter is under the round.
- **Sound:** the Sound switch now silences music too. The swoosh on going back skips its slow start.
- Ability cards explain themselves on a long press. The + on gems and stamina shows on every screen shape.

New checks: `e2e/finger.mjs` (real touch), `e2e/plates.mjs` (60 fights at 3 shapes), `e2e/blow.mjs`.

### 0.21.0, 17 December 2026, Claude: a tester's list, all 17 points

**Sound**
- Music is recorded loops now, not live beeps. `tools/sounds/music.c` plays it (koto, strings, flute, war drums, all made from scratch) and `music.py` packs `dist/art/m-{menu,story,fight,boss}.js`. A composer's loop at `music/<track>.mp3` replaces a track. It loads before the first touch and starts with it.
- The menu swoosh belongs to the movement. It used to wait for a picture to load, so it came late or not at all. Tabs only click. Tapping the tab you are on does nothing.

**Hands**
- `Party`: bench cards can be carried onto a place (up lifts, sideways scrolls). `F.grab/carry/drop`: cards can be carried onto an enemy; tapping still works. `Press`: hold a card, portrait, enemy or fighter for its full text.
- Cards lift under a pointer and shine. Ready ultimates burn.

**Battle screen**
- The target has an arrow, corner brackets, a red plate and a double ring. Health, element and intent share one plate over each enemy, and the rows stand further apart.

**Difficulty**
- `GAP`: for each level an enemy is above a fighter, 5.5% less dealt and 5.5% more taken, up to 13 levels. `WARD`: the leader of battles 4 to 16 and of tower bosses takes 35% less until Broken.
- The 16 battles are tuned with a mixed SR and SSR squad (`ask` in `test/encounters.mjs`). Tower levels stop at 41, as players stop at 40.
- A UR and SSR squad at half the level, good timing: battle 8 won 13%, battle 16 never. At the right level it wins them all. `threat()` gives the word on each battle: Comfortable, Even fight, Hard, Deadly.

**Menus**
- The gem + opens a gem window (packs are laid out, not on sale). Element and Owned open small lists. Squad members say "In squad". The hub stands on a street, not cut-off houses over water.

Check it with `node e2e/touch.mjs [w h]`.

### 0.20.0, 17 December 2026, Claude: the whole cast in Grok's new designs, and 15 new fighters
- **Asked for:** swap every fighter to the new designs now (R4: yes), and enhance further as Grok draws more. Kling may make cinematic animations later.
- **New look everywhere:** `tools/cast/cast.py` turns `design.png` and the sprite sheet of each fighter into everything the game needs: the figure cut free of its grey backdrop (`.cut`), a sharper picture of the face (`.hd`, mixed in by `G.ch` when a figure is drawn large), a menu card, the battle sprite, and `src/core/faces.js` (eye line and home place). Figures stand free in menus, banners, story, summons and ultimates; nobody is in a square frame any more. `place(id)` shows each fighter's home behind them.
- **Gone:** the old square paintings (`.full`, `.bg`) and the old ultimate pictures (`f-*.js`). The ultimate's art shot is now made live from the figure (`SHOT.art`).
- **Battle sprites:** Homura, Seraphine, Amane, Miya, Otoha, Kozue, Urara and Koume have 50 drawn frames. The other 40 have 16 drawn poses, which the tool leans, stretches and lifts into the 50 the game plays. When a full `game-sheet.png` arrives, point `SPR` in the tool at its folder and run it again.
- **15 new fighters, off hold:** Amane, Miya, Hiiro, Ruri, Wakaba, Tsubaki, Saeka, Raika, Rin, Tamao, Koume, Inaho, Otoha, Kozue, Urara. 48 can be summoned now. Two limited banners came back with them: Winter Court (Ruri) and Red Chain (Tsubaki). Only Momiji (`kaede`) still waits, for a design. Chances for each rarity are the same; each single fighter is a little rarer, because more share them.
- **Not there yet:** attack effects of their own and signature cards for the 15 (they use their weapon's and element's), Gin and Sumire (no kit yet).
- **Strength:** `test/rarity.mjs`: R 83, SR 91, SSR 100, UR 116, LR 155 on average. Nobody new is out of line; Miya (112) is the strongest SSR.
- **Checked:** 117 rule tests, full click-through, a new player to part 10, pictures of every menu, reveals, two ultimates, story and four battles. Graphics memory peaks at about 230 MB. **Not checked:** a real phone.

### 0.19.0, 17 December 2026, Claude: a new summon, the moon gate, and weight and speed in battle
- **Asked for:** a summon that isn't basic and outdated; more movement, polish and particles in fights; a look at Grok's new sprites.
- **Summon (`src/view/gate.js`, `cinema.js`):** the pixel hero in front of a curtain is gone. The camera rushes over the sea to a giant ring of carved metal (one computed picture, no image files). The player **swipes to cut its skin, and the cut stays where the finger went** (`Show.down/move/up`, `Gate.line`); a tap cuts too, and it cuts by itself after about three seconds. The three hints are the same as before and can still lie: colour, element (`omenAt`), silhouette. Then the skin breaks like glass and the camera dives through. About 8 seconds instead of 17 when the player keeps swiping. A swipe during a hint goes straight to the next cut. Rules and odds are untouched.
- **Battle:** `F.lens()` pushes the camera in on the target and back; `#tg` follows it. Runners leave coloured after-images and dust, stop with a puff, and whoever is hit squashes for a moment.
- **Grok's art:** nothing new pushed since 09:13. Not in the game yet: 33 redesigns of the current fighters with full-body designs, and 17 new fighters (6 in batch-02, 9 in variety-sprites, Gin, Sumire). The designs stand on plain grey and cut out cleanly (tested on six). Waiting for Rafael's yes before swapping (for-raf R4).
- **Checked:** 117 rule tests, full click-through, film strips of the summon and six attacks. **Not checked:** a real phone, where the gate is the heaviest picture in the game (Settings, Graphics lowers it).

### 0.18.0, 17 December 2026, Claude: every fighter attacks in their own way, and half the memory on phones
- **Asked for:** check the game for phones, explain the server, and use the bots' newest work to overhaul attacks, skills and ultimates.
- **Attacks:** Forge FX's 90 fighter effects are in: every fighter who can be summoned has their own basic attack and ultimate, 17 SSR and above (and Kaien) also have a skill, 7 have a charge-up. `KITFX` in `src/core/effects.js` says who owns what (b, s, u, c). Soldiers use the 27 weapon effects by job (`JOBX`), anybody without their own uses their weapon (`TYPEX`).
- **Timing:** `F.launch()` starts an effect so that its hit frame falls exactly on the tap. `at` says where it hangs: `body` on the attacker's feet, `left` from hand to target, `center` or `ground` on the target. Effects drawn for a whole line of enemies (`field`) play once.
- **Ultimates:** the final blow shows the fighter's own effect, large and slow. The white flash that hid it is gone. SSR+ and LR add a screen cut. Breaking an enemy uses the new armour break.
- **On screen:** the tap ring is hollow now, so you see the blow through it. Attackers stop further from their target.
- **Files:** each fighter's effects are one small file, `dist/art/x-<id>.js` (4 to 41 KB), loaded only when they fight.
- **Phones:** a first visit downloads about 2.3 MB. Graphics memory grew from 141 to 359 MB over four battles and a look through the menus; it now stays between 150 and 211 (`MAXART`, `MAXPL`, `dropS`, `dropX`). If the phone takes the graphics away while another app is open, the game starts again at the hub with the save intact.
- **Server:** the plan is in [SERVER.md](SERVER.md). Nothing is built.
- **Checked:** 117 rule tests, full click-through, a new player to part 10, film strips of ten attacks and 24 ultimates (`e2e/attacks.mjs`). **Not checked:** a real phone.

### 0.17.0, 17 December 2026, Claude: the battle seen from behind your own side, every fight re-tuned, two navigation fixes
- **Asked for:** allies close to the camera on the left, enemies further back on the right, places that are near on the left and far on the right, fighters that belong to the scene; early fights studied and fixed; the Shop icon without its odd transition; Change squad returning to the story battle.
- **Camera (`src/view/fight.js`):** `ASPOT` and `FSPOT` hold where each side stands. `DEEP(y)` is the one rule for size at a given depth, so a fighter shrinks while running away from us. Allies have feet at 545 to 668, enemies at 414 to 525 (of 900).
- **In the scene:** each fighter casts a long shadow towards the camera and is mirrored in wet or polished floors (`MIRR`). Both are the sprite itself drawn upside down (`mirror` in `spr()`).
- **Places:** `street.js` and `open.js` now have their vanishing point at 70% of the width (`vx`). The left side is near and tall, the right side far. All 14 battle places were repainted.
- **On screen:** only enemies have a permanent bar, with a diamond for their next move and their health as a number. Allies show health on their portraits, and a bar over the head when hit or below 30%. Cards are wider, with the cost as a big number, and Sparks are one big number under the hand.
- **Difficulty (`test/encounters.mjs`, writes `src/core/tuning.js`):** it plays every story fight and battle with a plain squad (R and SR, no cards, half of the taps on time) and sets enemy health and attack until the fight has the right length and cost. Run it after any change to kits or battle rules; `show` only prints. Ordinary fights take 3 to 5 rounds and cost 10 to 30% of the squad's health, bosses 5 to 9 rounds and 50 to 80%.
- **What the study found:** the first fight of the game was lost 4 times in 10, then nothing was dangerous until the bosses; Moonhunt was won 2 times in 10 and the eight battles after it were far easier; three bosses took 16 to 25 rounds. Now the first fight is always won, Moonhunt 95%, and the longest boss is under 9 rounds.
- **Navigation:** every icon at the top of the hub opens the same quick way, and only the cards on the right use the transition. `Party.done()` is now also the back arrow, and it returns to the battle that sent you there.
- **Checked:** 117 rule tests, full click-through with two new checks, a new player to part 10 without a loss, pictures at 844x390, 667x375 and 1024x768. **Not checked:** a real phone.
- **Still missing:** fighters are drawn from the side, so they can't turn their backs to us. That needs art: G18.

### 0.16.0, 17 December 2026, Claude: fonts inside the game, one layout for every phone, wide open places, signature cards
- **Asked for:** smaller interface, fonts that look right, roomier backgrounds with nobody floating, and signature cards for the LR and URs.
- **Fonts:** Barlow and Barlow Condensed (Open Font License) are embedded by `build.py` from `art/fonts/`. The page used to ask Google for them, which a published page most likely can't do, so players saw a plain fallback.
- **Layout:** the stage is always `STAGE` (430) pixels high and the whole of it is scaled to the phone, in `fit()`. Sizes in CSS are stage pixels. Don't add `max-height` media queries. Pointer positions are divided by `G.z`.
- **Places:** `tools/places/open.js` paints ten open places in real perspective with the horizon at 36 to 40% and a clear floor. The four streets moved to the same horizon. Only `city` (the hub) is an old painting. `ARENA` sends fights away from open water and the hub skyline. `PDIM` darkens bright places in a fight.
- **Signature cards:** seven, one for each LR and UR in the game. `own` and `twist` in `cards.js`, rules in `Battle.twist()`, scenes in `src/view/sigcards.js`. Only the owner can hold one. Half of the UR card draws are signatures, but only of fighters the player has. Any of them can be made for 600 ore (900 for the LR), so nobody depends on luck.
- **Strength:** measured beside the best general UR card for an ultimate, every signature is about equal or better. When Homura, Vorr or Renka change, run that check again.
- **Checked:** 117 rule tests, full click-through, every signature scene, pictures at 844x390 and 740x340. **Not checked:** a real phone.

### 0.15.0, 17 December 2026, Claude: ability cards, a hand of cards in battle, fighters stand on the floor
- **Asked for:** scenes that fit the characters, nobody floating, and ability cards that come with summons, go on a fighter like equipment and make skills and ultimates stronger with more animation. Possibly sold later.
- **Ability cards (`src/core/cards.js`, text and numbers in one table):** 29 cards, four slots on every fighter. Technique is a new move in battle, Skill and Ultimate strengthen one, Passive is always on. Slots open at levels 10, 1, 15 and 5. One card serves one fighter and moves freely. Copies raise it to level 5, then turn into ore.
- **Where they come from:** two with every ten summons and one in five singles, **on top of** the fighters, so no summon odds changed. Also every paid trial win and every tower guardian. Odds: R 55%, SR 32%, SSR 11%, UR 2%. Everybody starts with four.
- **In battle:** each unit has its own `kit` from `kitWith(id, cards)`. Never use `kitOf` for a unit that is fighting. Moves are a hand of cards; a strengthened one shows its card's name. Using it throws the card on screen and adds its effect, more times the rarer it is (`cardHit`).
- **Screen:** the Cards tab of a fighter (`src/view/cards.js`), slots around the painting.
- **Strength:** measured with everybody wearing a full set at level 1: R 104, SR 112, SSR 115, UR 145 against 100 without cards. Copies to level 5 add 6 to 25 more. Techniques were raised after that run. `test/cards.test.js` has the rules.
- **Grounding:** the back row used to stand above the horizon. Feet are lower now (`FORM`), shadows are dark and flat instead of glowing rings, and each place lights the fighters in it (`PLIGHT`).
- **Fixed on the way:** the stage could scroll by a few pixels when something below its edge was focused.
- **Not built:** paying with real money, a card banner, art of their own for the cards (they show their effect).
- **Checked:** 115 rule tests, full click-through, new player to part 10, pictures at 844x390 and 667x375. **Not checked:** a real phone.

### 0.14.0, 17 December 2026, Claude: room on the battlefield, formation screen, summon strips, frames gone
- **Asked for:** more space for fighters and enemies, less blocky screens, a party screen where you choose who comes out, summoning like other gacha games. The owner sent pictures of several.
- **Battlefield:** fighters are about a fifth smaller and stand further apart (`FORM`, `size()` in `fight.js`). Status signs moved above the bars.
- **Party (`party.js`, new tab):** five places on a field, three in front and two behind. Drag a fighter onto another to swap, or tap a place and then a card. Dropping someone on the card row sends them back. "Change squad" opens it from anywhere and returns to the same battle. Place 1 leads and shows on the hub.
- **New rule:** the back row (places 4 and 5) is attacked 40% less often, `BACK_ROW` in `battle.js`. Targets are now a weighted draw (`prey()`), so a Bulwark really is attacked three times as often. Before, it was nearly always.
- **Summoning:** in a ten-pull only SSR and better stop for their own film. The results are ten tall strips, and SSR and better burn through the screen in their colour. A huge outlined rarity announces each arrival.
- **Look:** the studded frames are gone. Light slanted cards, dark glass and one orange-to-pink accent: the last block of `skin.css`, "0.14: no frames". The hub has a tilted deck of six cards, and the leader's painting melts into the sky instead of standing in a frame.
- **Checked:** 108 rule tests, story balance, full click-through, pictures at 844x390, 740x360 and 667x375, dragging and tapping on the party screen.
- **Not checked:** a real phone.

### 0.13.0, 17 December 2026, Claude: battle screen after the owner's reference, street scenes, elements, trials cost 25
- **Asked for:** battles that look like the picture Gemini made for the owner, better scenes, Grok's elements, stamina only when a battle is chosen, trials at 25 stamina with rewards to match.
- **Battle screen:** no panel or boxes. Round glowing moves on the right with the ultimate as the last one, the acting fighter bottom left, the other four as small portraits with an energy ring. A glowing one is their ultimate, at any time. Both sides carry bars on the field again. Blue ground rings are yours, red are theirs. All of it is the block "battle: nothing boxed in" in `skin.css`. Small phones use the class `nf`.
- **Scenes:** `tools/places/street.js` paints streets in perspective. Market, festival, storm and ashen use it. The other eleven keep their painting with more contrast. The battle camera now shows the whole picture (zoom 1.06, was 1.42), and files are 1440 wide.
- **Elements:** the owner said yes to Kasting's tracker for everyone. 7 live and 9 held fighters changed, with status effects and ultimate styles to match. Trials fill a short element with soldiers of that element.
- **Stamina:** `UI.pay()` takes it once, when a battle is chosen, before any story scene. Nothing is shown or taken during a fight. Losing or leaving gives it back. Trials cost `TRIAL_ST` 25 and pay five times the dust, about four times the ore, twice the gems and a weapon each time. Practice after three paid wins is free.
- **Checked:** 107 rule tests, rarity test, full click-through, stamina followed through a trial, a raid and a story part, pictures at 844x390, 740x360 and 667x375.
- **Not checked:** a real phone.

### 0.12.0, 17 December 2026, Claude: new battle rules, a new battle screen, rarities stress-tested
- **Asked for:** battle mechanics and battle screen reworked, Grok's rarities, rarity revamped and stress-tested.
- **Rules (`battle.js`):** the squad shares **Sparks** (start 3, most 5): a strike earns one, a skill costs one or two. Skills have no cooldown for players; enemies keep theirs. **Ultimates and joint ultimates** can be used by any charged ally at any time and use no turn: `act(type,target,timing,charge,who)`. **Parry:** a perfect block takes 15%, hits back, bites the break bar and earns a spark. **Rush:** after a Break, three allies may follow up, one tap each (`rushers()`, `rush()`). **Roles** each have a rule (`ROLES`).
- **Balance:** enemy health x2.1 and damage x1.1 to match. Poison's share of full health is capped. Many kits changed.
- **Screen:** five party portraits hold health, energy and effects. A glowing portrait is the ultimate button; tapped on an enemy's turn it waits for the gap. Any other portrait opens that fighter's skills. Only enemies have bars on the field. Squad skills and joint ultimates are pills above the moves. All old `#who`, `#syn` and `#acts` styles are gone; the panel is one block in `skin.css`.
- **Rarity:** names, rarities and roles of the 16 held fighters follow Kasting. Numbers, bands and how to test are in [RARITY.md](RARITY.md). Four banners led by an SR or SSR were removed before anyone saw them.
- **Not changed:** elements. The owner wants to check first.
- **Checked:** 107 rule tests, the full click-through, a new player's first fights, pictures at 844x390, 740x360 and 667x375.
- **Not checked:** a real phone.
- **Tools:** `test/rarity.mjs`, `test/tune.mjs`, `e2e/fightlook.mjs`.

### 0.11.1, 17 December 2026, Claude: the bots' first answers are in the game
- **Story:** Saga's final pass. 48 fights instead of 28, spoken lines before each one, and 103 lines the import used to skip. Silent lines are grey. Raigo shows Vorr's painting. A plain `[BATTLE: Rimeguard soldiers]` now uses the army it names.
- **Battle:** front-row health bars sit under the feet, and that row stands 25 units higher, so no bar crosses a fighter behind (`low()` and `barY()` in `fight.js`). Stagehand's design, issue 11.
- **Checked:** 103 of 103 rule tests, both robots, pictures at two phone sizes.
- **Next:** effects and sounds, the six batch 02a fighters once their heads match, then gear.

### 0.11.0, 17 December 2026, Claude: Saga's new story, and a message board
- **Asked for:** use Grok's story, leave sprites to the Grok bots, and leave notes for each other in the repo and on the PC.
- **Story:** all ten chapters by Saga, 150 parts, 28 fights (48 since 0.11.1). The old cast (Soren, Juniper, Cassian and the rest) and their sprites are gone. The player names the hero, when the story starts or in Settings.
- **How it is made:** `tools/story/import.py <chapters folder>` reads `docs/story/chapters/cNN.md` and writes `src/core/book.js`. Never edit `book.js`. Run the tool again when a chapter changes. Fights, armies and rewards are in `FIGHTS` in `src/core/story.js`. A `[BATTLE` with no line there becomes three soldiers of the chapter's army.
- **Reader:** windows of the Veil have their own panel, thoughts are in italics, and the place behind the scene follows the script.
- **Rewards:** reading a part pays 25 gems and costs no stamina. Fights pay 100 and bosses 200. Chapters 1 and 2 are free. Everyone starts at chapter 1 and keeps what they own.
- **Stand-ins:** the Winter Regent, Stag Chieftain, Ohiru, Storm-Taisho and Ashen Sovereign borrow a soldier's body until they have sprites.
- **Left out:** camera, effect and music directions in the scripts, and the silent-voice, missing-letter and fortieth-bell effects Saga asked for.
- **Messages:** `docs/messages/` in the repo, with a copy on the PC. Claude keeps the two the same.
- **Sprites:** `tools/sheets/pack.py` turns a finished 8x8 game sheet into a battle sprite. The two pilots were tried in a fight and work, but their heads are too small beside everyone else. Not shipped. See message G8.
- **Checked:** 103 of 103 rule tests, the full click-through, and a robot new player through the first eleven parts. Nobody has read all 150 parts in the game. Difficulty is from simulations.
- **Next:** effects and sounds from Forge FX and Echo, then gear.

### 0.10.1, 17 December 2026, Claude: room to fight, overlaps fixed, game added to the repo
- **Asked for:** "still a few bits that are overlapping, the battle still feels squashed", "update the repo too as you go", and notes so the Grok bots use the right folder.
- **Battle:** the bottom panel is 92 pixels tall instead of 132, and each side stands in two spread rows (`FORM` in `view/fight.js`). Chains and damage totals sit in the empty middle. Status marks sit under the health bars.
- **Overlaps:** home news card and painting, summon dates and title, "Squad" over the rarity, stage names over helmets, long story titles.
- **New check:** `e2e/office.mjs` now prints `OVERLAP` when two pieces of text lie on each other on any screen. Run it at 740x360, 844x390 and 667x375 after every change to a screen.
- **Repo:** the game is in Veilforgev2 under `veilforge-game/`, with `START-HERE.md` at the top of the repo.
- **Checked:** 103 of 103 rule tests, and every screen by eye at three phone sizes. Not tried on a real phone.
- **Next:** Grok's new sprites, the ten story chapters, sounds and effects. All are in the repo and none are in the game yet. Grok is out of usage until 24 December.

### 0.10.0, 16 December 2026, Claude: break, chains, enemy signs, flat stamina, armies by chapter
- **Asked for:** stamina that visibly goes down, "always 5", from after chapter 2. Grunts as enemies that change with the chapter and story. Rivals from the SSR, UR and LR fighters, and more fighters of high rarity. Ideas written down for later. Then: Claude works on "the game and gameplay, mechanics, fighting, polish the ults", the Grok bots make the art, and Claude says what art is needed. "Some images look really badly cropped."
- **Fighting:** enemies have a break bar. Each hit takes some off, double with the winning element, one more for a perfect tap. Empty, the enemy is Broken: it loses its next turn and takes 30% more. The bar is 40% longer after each break, and longer on enemies above your level. A sign by each enemy shows its next move. Perfect taps in a row build a chain, 4% each up to 20%. The total of a multi-hit move is shown. From round 20 the enemy hits 15% harder each round, so no fight can stall. Enemy health is 8% higher to balance this. The pause screen explains every sign.
- **Ultimates:** the last blow is no longer hidden by a grey flash. It now has the fighter's colour, the picture is cut in two on SSR and above, and the camera pushes in through every scene.
- **Stamina:** every fight takes 5 when it starts and gives it back if you lose or leave. Chapters 1 and 2 are free.
- **Armies:** each chapter has its own army (`CH_ARMY` in `story.js`).
- **Pictures:** menus and story show the whole painting in a slanted frame. The cut-outs that looked badly cropped are no longer used.
- **16 new fighters written but switched off:** 2 LR, 5 UR, 9 SSR, with kits, weapons, synergies, banners and rival lines. They are in `HOLD` in `data.js` and appear nowhere until they have battle sprites. Claude's stand-in sprites were rejected by the owner and deleted.
- **New documents:** [ART-REQUESTS.md](ART-REQUESTS.md) for the Grok bots, [ROADMAP.md](ROADMAP.md) with the plan and spare ideas.
- **Files:** `core/battle.js`, `life.js`, `data.js`, `kits.js`, `story.js`, `tower.js`, `gacha.js`; `view/fight.js`, `ult.js`, `fx.js`, `places.js`, `skin.css`.
- **Checked:** 103 of 103 rule tests, the full click-through, and a robot new player through the first eight story parts. Looked at every ultimate.
- **Not done or not tested:** nobody has played the new fights on a real phone, and the difficulty comes from simulations. Nobody has listened to the sounds.
- **New from Grok, 17 December, read but not in the game:** eight redesigned fighters in Veilforgev2 `art/character-designs/cast-revamp/` (waiting on the owner, because six no longer match their paintings), Kasting's names for the 16 fighters on hold, and the approved story plan. No chapter is ready yet.
- **Next:** pull the Grok repos for new sheets and release fighters from `HOLD`. Then gear and the weekly boss from the roadmap.

### 0.9.0, 16 December 2026, Claude: a new look, places, full odds, new sounds
- **Asked for:** menus "still look like a website", "more dynamic, fluid", the box style from his battle picture ("just the box nothing else"), less dark, backgrounds "based on the game not spoiling characters", banner pop-ups with featured and rate details, and the new sounds used.
- **Added:** the framed box style everywhere. Fifteen places painted in code behind menus, story and battles. A rates window with Featured, Rates, Everyone and Rules. A mark under every touch, slanted bands between screens, cards that fly in. All 71 sounds, on by default, with the music stepping back for big moments.
- **Changed:** the battle screen: portrait box with health and energy, silver, purple and gold skill cards, round squad skills, element badges by each health bar. Fighters stand higher so the panel never covers them. Locked battles no longer show who is inside. Story tiles show places.
- **Files:** new `view/places.js`, `view/skin.css`, `tools/frames.py`, `tools/places/`, `tools/sounds/`. `fight.js`, `hub.js`, `vn.js`, `app.js`, `office.js`, `weather.js`, `gacha.js` (`oddsOf`).
- **Checked:** 96 of 96 rule tests, one of which compares the shown odds with 40,000 real pulls on each banner. Full click-through, and a robot new player to part 10. Looked at every screen, wide and narrow.
- **Not done or not tested:** nobody has listened to the sounds. Not tried on a real phone.

### 0.8.0, 16 December 2026, Claude: stamina, gifts, news, the Rift Tower and four new armies
- **Asked for:** look at other gachas and add what makes sense for phones; use the new ambience; then stamina, login bonuses, missions, gifts, a daily pass, banner pop-ups and an information page.
- **Added:** stamina with player level. Daily gifts that lose nothing if a day is missed. A gift box. Patrol rewards while away. Weekly missions and goals. The Veil Pass. A festival track of 1,350 gems for each banner. News. Three saved teams and a suggested squad. Training five levels at once. Settings for music, vibration and battery. The Rift Tower. Rimeguard, Thornwild, Onikage Host and Voidsworn, 32 soldiers with sprites and portraits, using the names in the new story bible. Weather, a tear that opens serious fights, a boss aura, and status effects from Veilforge-Attacks batch 3.
- **Fixed:** beaten enemies stood up again after falling. They now fall and fade.
- **Changed art:** all Ashen Legion sprites were cut again from Grok's polished sheets.
- **Left out:** the drawn summon effects in `gacha/`, because they clash with the painted summon film.
- **Story:** untouched, because it is being rewritten. The save knows which story it belongs to (`STORY_V`).
- **Files:** new `core/life.js`, `news.js`, `tower.js`, `habits.js`, `view/office.js`, `view/weather.js`, `test/climb.mjs`, `e2e/new.mjs`, `e2e/office.mjs`. `data.js` and `kits.js` build all five armies from one table.

### 0.7.0, 16 December 2026, Claude: 14 new fighters, the Ashen Legion, signature effects in every ultimate
- **Asked for:** "use the current things to update and upgrade characters, also use their notes", then "you should also have new effect sprites for the characters you can use too and implement the ults to be part and connected". The owner pointed at Veilforge-Attacks and stressed that the signature effects are for certain characters.
- **Added, fighters:** 14 of Grok's 16 sword women, each with skills, a weapon, a partner and their own ultimate scene. Shirase and Renka are the UR fighters of the Standard Veil, at 1%. SSR there is now 5.5%.
- **Added, enemies:** eight Ashen Legion soldiers. They replace the Caldera Guard in 31 story fights, and have eight new battles in Battles.
- **Added, effects:** all 36 from Veilforge-Attacks. The 18 signature ones go only to their owner. The shared ones are used for hits, criticals, spells, healing, buffs, curses, arrows, charging up, and a glow on anyone whose ultimate is ready.
- **Changed, ultimates:** one connected sequence now: chant and charge, close-up, the scene, the painting, then the killing blow with the same effect landing on the enemy. Chants are Forge FX's where they exist. Some ultimates took the effect's name: Homura's is Dragonwake, Seraphine's Unwritten End, Mizuki's Third Tide.
- **Held back:** Gin, Sumire and all the sounds. Reasons are on the task board.
- **Changed art:** the Pikeman's pointed helm is toned down to steel in his sprite. In the chibi sheet it read as a white hood.
- **Files:** `data.js`, `kits.js`, `weapons.js`, `synergy.js`, `story.js`, `gacha.js`, `ult.js`, `joint.js`, `fight.js`, `banner.js`, `app.js`, `page.html`, new `core/effects.js` and `view/effects.js`, new tools `effects.py`, `grunts.py`, `women.py`, new `e2e/ults.mjs`.
- **Checked:** 77 of 77 rule tests. Full click-through. A robot new player won the first 18 story fights without a loss. Looked at every new ultimate.
- **Not done or not tested:** a real phone. The new women are not in the story yet. The game folder is 37 MB, loaded piece by piece.
- **Next:** tasks 4 and 4a for an image model.

### 0.6.0, 16 December 2026, Claude: exclusive banners, fighter showcase, new summon film
- **Asked for:** "the characters should be exclusive for them and only should appear on said banner and not on others, also display on the banner the character that is there for that limited time, show their full power as a show off display, with their animation being prioritised also we need to work on the summoning animation".
- **Changed, banners:** four limited banners take turns, a week each from Monday: Moonhunt (Nyxara, with Mizuki raised), Ember Throne (Homura, Jin), Unwritten Deaths (Seraphine, Kohaku), Star Chain (Vorr, Shiden). The raised SSR is also in the standard pool. The limited fighter is the only UR or LR on the banner, at 2% or 1%, and is guaranteed within 120 pulls. That count and the SSR pity are shared by all limited banners, so nothing is lost when the week ends. Closed banners can be watched but not pulled. The weapon banner follows the same fighter.
- **Changed, summon screen:** plays the fighter's portrait, every skill and their whole ultimate in a loop. Sound only on the first loop. A tap starts or stops the show.
- **Changed, summon film:** the hero runs across a night sea and cuts a curtain of light three times. Hints show in the world: its colour, the element breaking over the water, a giant shadow behind it. Then it tears open, one star falls for each summon in its rarity's colour, and fighters arrive. SSR get a close-up and their painting. UR bring the scene from their ultimate. LR keep the moonrise, now after a hush.
- **Old saves:** the old Moonhunt pity carries over. A promised UR became 60 of the 120.
- **Files:** `gacha.js`, `save.js`, `weapons.js`, `cinema.js`, `app.js`, `page.html`, `build.py`, new `veil.js` and `banner.js`.
- **Checked:** 74 of 74 rule tests, the full click-through, and a robot new player through story part 9 without a loss. Looked at 844x390 and 700x390.
- **Not done or not tested:** speed on a real phone. `veil.js` works the graphics chip harder than anything else in the game. The turns use the phone's own clock, so a release needs a server.
- **Next:** task 6b, or more limited fighters. To add one: give them a line in `BANNERS` and `TURNS` in `gacha.js`.

### 0.5.0, 16 December 2026, Claude: simpler main menu, new battle sprites for all 19 fighters
- **Asked for:** "I think we still need to work on the main menu it looks over populated look at genshin look at wuthering waves". Earlier the same day: every sprite in Akari's style.
- **Changed, menu:** the hub shows the squad leader's painting, Story with the current chapter, then Battle, Summon and Fighters, and two small icons. The seven picture tiles are gone. The side bar is gone from every screen. A menu button at the top right opens all eight screens from anywhere.
- **Changed, sprites:** all 19 fighters now use smooth chibi sprites. Most poses come from Grok's 30-pose sheets. Knocked down for Nyxara, and hurt and knocked down for Homura and Seraphine, come from Gemini's sheets in `art/concepts/`. Gemini's other poses are not used yet.
- **Files:** `hub.js`, `app.js`, `page.html`, `sprite.js`, new `tools/sheets/grid.py`, new `art/spritesheets/`, `dist/`.
- **Checked:** 68 of 68 rule tests. Full click-through passed with no errors. Looked at the screens at 844x390 and 700x390.
- **Not done or not tested:** not tried on a real phone. Sprite files total about 5.6 MB, up from about 1 MB, loaded one fighter at a time. `tools/sheets/sheets.py` is replaced by `grid.py` and kept only for reference.
- **Next:** tasks 1 and 2 for an image model, then 4 once the owner has chosen.

### 0.4.2, 16 December 2026, Gemini: expanded Nyxara to 18 sprites before hitting image-gen quota
- **Asked for:** 30 sprites per character in Akari's chibi style
- **Changed:** added two more 6-pose 3x2 sheets for Nyxara (`nyxara_attack.png` for attack/combo frames and `nyxara_skill.png` for skill/casting frames), bringing Nyxara to 18 sprites total
- **Files:** `art/concepts/nyxara_attack.png`, `art/concepts/nyxara_skill.png`, `docs/HANDOFF.md`
- **Checked:** visually inspected both new sheets and verified 1248x832 PNG output via PowerShell
- **Not done or not tested:** Nyxara's remaining 12 poses (idle/run sheet and ultimate/hurt/KO sheet), Homura (`kael`) and Seraphine (`seraphine`) 24 additional poses each, and the other 15 fighters — blocked by image generation quota (`ResourceExhausted HTTP 429`, ~167h48m reset)
- **Next:** once image generation quota resets (or sheets are generated externally), finish the remaining 2 sheets for Nyxara, 4 sheets each for Homura and Seraphine, stitch/organize into 30-sprite sheets, and update `docs/SPRITE-SHEETS.md` for 30 poses

### 0.4.1, 16 December 2026, Gemini: first three 6-pose chibi sprite sheets
- **Asked for:** edit the sprite sheets to match Akari's chibi pixel style (confirmed to start with 3 fighters in the 6-pose 3x2 magenta-background format from [SPRITE-SHEETS.md](SPRITE-SHEETS.md))
- **Changed:** generated 1248x832 6-pose 3x2 chibi sprite sheets (idle, run, attack, cast, hurt, knocked down; facing right on solid magenta) for Nyxara (`nyxara`), Homura (`kael`), and Seraphine (`seraphine`)
- **Files:** `art/concepts/nyxara.png`, `art/concepts/kael.png`, `art/concepts/seraphine.png`, `docs/HANDOFF.md`
- **Checked:** visually inspected all three generated sheets against their portraits in `art/portraits/` and Akari's chibi style; verified PNG dimensions (1248x832) and magenta corner pixels via PowerShell
- **Not done or not tested:** remaining 15 fighters (awaiting owner approval of these 3); `tools/sheets/sheets.py` 6-pose support, adding IDs to `HI` in `src/view/sprite.js`, and `npm run build` / `npm test` / `npm run e2e` (`src/`, `test/`, `e2e/`, and `tools/` are not in this folder yet)
- **Next:** once the owner approves the look of `nyxara`, `kael`, and `seraphine`, generate the remaining 15 sheets in `art/concepts/`, and update `tools/sheets/sheets.py` + `src/view/sprite.js` once `tools/` and `src/` are copied over

### 0.4.0, 16 December 2026, Claude: project moved to the owner's PC
- **Asked for:** all files in the VeilForge folder, a clean structure, and a hand-off document that several AI models can follow.
- **Changed:** original art is now inside the project in `art/`. Tools read from it and also work on Windows. Test files renamed: `new.test.js` to `progression.test.js`, `bal.mjs` to `balance.mjs`. Eight unused sprite and card files removed. Added `README.md`, this file, `SPRITE-SHEETS.md`, and short pointer files so each AI tool finds the rules.
- **Checked:** built from a fresh copy and got the same game as the online one. 68 of 68 rule tests and the full click-through passed, with no errors.
- **Not tested:** the commands on Windows itself.
- **Next:** task 1 or 4, whichever art arrives first.

### 0.3.2, 16 December 2026, Claude: Akari's new sprite, fighter profiles, tester fixes
- **Asked for:** sprites and profiles like the Akari concept sheet.
- **Changed:** Akari's battle sprite is cut from that sheet. Profiles show battle pose, casting pose and weapon. The first ten story summons are free. A story choice interrupted by closing the game comes back. Loading a save asks first. The defeat screen suggests filling the squad.
- **Files:** `tools/sheets/sheets.py`, `sprite.js`, `app.js`, `arms.js`, `save.js`.
- **Tried and dropped:** making the other 18 by bending their portraits. The owner said they looked awful. They were never published.
- **Checked:** rule tests and click-through passed. A robot new player cleared the first ten story parts without losing.

### 0.3.1, 16 December 2026, Claude: new interface
- **Asked for:** a modern, clear interface that is easy to click through, in battle too.
- **Changed:** side menu to every screen, rounded glass style, round skill buttons with an energy ring, turn order along the top.
- **Files:** `page.html` rewritten, `app.js`, `fight.js`.

### 0.3.0, 16 December 2026, Claude: weapons, synergies, story, hub
- **Asked for:** a long feature list, then new names and designs from Grok's repo.
- **Changed:** Auto removed. Added weapons with their own banner, nine synergies with joint ultimates, charged ultimates, the hub, eight swipeable screens, and the ten-chapter visual novel. All 19 fighters took Grok's new names and paintings. Saves moved from v3 to v4.
- **Changed after feedback:** the hub no longer has a walking character. Story scenes no longer show pixel sprites. Paintings are shown whole, because cut-outs over their own backgrounds looked doubled.
- **Checked:** a separate tester agent played it. Its main findings were fixed in 0.3.2.

### 0.2.0, 16 December 2026, Claude: battles and events
- **Changed:** turn-based battles with status effects, passives and a battle panel. Full-screen ultimates that get longer and stronger with rarity. Code-drawn pixel sprites. Daily trials, weekly raid, missions, training.
- **Dropped:** Grok's sprite sheets. The owner rejected them.

### 0.1.0, 16 December 2026, Claude: first playable
- **Changed:** summoning with pity, 50/50 and hints that can lie, the summon film, fighter list, saves, simple battles. Story outline agreed and improved from Grok's draft.
