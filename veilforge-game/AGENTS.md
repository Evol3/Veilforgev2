# Veilforge: rules for anyone (or any AI) working on this code

> **Read `START-HERE.md` first** (in this folder on Rafael’s PC, one folder up in the GitHub repo), then your messages in `docs/messages/`.

> **Start with [docs/HANDOFF.md](docs/HANDOFF.md).** It holds the task board and the change history. Claim your task there first, and add an entry there after every change. A change that is not logged is not finished.

Veilforge is a sideways gacha and squad-battle prototype that runs in a browser.
Loop: win battles, earn gems, summon, build a squad, win harder battles. Nothing costs real money.

## Commands
| Task | Command |
|---|---|
| Rule tests (no install needed, Node 22+) | `npm test`. Only the `*.test.js` files. The `.mjs` files in `test/` are balance tools, and `tune.mjs` and `encounters.mjs` **rewrite `data.js` and `tuning.js`**, so run those by name and on purpose. Never run a bare `node --test`: it starts them too |
| Build `dist/index.html` | `npm run build` (Python 3) |
| Click-through test | `PLAYWRIGHT_DIR=/path/to/node_modules/ npm run e2e`. Seven parts, three at a time. `node e2e/run.mjs 5` runs one |

A change is done when the rule tests pass, the click-through test passes with zero console errors, this file still matches the code, and `docs/HANDOFF.md` has a new entry.

## Layout
- `src/core/` holds the rules. No screen, sound, clock or hidden randomness is allowed here, so the rules can be tested and later ported to an engine.
  - `data.js` cast, elements, stages. `gacha.js` rates, pity, 50/50, hints. `flow.js` summon states. `save.js` currencies, duplicates, log. `battle.js` turns and damage. `events.js` trials, raid, missions. `weapons.js` weapons, their banner and drops. `synergy.js` synergies. `story.js` every scene and story fight. `extra.js` is written by the importer.
- `src/view/` draws and plays back what the rules decided. It must never decide a result.
- `dist/art.js` holds shared pictures. `dist/art/<id>.js` is one fighter's full art and `dist/art/t-g<n>.js` holds eight card pictures each. They load only when needed, and at most 26 fighters stay in graphics memory.

## Banners and rates
| Rarity | UR banner | LR banner | Standard |
|---|---|---|---|
| LR | none | 1.0% | none |
| UR | 2.0% | none | 1.0% |
| SSR | 4.5% | 5.5% | 5.5% |
| SR | 40.5% | 40.5% | 40.5% |
| R | 53.0% | 53.0% | 53.0% |

- Four limited banners take turns, a week each from Monday (`TURNS` in `gacha.js`). `liveBanner(day)` says which is open. Standard is always open.
- `head` is the limited fighter. They are the only UR or LR on their banner and can't be summoned, bought or hinted at anywhere else.
- `up` is the raised SSR: half of all SSRs there, and the next one for certain after a miss. They are in the standard pool too.
- Shirase and Renka are the UR fighters of the standard banner and appear on no other.
- The weapon banner features the limited fighter's signature. The screen calls `setWeek(day)`.

## Pity
- **Banner fighter:** guaranteed within 120 pulls (`HEAD`). The count resets only when they arrive.
- **SSR or better:** the counter resets on any SSR, UR or LR. Pulls 1 to 29 use the table. From pull 30, pull `n` adds `93.5% x (n - 29) / 31` to the SSR rate, taken from SR and R in proportion. Pull 60 is always SSR or better. UR and LR rates never change.
- All limited banners share one set of counters. Standard has its own. Both carry across weeks and sessions.

## Duplicates and shards
| | R | SR | SSR | UR | LR |
|---|---|---|---|---|---|
| Shards from a duplicate | 5 | 15 | 60 | 200 | 500 |
| Recruit price | 20 | 60 | 300 | 1,000 | 3,000 |

A star costs `duplicate value x 2 x (current stars + 1)`, up to 5 stars. Each star adds 8% to stats.

## Summon states
`Idle -> PullRequest -> Anticipation -> RarityImpact -> Reveal -> Summary -> Idle`

- **PullRequest** charges gems, rolls, converts duplicates, writes the log and saves, all in one step before any animation. Closing the page mid-animation loses nothing.
- **Anticipation:** the hero crosses the water and cuts the veil three times. Each cut shows one hint in the world around them.
- **RarityImpact:** the veil tears open in the true colour, then one star falls for each card.
- **Reveal** repeats once per card. **Skip** works in Anticipation, RarityImpact and Reveal, and goes to Summary.
- An event that isn't allowed in the current state is ignored. A pull without enough gems returns to Idle and costs nothing.

The Reveal opens with `CardIn` (`src/view/cardin.js`): `CardIn.len(tier)` says how long, and a tap jumps past it.

## Hints can be wrong, on purpose
Hints are drawn after the cards and never change them. They describe the best card in the pull.

| Best card | Blue | Gold | Crimson | Prism |
|---|---|---|---|---|
| R or SR | 80% | 17% | 3% | never |
| SSR | 20% | 65% | 15% | never |
| UR | 10% | 30% | 45% | 15% |
| LR | 5% | 15% | 40% | 40% |

- The element hint is right 70% of the time. The shadow is the real fighter 55% of the time.
- Prism always means UR or LR. Keep one hint that never lies, so that players can trust something.
- In a ten-pull, simulated chance of at least one SSR or better: blue 20%, gold 78%, crimson 91%, prism 100%.

## Seeds
Set a seed in Settings, or open the page with `#seed-yourword`. The same seed, pity and banner give the same cards. The generator is mulberry32, and its position is saved, so a reload continues the sequence. Without a seed, each summon starts from a fresh random number.

## Saves
JSON in `localStorage` under `veilforge.v4`. `clean()` checks every field, and unreadable data starts a new save. A `veilforge.v3` save is converted on first load by `migrate()` and the old copy is never touched. If the shape changes, raise `v` and convert again. Never rename fighter ids. The log keeps the last 200 pulls.

## Battles
- Up to 5 against up to 4, turn based. The fastest acts first, once each a round. Chill and Haste change speed.
- Fire beats Grass, Grass beats Water, Water beats Fire (40% more damage, 25% less the other way). Storm and Void each deal 40% more to the other.
- A tap as the ring closes: perfect gives 30% more damage, good gives 12%. On defence, a perfect tap is a parry: it blocks 85%, hits back for 50% (Duelists 100%), takes 2 off the attacker's break bar and earns a spark. Good blocks 35%.
- There is no Auto. The player picks every action and taps every ring. Never add one back.
- Energy fills from acting and being hit. An ultimate needs 100. Choosing it opens a 4 second charge: popping a light adds 9.5%, a tap 2.2%, holding 13% a second. The charge scales damage from 0.8 to 1.25. Enemy ultimates are answered with a Block ring.
- `src/core/kits.js` holds every skill, passive, status effect and the `TIER` table. Screen text is built from those numbers by `tell()`, so never write a description by hand.

| Rarity | Skills | Passives | Ultimate film |
|---|---|---|---|
| R | 1 | 1 | about 2.4 s, 3 shots |
| SR | 1 | 1 | about 2.9 s, 3 shots |
| SSR | 2 | 1 | about 4.2 s, 4 shots |
| UR | 2 | 2 | about 5.5 s, 4 shots |
| LR | 3 | 2 and an awakening | about 6.3 s, 4 shots |

- Status effects: Burn, Poison, Stun, Chill, Weaken, Break, Mark, Silence, Power, Guard, Regen, Haste. Shields are separate. They count down at the end of the owner's turn. Nobody can be stunned two rounds running, and raid bosses can't be stunned.
- A fighter missing from `KITS` gets a complete automatic kit for their role, element and rarity.

## Break, chain and signs
All numbers are at the top of `battle.js`.
- **Break:** enemies only. Bar by rarity in `BREAK`, plus `BREAK_BOSS` for bosses, plus 5% for each level above the squad's average + 2. A strike takes 1, a skill 2, an ultimate 4, a joint ultimate 6, plus 1 for a perfect tap, doubled by the winning element. At 0 they are Broken: the next turn is lost and damage taken is x`BROKEN`. Each break makes the bar `TIRE` times longer.
- **Chain:** perfect adds one, good keeps it, a miss ends it. Ultimates leave it alone.
- **Signs:** `intent(u)` must tell the truth. A test compares it with what the enemy does.
- **Fury:** after round `FURY` enemies hit harder each round.

- **Sparks:** `SPARK_START`, `SPARK_MAX`, `cost(move)`. One pool for the squad. Enemies have none and use cooldowns.
- **Ultimates** belong to nobody's turn. Pass the fighter as `who` to `act()`.
- **Rush:** after `act()`, `rushers()` lists up to three allies who may call `rush(ally, timing)`. A missed tap does nothing.
- **Rows:** places 0 to 2 of `S.squad` are the front row, 3 and 4 the back row. Enemies pick the back row `BACK_ROW` times as often.
- **Roles:** `ROLES` is the text, the effects are in `battle.js` behind `this.role(a)`. Only the player's side has them.

## Ability cards
All in `CARDL` at the top of `cards.js`. A fighting unit's moves are `u.kit`, not `kitOf(u.id)`. Cards are extra on top of a summon: never let one take a fighter's place, and show the odds wherever they are given. `x` must be a shared effect, never a fighter's signature. A card's `twist` is a rule of its own, not just a number: words in `TWIST`, play in `act()` and `twist()` in `battle.js`. A new rule needs both and a line in `test/cards.test.js`. Ordinary cards carry one or two, and only the player's side uses them.

## Rarity
Read [docs/RARITY.md](docs/RARITY.md) before adding or changing a fighter, and run `node test/rarity.mjs` after.

## Fighters on hold
`HOLD` in `data.js` lists fighters whose rules are finished and whose battle sprites are not. They are in `ALL` and `byId`, never in `UNITS`, so they can't be pulled, fought or seen. Their banners and synergies are left out by themselves, and a soldier takes their place as commander. To release one: put the 30-pose sheet in `art/spritesheets/<id>.jpg`, run `tools/sheets/grid.py <id>`, take the id out of `HOLD`, build and test.

## Ultimates
`src/view/ult.js` cuts shots together: wind-up, portrait close-up, the fighter's own scene in `SET`, their full painting (`f-<id>.js`), then the killing blow. Joint ultimates use `CUTS.joint` and the nine scenes in `joint.js`. Scenes only play back; damage lands after the film. A fighter without a scene gets a general one. Tapping jumps to the last shot.

## Code-drawn sprites
Only story enemies use these now. `tools/pixel/` draws them: `px.py` (skeleton, light, outline), `moves.py` (poses), `gear.py` (weapons, hair, the outfit class), `cast.py` (fighters and story enemies), `export.py` (writes `dist/art/s-<id>.js`, 8 x 8 frames of 112 x 84). Rows: idle, walk, attack, first skill, other skills, ultimate, hurt, KO. SSR and above have moves of their own in `OWN`; R and SR share sets by weapon. A fighter without a sheet falls back to their painted cut-out in battle.

## Adding fighters
1. Save one full-body picture per fighter as `cast/in/<id>.jpg` (or .png, .webp): head to boots, one pose, plain flat background that is not a colour the fighter wears.
2. Add a row to `cast/cast.csv`. Elements: fire, water, grass, storm, void. Roles: Finisher, Duelist, Marksman, Vanguard, Skirmisher, Warden, Bulwark. Effects: pillar, waves, petals, bolts, crescent, beam, orbs. `pool` is `yes` for summons or `raid` for a weekly boss reward.
3. Run `python tools/import_cast.py` (needs Pillow, numpy and OpenCV), then `npm test` and `npm run build`. Stats come from rarity and role. Rows with mistakes are skipped and listed.

Adding fighters never changes a rarity's rate. It splits that rate between more fighters. Rates live in `RATES` in `gacha.js`.

## Events
- **Trial:** the enemy element changes daily. Three tiers. The first 3 wins a day pay dust and gems, then it is practice.
- **Raid:** the boss changes each Monday. 3 fights a day, 6 rounds each, and the boss acts twice a round. Damage adds up all week. Milestones pay automatically, and at 100,000 the boss joins the player. Raid fighters are never summoned or sold.
- **Missions:** four daily goals and a bonus. They reset at local midnight.
- **Training:** dust buys levels. Level `n` costs `10 + 6n`, up to level 40.
- Turning the clock back never resets anything. Days are device time, so a real release needs server time.

## Weapons
- Seven types. A fighter holds only their own type. Every fighter has a signature from the start, at level 1, and it can't be lost. While you own a fighter, nobody else can hold their signature.
- Each weapon adds attack and one trait that changes play. Traits use the same words as passives in `kits.js`. A signature raised to level 10 must stay its fighter's best weapon; a test checks it.
- A copy is a level. A copy of a full weapon becomes ore. Ore also raises weapons (`10 + 10 x level`). Story, stages, trials and raids drop weapons and ore.
- Banner: signature 3%, SSR 10%, SR 42%, R 45%. Soft pity from 35, hard pity 50, half of signatures are the featured one, then guaranteed. Its pity never touches fighter pity. 100 tokens, one per pull, buy the featured weapon. Odds are on screen before the pull.

## Synergies
`synergy.js`: fifteen, based on who people are. All members in the squad turns it on: a passive, a squad skill (4 round cooldown) and a joint ultimate (two members at 100 energy, both emptied). LR fighters can fill one gap in one synergy, and the player picks which. Nothing may require one: a test plays every story fight with a squad that has none.

## Story
The words are in `book.js`, made by `tools/story/import.py` from `docs/story/chapters/` in the repo. Never edit `book.js`: change the chapters and run the tool again. `FIGHTS` in `story.js` says who is fought in which part; its comment explains the marks. `STORY_V` goes up only when the story is replaced, because that sends every player back to chapter 1. `{binder}` in a text becomes the player's own name through `tokens()`; always pass story text through it. Scenes show painted people only. Anyone without a painting speaks by name alone; never put pixel sprites in a scene. `node test/balance.mjs` prints win rates for every fight.

## Screens
Hub, Story, Battles, Events, Summon, Weapons, Fighters, Shop, in that order. The hub shows one fighter, five words, one moving card and a row of small icons; keep it that sparse. The menu button at the top right (`Menu` in `hub.js`) opens every screen from anywhere. The top line holds the name and currencies; page content always starts below it. A sideways swipe never opens another menu (owner, 24 December 2026): it moves inside the open one, to the next tab, banner or fighter (`UI.near`), or slides the row under the finger (`.sx`). Any drag over 12 px cancels the tap under it, so a swipe can't spend gems. Long lists go in an element with class `sc`, which scrolls by dragging even on a turned phone.
Menus stand in a place (`Back` in `places.js`). `person()` shows a fighter's whole painting in a slanted frame in front of a place. The old cut-outs looked badly cropped, so don't go back to them. Real see-through pictures are requested in `docs/ART-REQUESTS.md`.
A new painted place also needs a line in `STIR`: how much its lamps, water, leaves, air and clouds move.

Boxes come from `tools/frames.py`: `--f-` for panels and cards, `--s-` for buttons and small things. `skin.css` says which element uses which.

## Places
`node tools/places/places.mjs [names]` paints them from `paint.js` and writes `art/places/<name>.jpg` and `dist/art/p-<name>.js`. A new place also needs its horizon in `HORIZ`. Battle places have their vanishing point at 70% of the width: near on the left, far on the right. After a change to kits or battle rules run `node test/encounters.mjs`, which re-tunes every story fight and battle and writes `src/core/tuning.js` (never edit that file by hand). No place may show a character.

## Profile (0.23.0)
`src/core/profile.js` holds the counts, favourites and titles in `S.me`; `src/view/profile.js` draws it. `noteFight()` runs once per finished fight in `UI.result`, `visit()` once a day in `sync()`, and `Profile.tick()` counts time in the frame loop (not in tests, where `__manual` is set). To add a title, add a line to `TITLES`: it must be earned from what the save already holds. Use `hubWho(s)` for who stands on the hub, not `squad[0]`.

## Shop, gear and stars (0.22.0)
**Shop.** `src/core/shop.js` holds every price and rule, `src/view/shop.js` draws it. It is a **test shop**: `order()` gives the goods, writes the purchase down with `test:1` and takes no money. Before real money: accounts, a server that owns the balances, and store receipts, see `docs/SERVER.md`. House rules, checked in `test/shop.test.js`: nothing bought with money is random, fighters and gear are never sold for money, every offer lists exactly what is in it, looks never add strength, and a monthly limit stops a purchase before it happens. Prices are Claude's suggestion until Rafael confirms them (R6).

**Traveller's Road.** 28 days, 30 steps, 40 stamina a step, counted only in fights that are won. One free row, one paid row. The paid row also pays for steps walked before it was bought.

**Gear.** `src/core/gear.js`, `src/view/gear.js`. Four places (crest, band, cloak, sigil), three rarities, six sets, level 12, a bag of 150. It drops only in the Reliquary (Events, 10 stamina, two sets a day, four halls). Always pass `gearFor(S,id)` to `statsOf`, `power` and the squad given to `Battle`. The story and tower are tuned **without** gear, so nothing may need it.

**Stars.** `src/core/marks.js`. Three goals on each of the 16 battles, kept as bits in `S.stars`. A robot player at the battle's own level reaches each goal in 40 to 100% of fights.

**Pictures of all this:** `node e2e/shop.mjs 844 390 tag [names]`.

## Sounds
Rafael found the sounds made in code "like a Sega" (24 Dec 2026): never add beeps or noise made in code, and no fanfares, harps or jingles (he hated the "ta-daa"). `src/view/sound.js` says which sound goes with which moment. Every effect is now built from real CC0 recordings by `python tools/sounds/real.py <clone of github.com/Robj1925/free-sfx-library> [names]` (needs ffmpeg, numpy, scipy). A sound is a few recordings laid over each other (`RECIPE`), with 2 to 6 versions; `lv` is how loud it feels on a phone. It writes `art/sounds/`, `art/sounds/SOURCES.md` and `dist/art/sfx-1.js to sfx-8.js`. `sounds.py` packed the old set and is no longer used. `SX.name(effect)` in `weather.js` picks the sound of an effect that has none of its own: by weapon, element or `FXSND`. Call `Snd.*`, `A.*` or `SX.play`; the beeps in `audio.js` and `sound.js` only play when the recordings can't load or the player picks Classic. Saeka's claws have their own sounds (`ginka-claw`, `ginka-rip`), never a sword's. `SX.play(name)` plays one and returns false if it can't. An effect placed with `V.x` plays the sound of the same name by itself.

Fight sounds are stereo (25 Dec 2026): everything in `FIGHT` in `real.py` goes through `tools/sounds/stereo.py`, which keeps the deep end and places layers left and right; the menu sounds stay mono as he picked them. A fighter gets their own sound simply by a recipe with the effect's name (`ginka-slam`, `ginka-aura`). To judge sounds, film the moves with `node e2e/soundfilm.mjs <folder>/<move> <fighter> <move>` and lay two sets under the film with `tools/sounds/score.py`.

Fight sounds live in `tools/sounds/fight.py`. Rafael, 25 Dec 2026: no "tinks", no "pan rattling", it has to sound like a game. So no struck metal, glass, bells, chains or cymbals in a fight: air, snap, body, deep push, short element tail. `rings.py` measures ringing; `real.py` marks a sound that rings. On rounds 2 and 3 he said: no drums where a blade should be, and "I still feel this is weak". So blades and claws use `slash()`, `rip()`, `claws()` with `cut=1` (the swing and the cut are the loudest part), with only a short `push()` below; `drive` packs hits closer; the music dips for a moment under a big hit (`SX.dip`).

Music: Rafael's own songs. `python tools/sounds/tracks.py <folder of songs> [ids]` cuts each into a loop of 75 to 110 seconds and packs it as `dist/art/m-<id>.js`. `src/core/music.js` lists them and says which plays where: `songOf(screen)` and `songOfFight(fight)`. `A.play(id|null)` changes it. Only two songs stay unpacked in memory. "Classic" is the last song made by `music.py`. A swoosh plays with a movement, never when a picture arrives. `SONGS='{"saeka-strike":"throne"}' python tools/sounds/score.py ...` puts a song under a filmed move, so sounds are judged with music.

Voices: see `tools/sounds/voices.py`. `Voice.say(id,'ult'|'reveal')` returns 0 when there is no voice, so callers never check. Never use the voice of a real person other than Rafael, or of a character from another work.

## Touch
Cards and bench fighters can be tapped or carried. Anything that can be held must explain itself (`Press`). Run `e2e/touch.mjs` and `e2e/finger.mjs` after touching input, `e2e/plates.mjs` after moving anything in battle.

## Levels
`GAP`, `WARD` and `BLOW` in `battle.js`. After changing one, run `test/encounters.mjs`, then `test/climb.mjs`. Enemy levels should not pass 41.

## Stamina, gifts and news
Rules are in `life.js`. A fight costs `COST_ST` (5), taken by `payIn()` when it starts and held in the save. `played()` keeps it on a win and returns it on a loss; `giveBack()` returns it on leaving or after a crash. Story chapters up to `FREE_CH` (2) are free. Every release needs an entry in `news.js`.

## Sprites from sheets
All fighters are cut from generated sheets by `tools/sheets/grid.py`, and the five armies by `grunts.py` (run it for a whole army at a time), into 8 x 8 frames of 256 x 192, feet at 105,173. See [docs/SPRITE-SHEETS.md](docs/SPRITE-SHEETS.md). Their ids are in `HI` in `sprite.js`. The owner rejected sprites warped from portraits. `tools/sheets/sheets.py` is the older two-pose version, kept for reference.

## Pixel effects
`python tools/effects/effects.py <Veilforge-Attacks folder>` copies the sheets to `art/effects/` and packs them, one file for each fighter. `KITFX[id]` holds a fighter's own keys: b basic attack, s skill, u ultimate, c charge-up. `V.x(key, x, y, size)` plays one with its anchor on x,y; `F.launch(key, attacker, target, seconds, feet)` times one to land on the tap. `basicX`, `skillX`, `sigX` and `chargeX` fall back to the weapon or the element.

Loose particles are separate from these: `blast(el,x,y,{pw,gy,dir,dirt})` in `src/view/particles.js` throws what an element throws. Use it instead of writing new `V.parts` calls for a hit.

## Painted art
`python tools/portraits/women.py` makes the sword women from `art/women/`, or from `art/portraits/<id>.jpg` once a bigger painting exists.
`python tools/portraits/portraits.py` reads `art/portraits`, `art/ultimates` and `art/entrance.jpg`, then makes `<id>.js` (cut-out, backdrop, full picture), `t-<id>.js` (card), `f-<id>.js` (ultimate) and `scene.js` (hub).

## Testing
`e2e/run.mjs` clicks through everything with the robot player in `e2e/bot.mjs`. `e2e/look.mjs W H tag` photographs every screen, `e2e/joint.mjs` the joint ultimates. `.claude/agents/veilforge-tester.md` describes a tester agent to run before publishing.

## Content
Characters, names and art must be original. Other games are references for feel and layout only.

## Characters (since 0.20.0)
`python3 tools/cast/cast.py <copy of the Veilforgev2 repo> [ids]` builds all pictures of a fighter from Grok's `design.png` and sprite sheet. To add one: a line in `CAST` there (folder, eyes in %, home place), a line in `src/core/data.js` and a kit, then take the id out of `HOLD`. Draw fighters with `paint(id,{x,fy,w})` (eyes at x,fy), `person()` in menus and story, `pic()` in film scenes. The older tools in `tools/portraits` and `tools/sheets` are kept for the soldiers and for history.

## Seam Sight (0.24.0)
- Numbers and words live in `src/core/seams.js`. `u.seam` is what cuts an enemy, `u.aim` whom it goes for, `u.loose` that its next attack is softer. Both signs must stay true: what the screen shows is what happens.
- A new soldier job needs a line in `SJOBS` with plain words. Jobs stop while the soldier is Broken or stunned.
- After changing any of it, run `node test/encounters.mjs`, then `test/climb.mjs` and `test/rarity.mjs`.

## Ultimate clips (0.24.0)
- `art/cinematics/<fighter>/ult.mp4` in the repo, then `python3 tools/clips.py` and `python3 build.py`. A folder may use a long name: add it to `ALIAS` in the tool. Never rename a fighter id.
- A clip shows the attack. The blow, the damage and the hit effects are still drawn by the game after it.

## Story map (0.25.0)
- `src/core/trail.js` holds the roads and numbers. The story must always be walkable without a side node (there is a test).
- Stamina must stay worth more than it buys: never put Veil Tea or Star Brew on a node.
- A meeting in `src/core/meets.js` opens with narration, has one choice with two answers, and gives nothing of the story away.

## Summon music, title screen, story words (0.27.0)
- `Score` (`src/view/score.js`) owns the music of the summon film and the forge. Any `A.play()` ends it. Don't start a hub song inside the film.
- The summon and title music are cut from the owner's songs by `python3 tools/sounds/cues.py <folder of the songs>`. He turned down music made in code for these, so don't go back to it. Every piece must start on a downbeat, because the game starts it on the player's cut.
- The title waits behind a closed veil for a first tap (`Title.gate`), because browsers allow no sound before one. The name, the light and the big flash follow the song's hits (`HITS` in `title.js`); change them together with the song.
- A new story word goes in `src/core/words.js`: one plain sentence, and nothing the story hasn't told yet.
- Write `[SFX: a bell]` in a chapter and the game rings it with the next line. Use it only for the Forty Bells.

## Bosses that change (0.26.0)
- Rules live in `src/core/turns.js`. Every rule needs an answer the player already holds, and its text must say exactly what it does.
- In battle code read a fighter's element from `u.el`, never from `byId`.

## Story cues and opening menus (0.27.1)
Chapter files can use these cues on their own line. `tools/story/import.py` turns them into `book.js`:
- `[SHOW: KAIRI]` puts a fighter on stage while the narration describes them.
- `[CHOICE: c1a | first answer | second answer]` shows two buttons. The key is `c`, the chapter number and a letter. The answer is saved in `S.story.pick`.
- `[IF c1a=0]` ... `[IF c1a=1]` ... `[END]` holds the lines for each answer. They can be in a later part. A test fails if an answer has no reply in the same part.
- Academy and dock scenes use night paintings when the `[BG]` says night, midnight or pre-dawn. Rooms (`office`, `hall`, `moonlake`) are painted in `tools/places/rooms.js`.

`OPENS` in `save.js` says after which story part each menu opens for a new player. `isOpen(S, screen)` is the only check. Saves from before 0.27.1 have no `gate`, so they keep every menu. `e2e/open.mjs` opens all menus unless its fourth argument is true.

## Forks, keys, camp, friendship and the event (0.28)
- **Road (`trail.js`):** `x9` to `x11` is the quiet road, `y9` to `y11` the guarded one. `closed()` is the only check for a shut node. Keys come from patrols and `y11`. `z13` is the vault, once a week. `CAMP` lists what coins build for good, saved in `S.camp`.
- **Friendship (`bond.js`, `bondtalk.js`):** points in `S.bond.p`. A won fight gives 2, a treat 6, a favourite treat 12. It never makes anybody stronger. Add a scene by adding it to that fighter's list in `bondtalk.js`: the first opens at level 1, then 3, then 5.
- **Event (`fair.js` in core and view):** the dates are in `FAIR`. `FNODES` is the road, `FTALK` the scenes, `FSHOP` the shop. `windFair()` runs once a day and turns left-over embers into coins after the end. For the next event, change `FAIR.id`: progress starts again, and the title is kept.
- **Test by hand:** `node e2e/fair.mjs [w h]`.

## Motion sheets
- **What:** one concept picture per fighter with a dash, a three-hit combo, a spin and slam, and a special. The owner wants every fighter at this level. Saeka (`ginka`) is the first. Her sheet is `art/motion/ginka.jpg`.
- **Add one:** save it as `art/motion/<id>.png` or `.jpg`, run `python3 tools/motion/pack.py <id>` (add `w` for warm light), look at `/tmp/motion.png`, add the id to `MOTION` in `src/view/sprite.js`, build, then `node e2e/motion.mjs <id>` and look at `shots/motion-<id>-*.jpg`. Best on plain dark slate `#2E4256` with no lines or words. Ruled sheets like the first two also work.
- **Small sheets are soft:** under about 2600 pixels wide, redraw it larger first with `tools/motion/upscale.py` and save it as `<id>-big.jpg`, which `cut.py` prefers.
- **Second sheet, `<id>-fall`:** same layout: light hurt 6, knockback 7, launch 8, fallen 8, getting up 8. `pack.py` picks it up by itself. Without it, the older sprite does the lying down. `heavy` plays on a critical, an ultimate or a hit over 30% of health, `ko` is the launch, `up` is for being raised and `win` is the last of it.
- **In battle:** `ROW2`, `TIME2` and `HIT2` say which frames play and when they land. `F.combo` is the two light cuts, which do no damage. `F.slam` is the crater, also for perfect or critical strikes by fighters with heavy weapons. `aura` is for skills that help.
- **Drawn and animated on the owner's PC (best, and the plan from now on):** large pictures from ComfyUI (MOSS key poses, then a short clip per move between them), on flat green. They are in the owner's Google Drive, folder "Saeka sprite sources". `tools/motion/look.py` shows a clip cut out at game size, `art/motion/<id>-film.json` says which frames each move uses, `tools/motion/film.py` makes the sheet (384 x 288 frames, times `sharp`, trimmed and packed) and the line in `src/view/films.js`. `tools/motion/glow.py` turns effects painted on black (claw trail, X, spark) into effect sheets, they are never in the character pictures. `tools/motion/place.py` turns a wide painting into a battle place.
- **Rule for Saeka:** the X slash belongs to her ultimate only. Claws only, no swords.
- **Don't run** `tools/cast/cast.py` on a fighter in `MOTION`: it writes the old sprite over the new one.

## Rift Runs and the leaderboard (0.29)
- **Rules:** `core/run.js`. The run in progress is `S.run` (null when there is none), what is kept between runs is `S.rift`. The road follows from the seed (`roadOf`), so never store it.
- **Blessings:** `BLESS`. Most are passives in the words of `kits.js`; `runMods()` adds them up and `Battle.bless()` applies them. A new blessing goes in `BLESS` and at the end of `BLESS_LATER`. Small events are in `CHANCE`.
- **Squad:** the fight gets its own `g.squad`, not `S.squad`. Guests are fighters the player doesn't own. Limited and raid fighters are never guests.
- **Difficulty:** `RTUNE`, checked by a robot that chooses at random: about 75% wins at depth 1 with ordinary tapping, about 45% at depth 6 and 10 with good tapping.
- **No stamina, no gems spent.** Points pay a weekly track (`RTRACK`), and coins after that.
- **Leaderboard:** `core/board.js`, drawn by the Leaderboard tab in `view/profile.js`. Your ten best runs are `S.rift.log`, your best this week is `S.rift.wk`, friends are `S.rift.pals`. Ten story rivals (`RIVALS`) race each week, follow from the week and day, and are always labelled as rivals. Never add invented players.
- **Friends** come in by a pasted code (`scoreCode`, `readCode`). The check at the end catches typing mistakes, not cheats. There are no scores from strangers until the game has a server: the public page can't save visitors' data. Server rows go into `board()` like friends do.
- **Test by hand:** `node e2e/rift.mjs [w h]`.

## Battle places that change (0.30)
- **Painting to place:** `python3 tools/motion/place.py <name> picture.png <ground row> <first row>`, then `HORIZ` and `PLIGHT` in `view/places.js`, `OILS` if it was painted with a calm floor, and weather in `AIRS` (`core/story.js`).
- **Part of the story:** `PAINTINGS` in `core/story.js` puts a painting on certain chapter parts. Other modes use `WAYS` and `ROADS` in `view/places.js`.
- **Places with depth:** `view/deep.js`. Outline what stands in front in `art/deep/<place>.json`, run `python3 tools/motion/deep.py <place>`, add it to `DEEPS` and `DSET`. Layers painted separately can replace the cut ones: `art/deep/<place>-<layer>.png`. Depth 1 is the fighters' plane: whatever lies there never moves.
- **Moving parts and bosses:** `view/living.js`. A second painting `p-<name>_boss.js`, same layout, goes in `BOSSP` and fades in when a boss changes or falls below half health.
- **Painted effects:** `glow` in `art/motion/<id>-film.json`, then `tools/motion/glow.py`.

## Cunning, wishes and clashes
- Rules in `src/core/mind.js` and `src/core/asks.js`, screen in `src/view/will.js`. `opts.mind` (0 to 4) and `opts.ask` switch them on per fight.
- `think()` must stay free of side effects: the badge over an enemy calls it to say what comes next, and it has to be true.
- A new fighter needs at least two wishes in `WISHES` (60 characters or fewer) and a bio in `src/core/bios.js`. Tests check both.
- Browser tests start with `seen.mind` set, so the explanation does not cover the screen. `e2e/will.mjs` tests it.
