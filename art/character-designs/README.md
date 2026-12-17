# Character designs for Claude

This folder is concept art only. Do not copy these sheets into `public/veilforge/` and do not treat them as finished sprites, cards, or roster entries. Claude wires art that is already approved for the game. These designs are references for new characters.

Grok owns character design. Claude owns code, sprites, and wiring. Nothing here changes an existing fighter id.

## Current women

`women/` holds the latest set of 16 new adult women, four per sheet, left to right. Names and rarities are on the sprite sheets in `art/spritesheets/women/`.

| Sheet | Name | Rarity |
|---|---|---|
| sheet-1, left to right | Suzume Kogane, Hinata Ori, Emiri Hisui, Shirase Kuren | SR, R, SSR, UR |
| sheet-2 | Mao Enka, Kotone Kin, Yoru Shiro, Himari Rosa | SSR, SR, SR, SR |
| sheet-3 | Shizuku Rei, Hotaru Ame, Renka Kuro, Sumire Hai | SR, SSR, UR, R |
| sheet-4 | Mio Aoba, Beniko Ran, Sora Ao, Gin Nekomata | SSR, SSR, SR, SR |

Each is an adult with a large bust and a very big sword. Eight were revised toward flashier gacha card art, with more revealing outfits and glowing swords. The other eight stay in their original armour and coats.

### women/sheet-1.jpg
1. Short copper hair, cream coat. Unchanged.
2. Honey-blonde braid, olive armour. Unchanged.
3. Orange side braid, cropped emerald top, short skirt, glowing jade greatsword. Revised.
4. Black hair with a white streak, burgundy dress-armour with cut-outs, high slit, crimson glowing sword. Revised.

### women/sheet-2.jpg
1. Spiky magenta hair, cropped jacket, short skirt, magenta energy. Revised.
2. Wavy chestnut hair, light bronze armour, bare midriff, short skirt, gold glowing curved sword. Revised.
3. Platinum undercut, midnight coat. Unchanged.
4. Rose-gold braids. Unchanged.

### women/sheet-3.jpg
1. Icy-blue undercut, white armour. Unchanged.
2. Curly auburn ponytail, open mustard coat, cropped top, amber glowing sword. Revised.
3. Black bob, short crimson and gold dress, high slit, ruby glowing sword. Revised.
4. Lavender-silver hair, grey coat. Unchanged.

### women/sheet-4.jpg
1. Mint hair, cropped black top, short skirt, teal glowing sword. Revised.
2. Long dark-red hair, light gold and red armour, bare midriff, gold-crimson glowing sword. Revised.
3. Cobalt ponytail. Unchanged.
4. Grey hair, eyepatch, cat ears. Unchanged. The cat ears were flagged for Raf and are not decided.

## Style

`style-reference/raf-anime-sheet.jpg` is the anime sheet Raf gave as the look to match: painted anime portrait cards, dramatic lighting, detailed costumes, atmospheric backgrounds.

## Variety designs

`variety/` holds newer designs that are not all greatsword fighters. They are unnamed, adult, and concept art only. Raf has not reviewed this set yet.

### variety/mages.jpg
Four adult mages with staffs, magic circles and spell effects. No greatswords.
1. Long silver-blue hair, pointed ears, sapphire robe, crystal staff, blue magic.
2. Auburn hair, crimson coat, fire orbs and a floating book.
3. Honey-blonde braid, white and gold robes, golden staff and light magic.
4. Long black hair, purple dress, staff, violet magic rings.

### variety/assassins.jpg
Four adult fighters without greatswords.
1. Platinum undercut, dark leather, twin daggers. Close to the platinum undercut woman on women/sheet-2.jpg.
2. Wine-red ponytail, black and crimson outfit, curved knives and a chain.
3. Teal ponytail, scarf, crossbow and a knife.
4. Black bob, silver armour, slim blade. Close to the black bob woman on women/sheet-3.jpg.

### variety/cat-and-dog-ladies.jpg
1. Cream-haired cat lady, cat ears and tail, twin short blades.
2. Black-haired cat lady, cat ears and tail, bell staff and blue magic.
3. Brown-haired dog lady, dog ears and tail, spear.
4. Blonde dog lady, dog ears and tail, sword. The sword is large but not a greatsword.

### variety/elves-and-wolf-ladies.jpg
1. Pale-gold elf, pointed ears, bow and green nature magic.
2. Silver-haired elf, pointed ears, staff and ice magic.
3. Silver wolf lady, wolf ears and tail, claw gauntlet.
4. Auburn wolf lady, wolf ears and tail, bow and a short sword.


## Pixel sprite concepts

`pixel-sprites/` holds one pixel-art sprite concept per character, so the sprites can be worked on from these. They are concepts only, not finished game sprites. The rejected men sheets are not included.

- `pixel-sprites/women/` is the 16 new women, one file each, named by sheet and look.
- `pixel-sprites/variety/` is the 16 variety designs: mages, assassins, cat ladies, dog ladies, elves and wolf ladies.
- `pixel-sprites/cast/` is the existing roster, one file each.
- `pixel-sprites/sheets/` is overview sheets rebuilt from those individual sprites.

## Weapons

`weapons/` is a concept catalogue of 239 weapons across 42 types, including greatswords, swords, katanas, bows, guns, staffs, daggers, chains, claws, fans, scythes, shields and more. The extra weapons are mostly basic ones.

- `weapons/WEAPONS.md` is the readable list, grouped by rarity: N, R, SR, SSR, UR, LR. Banner-specific weapons are listed first.
- `weapons/weapons.csv` and `weapons/weapons.json` are the same list for Claude to load.
- `weapons/weapon-art-blades-and-polearms.jpg` and `weapons/weapon-art-ranged-magic-and-other.jpg` are sample weapon art, not one picture per weapon.

Weapon rarities use N, R, SR, SSR, UR and LR, as Raf asked. N and R are the basic weapons.

Banner-specific weapons are for the UR and LR characters in Claude's prototype:
- LR Nyxara Mikazuki: Moonfall, Banner and Moonhunt Eclipse.
- UR Homura Infernum (Kael): Ember Throne and Dragonheat Edge.
- UR Seraphine Shion: Margin Note and Unwritten Deaths.
- UR Vorr: Star Chain and Unnamed Bolt.

Sable / Kuroha is Eclipse in this repo, but Claude's 15-fighter list does not mark Sable as UR or LR, so no banner weapon is assigned to Sable.

These are concepts. Do not add them to the game until Raf approves them.

## Grunts (enemy soldiers)

Common enemy troops of one faction, the Ashen Legion. They are faceless and masked, in matching gunmetal and crimson uniforms. They are not playable characters. Concept art only, not wired into the game.

- `grunts/`: anime designs, one PNG each, plus `overview.jpg`.
- `pixel-sprites/grunts/`: pixel concepts, plus `pixel-sprites/sheets/grunts.jpg`.
- `grunt-spritesheets/<name>/`: chibi sheet (`sheet.png`, 4x4 grid of 298x201 cells), single frames, `idle.gif` and `attack.gif`.

| Name | Role |
|---|---|
| ash-footsoldier | Sword footsoldier. Basic line infantry with a one-handed sword and round buckler. |
| ash-pikeman | Spearman. Long spear, keeps enemies at reach with forward thrusts. |
| ash-bulwark | Shield bearer. Tower shield and spiked mace, the tank of the squad. |
| ash-crossbowman | Crossbowman. Hooded ranged shooter with a heavy crossbow and goggle visor. |
| ash-acolyte | Acolyte caster. Hooded robed mage with a bone staff and red crystal, casts blood-red runes. |
| ash-skulker | Dagger skirmisher. Fast hooded scout with twin curved daggers. |
| ash-brute | Heavy brute. Huge horned heavy with a two-handed war hammer and ground smash. |
| ash-sergeant | Squad leader. Ornate armour, red plume, single falchion and a signal horn. |

### Four more grunt factions

Four new factions, each with its own palette and armour style (not a recolour of the Ashen Legion). Same eight roles, with weapons and silhouettes adapted to each faction.

| Faction | Folder slug | Palette and armour |
|---|---|---|
| Rimeguard | `rimeguard` | white and icy pale blue; fur-trimmed scale mail and lamellar, wolf-fur mantles, horned helmets, ice-blue visors or bone face-guards |
| Onikage Host | `onikage` | glossy black lacquer and gold with small teal cords; Japanese lamellar armour, kabuto helmets, red-eyed oni menpo masks |
| Thornwild | `thornwild` | forest green, moss and bone white; hardened leather, bark and carved wood plates, bone pieces, beast skull masks and antlers |
| Voidsworn | `voidsworn` | deep purple and glossy black with glowing violet trim; sleek angular arcane plate, faceless helmets with glowing violet crystal visors |

Each faction lives in its own subfolder, and the Ashen Legion files stay where they were:

- `grunts/<faction>/`: anime designs, one PNG each, plus `overview.jpg` and a README.
- `pixel-sprites/grunts/<faction>/`: pixel concepts, plus `pixel-sprites/sheets/grunts-<faction>.jpg`.
- `grunt-spritesheets/<faction>/<name>/`: chibi sheet (`sheet.png`, 4x4 grid of 298x201 cells), single frames, `idle.gif` and `attack.gif`.

The ranged role is `onikage-archer` and `thornwild-archer` (bows), and the Thornwild caster is `thornwild-shaman`.

## Cast sprite revamp and variety sprites
- `cast-revamp/`: new designs, pixel sprites and 4x4 chibi sheets (1192x804, 298x201 cells) for the 19 roster units and 16 named banner women. See `cast-revamp/README.md`, `cast-revamp/AUDIT.md` and `cast-revamp/overview.png`.
- `variety-sprites/`: the same for the 9 designs in `docs/casting/sprite-briefs/batch-01.md`.
- Not wired into the game yet.
