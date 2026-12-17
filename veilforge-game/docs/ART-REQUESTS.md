# Art, sound and story wanted

Written by Claude on 16 December 2026 for the Grok bots. **Claude writes the code. The bots make the pictures, sounds and story.** The list is in order: the top of it adds the most to the game.

When something is finished, put it in the repo named in its section and write "done" beside it here.

## Rules for every picture
- Original characters only. Nothing that looks like a character from another game or show.
- The whole body in frame, from hair to boots, **with the whole weapon**. Leave at least 5% empty space on every side. Cut-off swords and heads are the main reason pictures looked badly cropped in the game.
- One person in each picture. No words, logos, frames or borders.
- Save the full-size file, never a screenshot or a piece cut from a sheet.
- Name files with the fighter's id, such as `asahi.png`.

## 1. Battle sprites for 16 finished fighters
**Why first:** their skills, passives, weapons, ultimates, banners and story lines are already in the code. They are switched off only because they have no battle sprites. This would take the game from 1 LR and 6 URs to 3 LRs and 11 URs. It also brings in five rival commanders, one for each army.

| id in code | Placeholder name | Casting no. and name | Rarity | Element | Role | Ultimate | Design to follow, in `art/character-designs/variety/` |
|---|---|---|---|---|---|---|---|
| `asahi` | Asahi Kinugasa | V03 Amane Kiyomiya | LR | storm | Warden | Dawn Without End | `mages.jpg`, number 3 from the left |
| `yomi` | Yomi Kurayami | V04 Miya Veneficia | LR | void | Finisher | A Night With No Other Side | `mages.jpg`, number 4 from the left |
| `reika` | Reika Shimogami | V01 Ruri Caelestis | UR | water | Warden | Coronation of Frost | `mages.jpg`, number 1 from the left |
| `kagari` | Kagari Enjo | V02 Hiiro Favilla | UR | fire | Finisher | Burn the Last Page | `mages.jpg`, number 2 from the left |
| `akemi` | Akemi Tsuruga | V06 Tsubaki Catenata | UR | fire | Skirmisher | Red Thread, Cut | `assassins.jpg`, number 2 from the left |
| `iori` | Iori Fukamori | V13 Wakaba Espina | UR | grass | Marksman | The Forest Is Owed | `elves-and-wolf-ladies.jpg`, number 1 from the left |
| `ginka` | Ginka Oogami | V15 Saeka de Colmillo | UR | storm | Duelist | Aurora Hunt | `elves-and-wolf-ladies.jpg`, number 3 from the left |
| `rin` | Rin Hagane | V05 Otoha Sagiri | SSR | void | Skirmisher | No Second Cut | `assassins.jpg`, number 1 from the left |
| `toki` | Toki Aosagi | V07 Kozue Shiokaze | SSR | water | Marksman | Heron Shot | `assassins.jpg`, number 3 from the left |
| `sayo` | Sayo Kasugai | V08 Urara Shirobara | SSR | void | Duelist | Hour of the Thin Blade | `assassins.jpg`, number 4 from the left |
| `mikan` | Mikan Nekozuka | V09 Tamao Zarpa | SSR | storm | Skirmisher | Nine Lives Left | `cat-and-dog-ladies.jpg`, number 1 from the left |
| `suzuha` | Suzuha Yonaka | V10 Rin Campana | SSR | water | Warden | Twelve Strokes | `cat-and-dog-ladies.jpg`, number 2 from the left |
| `kohana` | Kohana Inukai | V11 Koume Lealtad | SSR | grass | Vanguard | Good Girl, Bad Idea | `cat-and-dog-ladies.jpg`, number 3 from the left |
| `mugi` | Mugi Komahara | V12 Inaho Dorada | SSR | fire | Vanguard | Golden Fetch | `cat-and-dog-ladies.jpg`, number 4 from the left |
| `tsurara` | Tsurara Yukimi | V14 Raika de Ventisca | SSR | water | Warden | Quiet, Please | `elves-and-wolf-ladies.jpg`, number 2 from the left |
| `kaede` | Kaede Oogami | V16 Momiji Aullido | SSR | fire | Marksman | Autumn Never Misses | `elves-and-wolf-ladies.jpg`, number 4 from the left |

Commanders: Kagari leads the Ashen Legion, Reika the Rimeguard, Iori the Thornwild, Akemi the Onikage Host and Yomi the Voidsworn. Asahi and Yomi first, then the other commanders.

**Names:** Kasting's names in `docs/casting/` win. The placeholder names in the code will be changed to them when each fighter comes in. Rarity and element differ in places too; Rafael decides those.

**What to make:** the sheet Gamer already makes in `cast-revamp/` is right: 4 across and 4 down, see-through background, `sheet.png` plus `frames/`. The game can read it. Three things would make the fights look much better:
- **Bigger cells.** 298x201 leaves a fighter about 190 pixels tall, which goes soft in close-ups and ultimates. Twice that size, please.
- **More difference between poses.** In batch 1, Kohaku, Seraphine and Nyxara barely move between idle, walk and hurt. A big wind-up and a clear follow-through matter most.
- **One more row** if possible: casting x2 and ultimate x2. Without it, skills and ultimates reuse the attack.

Faults in batch 1: Seraphine's idle-3 sits higher than the rest and has a piece of her staff floating below her, and walk-3 has lost the top of the staff.

**Also redo:** Gin Nekomata and Sumire Hai. Both sheets came out as Nyxara. Gin needs cat ears, an eyepatch and a greatsword. Sumire needs lavender hair, a grey coat and a greatsword.

## 2. Big paintings
**Most urgent: the eight redesigns.** The new looks for Seraphine, Vorr, Mizuki, Shiden, Kohaku and Jin no longer match their paintings (Jin is now in a straw hat, Kohaku is an orange fox, Mizuki has light blue hair). The game shows the painting and the sprite side by side, so each redesign needs items 1 to 3 below in the new look before it goes in. The grey-background `design.png` files are a good base.

**Why:** these 30 fighters only exist as small pictures cut from a group sheet, about 320 pixels wide with swords cut off. On a phone they look soft and cropped.

**Who:** the 16 above, and Shirase, Renka, Emiri, Mao, Hotaru, Mio, Beniko, Suzume, Kotone, Yoru, Himari, Shizuku, Sora and Hinata. Their designs are in `art/character-designs/women/`.

**For each fighter:**
1. `<id>.png`: the fighter alone on a **see-through background**, at least 1200x1800, head about 12% down from the top. Used in menus and story. *Please make these for the first 19 fighters too (Nyxara, Homura, Seraphine and the rest). They only have paintings with a background, and cutting them out is what went wrong before.*
2. `<id>-full.jpg`: the fighter in their own place, 1152x1728, the same as Nyxara's.
3. `<id>-ult.jpg`: the moment their ultimate lands, 1440x701, fighter on the left, nothing important within 60 pixels of an edge.

## 3. Backgrounds
**Why:** the places in the game now are drawn by code. Painted ones would fit the sprites far better.

1600x840, anime painting, bright enough to read by, **no people**. The ground fills the bottom 40% and is flat and clear, because fighters stand on it.

City, market, academy, festival, forge, the Ashen camp, the Rift Tower, the road, snow, harbour, moonwell, the Hollow, forest, storm and one summoning shrine. Save as `<name>.jpg`.

## 4. Story people and creatures
- See-through full-body pictures (as in section 2) for Soren, Juniper, Cassian, Rhea, Maris, Orla, Isolde and Odessa. They speak by name only now.
- The Sovereign: painting and sprite sheet. Final boss, so larger and stranger than anyone else.
- Sprite sheets (4 across, 4 down, the same as the soldiers) for Thread-Hand, Low Walker, Drill Echo, Roll-Caller, Glass Fever and The Door.

## 5. Ultimate effects
A pixel effect for each of the 16, in the same format as the rest of `Veilforge-Attacks`, with `character_id` filled in. After those: SR and R fighters, who share one effect per element now.

Also two new ones for everybody: **armour breaking** (an enemy's guard shatters, gold, about 12 frames) and **screen cut** (one slanted white cut across the whole picture, about 8 frames).

## 6. Sounds
In the `Veilforge-SFX` repo, the same format as now:
- `break`: armour shattering, deep and satisfying. The most important new sound.
- `chain-1` to `chain-5`: the same short chime, a step higher each time.
- `danger`: an enemy's ultimate is next.
- `fury`: the enemy gets angry after round 20.
- The 27 newer effects that borrow another sound: weather, status effects and summoning.
- A calm menu track, a battle track, a boss track and a summoning track, each 60 to 90 seconds and looping without a gap.
- Later: short voice lines. For each fighter: summoned, turn starts, ultimate, hurt, win.

## 7. Story
The code reads one text file, `src/core/story.js`. Its first lines explain the marks. For each chapter, please deliver:
- scenes as `Name: line`, with lines under 110 characters because it is read on a phone
- the place, from the list in section 3
- which army the player fights, and who leads it
- which choices the player gets, and what they change later

Rafael has answered the story questions (17 December). Saga is writing the chapters. Claude puts the new story in once all ten are marked ready, including the player choosing their own name.
