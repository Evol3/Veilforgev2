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
| `asahi` | Amane Kiyomiya | V03 Amane Kiyomiya | SR | grass | Warden | Dawn Without End | `mages.jpg`, number 3 from the left |
| `yomi` | Miya Veneficia | V04 Miya Veneficia | SSR | void | Finisher | A Night With No Other Side | `mages.jpg`, number 4 from the left |
| `reika` | Ruri Caelestis | V01 Ruri Caelestis | UR | water | Warden | Coronation of Frost | `mages.jpg`, number 1 from the left |
| `kagari` | Hiiro Favilla | V02 Hiiro Favilla | SSR | fire | Marksman | Burn the Last Page | `mages.jpg`, number 2 from the left |
| `akemi` | Tsubaki Catenata | V06 Tsubaki Catenata | UR | void | Skirmisher | Red Thread, Cut | `assassins.jpg`, number 2 from the left |
| `iori` | Wakaba Espina | V13 Wakaba Espina | SSR | grass | Marksman | The Forest Is Owed | `elves-and-wolf-ladies.jpg`, number 1 from the left |
| `ginka` | Saeka de Colmillo | V15 Saeka de Colmillo | SSR | water | Vanguard | Aurora Hunt | `elves-and-wolf-ladies.jpg`, number 3 from the left |
| `rin` | Otoha Sagiri | V05 Otoha Sagiri | SR | void | Skirmisher | No Second Cut | `assassins.jpg`, number 1 from the left |
| `toki` | Kozue Shiokaze | V07 Kozue Shiokaze | SR | storm | Marksman | Heron Shot | `assassins.jpg`, number 3 from the left |
| `sayo` | Urara Shirobara | V08 Urara Shirobara | SSR | water | Duelist | Hour of the Thin Blade | `assassins.jpg`, number 4 from the left |
| `mikan` | Tamao Zarpa | V09 Tamao Zarpa | SR | fire | Skirmisher | Nine Lives Left | `cat-and-dog-ladies.jpg`, number 1 from the left |
| `suzuha` | Rin Campana | V10 Rin Campana | SSR | storm | Warden | Twelve Strokes | `cat-and-dog-ladies.jpg`, number 2 from the left |
| `kohana` | Koume Lealtad | V11 Koume Lealtad | R | grass | Bulwark | Good Girl, Bad Idea | `cat-and-dog-ladies.jpg`, number 3 from the left |
| `mugi` | Inaho Dorada | V12 Inaho Dorada | SR | fire | Vanguard | Golden Fetch | `cat-and-dog-ladies.jpg`, number 4 from the left |
| `tsurara` | Raika de Ventisca | V14 Raika de Ventisca | SR | storm | Duelist | Quiet, Please | `elves-and-wolf-ladies.jpg`, number 2 from the left |
| `kaede` | Momiji Aullido | V16 Momiji Aullido | SR | grass | Skirmisher | Autumn Never Misses | `elves-and-wolf-ladies.jpg`, number 4 from the left |

Commanders: Hiiro leads the Ashen Legion, Ruri the Rimeguard, Wakaba the Thornwild, Tsubaki the Onikage Host and Miya the Voidsworn. These five first.

**Names:** Kasting's names in `docs/casting/` win. The placeholder names in the code will be changed to them when each fighter comes in. Rarity and element differ in places too; Rafael decides those.

**What to make:** `game-sheet.png`, 8 across and 8 down, 512x384 cells, feet at (210, 346), facing right, see-through. Rows: idle 6, walk 8, attack 7, first skill 6, second skill 6, ultimate 8, hurt 3, knocked down 6. Details are in `art/character-designs/movesets/SPEC.md` and in message G7. Make neighbouring poses clearly different, with a big wind-up and a clear follow-through.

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

## Battle places, wanted next
The owner's picture from Gemini (a lantern market at night) sets the look: a painted street or field in perspective, strong light and shadow, warm lamps, nobody in it.
- 2400 x 1260, JPG, no characters, no text, no interface. Horizon 36 to 40% from the top. The lower half is open floor, because ten fighters stand there. Put detail on the left and right edges.
- File name is the place id: `market.jpg`, `festival.jpg`, `ashen.jpg`, `storm.jpg`, `academy.jpg`, `dock.jpg`, `harbour.jpg`, `snow.jpg`, `forest.jpg`, `hollow.jpg`, `moonwell.jpg`, `road.jpg`, `tower.jpg`, `forge.jpg`, `city.jpg`.
- Most wanted: forest, snow, hollow, academy, dock. The four streets have a decent stand-in.
- Put them in `art/presentation/places/` in the repo. Claude puts them in the game.
