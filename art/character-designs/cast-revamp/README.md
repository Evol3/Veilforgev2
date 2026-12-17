# Cast sprite revamp

New anime designs, pixel sprites and chibi sprite sheets for the 19 roster units and the 16 named banner women, made to match the quality of the grunt sheets (`../grunt-spritesheets/`). **Nothing is wired into the game.** `art/spritesheets`, `art/cards`, `public/` and `src/` were not touched; swapping in is Claude's job (see the GitHub issue "Cast sprite revamp ready to swap in").

![overview](overview.png)

## Layout
Each `<id>/` folder (roster folders use the unit id from `src/game/data.ts`; named women use a name slug):
- `design.png`: full-body anime design (reference for the sprite)
- `pixel.png`: transparent full-size pixel sprite
- `sheet.png`: 4x4 chibi sheet, 1192x804, transparent, 298x201 cells (same as the grunts). Row 1 idle (4), row 2 walk (4), row 3 attack (4: wind-up, strike, impact, recover), row 4 hurt, stagger, knees, defeated
- `frames/`: the 16 frames as PNGs (`idle-0..3`, `walk-0..3`, `attack-0..3`, `hurt-0..3`)
- `idle.gif`, `attack.gif`: previews

Pipeline: design (style reference `../style-reference/raf-anime-sheet.jpg`), then pixel sprite from the design, then sheet from pixel plus design, chroma-keyed (magenta or green, chosen per character so the key never eats the palette) and sliced on a grid. Lookalike work is in [AUDIT.md](AUDIT.md). The 9 variety designs from `docs/casting/sprite-briefs/batch-01.md` are in `../variety-sprites/`.

## Characters
| Folder | Name | Unit | Look | Weapon |
|---|---|---|---|---|
| `aoi` | Aoi Ren | spark flame Duelist | neat short indigo-blue hair, bright eager eyes, crisp white and red academy uniform with a short cape and gold buttons | a katana with a red academy tassel |
| `brine` | Kairi | blaze tide Vanguard | long sea-foam teal braids with gold rings, tanned skin, black pirate bikini top under an open long black and teal captain coat, a glowing teal kraken tattoo covering her  | a giant iron ship anchor on a chain |
| `dren` | Kaien | nova tide Vanguard | sea-green undercut hair, academy mark tattoo on neck, long teal coat with white trim over light armour, white gloves | a huge chain-needle harpoon spear on a chain |
| `halden` | Garan | nova bloom Warden | bald head, grey cracked temple-stone skin with glowing green cracks, moss-green and gold monk robes, one shoulder bare, giant glowing prayer beads orbiting around him | bare stone fists and the orbiting giant prayer beads |
| `ivyne` | Seiran | blaze void Warden | deep plum hair in a sharp bob with one long side lock, a black plague-doctor beak mask pushed up on her head, tight black leather warden bodysuit with straps, glass vials | a long syringe lance with a glass barrel of glowing green serum |
| `jin` | Jin Kurogane | nova flame Duelist | jet-black long hair in a high ponytail, wide straw kasa hat with a short rain veil, charcoal kimono with a vermilion haori, rain drops | two katanas, one in each hand |
| `kael` | Homura Infernum | eclipse flame Vanguard | spiky swept-back black hair with burning crimson-ember tips, gold horned crown, red gold and black royal armour with a torn ember cape; HIS LEFT ARM FROM THE SHOULDER DOW | a flame greatsword held in the right hand |
| `lunette` | Kohaku | nova bloom Skirmisher | long amber-gold hair, big amber fox ears, nine fluffy fox tails each tied with a red ribbon, red and white shrine-dancer outfit with bare shoulders and short skirt, bells | two red ribbon war fans with blade edges |
| `mira` | Mizuki | nova tide Duelist | long wavy azure-blue hair in a side ponytail, white and navy naval officer coat cropped open over a navy corset, gold epaulettes, short skirt, thigh-high boots | a slim silver rapier with a coral-shaped guard |
| `nyxara` | Nyxara Mikazuki | eclipse void Finisher | floor-length straight silver-white hair with a crescent-moon hairpin, violet eyes, black and silver moon-knight armour with a high-slit skirt, thigh-high armoured boots,  | a long curved crescent-moon sword with a glowing violet edge |
| `pell` | Tsubame | spark storm Skirmisher | chestnut short bob with a swallow feather clip, sky-blue and white scout outfit with a long flowing white scarf, crop jacket, shorts and thigh straps, a brown hawk perche | two curved wing-shaped boomerang blades |
| `puck` | Tetsu | blaze flame Vanguard | spiky orange hair, brass goggles on forehead, soot on cheeks, brown leather work apron over a navy shirt with rolled sleeves, brass gears and steam pipes | a huge steam-powered hammer that is also a giant wrench, venting steam |
| `rook` | Shiden | nova storm Marksman | shaggy ash-grey hair, sharp yellow eyes, a mantle of black raven feathers over a gunmetal grey long coat, electric-yellow lightning accents, scarf over mouth | a very long antique rifle with a bayonet |
| `sable` | Kuroha | eclipse void Finisher | black asymmetric bob, one eye stitched shut with violet thread, plum and black assassin outfit with a high collar, bare thighs, torn black cape | a single large hook-sword with a sharp hooked tip and a black blade (no chain) |
| `seraphine` | Seraphine Shion | eclipse bloom Warden | very long pale champagne-gold hair in a hime cut, round gold glasses, white and gold archivist robes with soft sage-green ink trim, deep neckline and high leg slit, a flo | a tall staff shaped like a giant golden quill pen |
| `toma` | Toma Arata | spark storm Skirmisher | messy dark-brown curly hair, ochre short jacket with a cobalt-blue scarf printed like a map, scroll tubes on his back, fingerless gloves | a compass-shaped knife in one hand and a glowing map page in the other |
| `vorr` | Vorr | eclipse storm Bulwark | wild white mane, two big red oni horns, grey-blue skin, bare scarred chest, black and storm-blue hakama and armour, broken iron chains wrapped around arms, crackling blue | a heavy chain flail of iron links crackling with lightning |
| `wynn` | Akari | blaze bloom Warden | dark brown curly hair (#3E2E28), shoulder-length voluminous curls (NOT blonde), white and gold Mender healer robes with gold embroidery, a low neckline and bare shoulders | a tall staff with a big glowing paper lantern hanging from it |
| `ylva` | Fuyuka | blaze tide Marksman | long white hair, pointed elf ears, crown of pale ice antlers, white and ice-blue fur-trimmed revealing ranger outfit, bare midriff, frost sparkles | a living pale-wood longbow shaped like antlers with frost-tipped arrows |
| `beniko-ran` | Beniko Ran | named banner woman | very long bright scarlet hair, ornate gold and red armour bikini-plate with a long red cape, gold tiara | a wavy flame-shaped flamberge sword |
| `emiri-hisui` | Emiri Hisui | named banner woman | bright orange twin braids, emerald green crop top armour and short skirt, jade jewellery, green magic glow | a giant glowing jade crystal greatsword |
| `gin-nekomata` | Gin Nekomata | named banner woman | messy silver-grey hair, grey cat ears, two cat tails, black eyepatch, ragged grey fur cloak over a dark leather bikini top and shorts | claw gauntlets and a big rough cleaver |
| `himari-rosa` | Himari Rosa | named banner woman | pale pastel cherry-blossom pink hair (soft light pink, NOT orange) in two long braids, white and gold paladin plate with a heart-shaped cutout and a pink cape, rose emble | a white winged greatsword |
| `hinata-ori` | Hinata Ori | named banner woman | chestnut-brown hair (#6B4632) in a high ponytail tied with an olive-green ribbon (no braid, not blonde), olive green and bronze ranger half-plate with a bare midriff, sun | a tall rectangular bronze tower shield with a sunflower crest in her left hand and a one-handed short sword in her right |
| `hotaru-ame` | Hotaru Ame | named banner woman | auburn red-brown hair (#9E3B22) in a high curly ponytail with glowing golden flame tips, black and mustard short coat over a crop top, jeans-style dark trousers and boots | a glowing amber greatsword |
| `kotone-kin` | Kotone Kin | named banner woman | long wavy chestnut hair with a gold ribbon, bronze and gold midriff armour, short skirt, gold bracers | a golden broadsword and a small round gold buckler |
| `mao-enka` | Mao Enka | named banner woman | spiky magenta hair, black and magenta rocker armour with a cropped jacket, fishnets, studded choker, flame decals | a huge serrated chainsaw-tooth cleaver sword |
| `mio-aoba` | Mio Aoba | named banner woman | mint-green shoulder-length hair, black crop top and shorts with teal armour plates on arms and legs, leaf motifs | a teal leaf-shaped greatsword |
| `renka-kuro` | Renka Kuro | named banner woman | very long straight glossy black hair in a hime cut (blunt bangs and side locks) trailing down past her hips (NOT a bob), magenta flame wisps trailing from the hair tips,  | a giant pair of scissor blades that can split into two swords |
| `shirase-kuren` | Shirase Kuren | named banner woman | very long black hair with one bold white streak, white and crimson open-back armour dress with a high slit, crimson gloves, red eyes | an extremely long crimson odachi |
| `shizuku-rei` | Shizuku Rei | named banner woman | pale ice-blue chin-length bob with water-droplet ornaments, navy and silver fitted battle dress with bare shoulders and a high slit | a segmented water-whip sword that extends into a flowing blade of water |
| `sora-ao` | Sora Ao | named banner woman | short silver-white pixie cut with a vivid cobalt-blue underlayer visible underneath and lightning-yellow streaks, white and gold sky-knight plate with a short skirt and w | a long double-edged lance-sword |
| `sumire-hai` | Sumire Hai | named banner woman | ash-grey hair (#9A9AA3) in one long thick braid over the shoulder with a small violet flower hairpin, NO hat at all, charcoal and steel-grey layered robes with pale blue  | a scythe-sword with a curved blade |
| `suzume-kogane` | Suzume Kogane | named banner woman | short shaggy copper hair with a sparrow feather clip, cream and brown fur-collared long coat open over a tight top, belts, boots | two short heavy falchions |
| `yoru-shiro` | Yoru Shiro | named banner woman | platinum-blonde undercut with long fringe, midnight-blue long coat open over a black corset, silver buckles, thigh boots | a black bastard sword engraved with a silver moon |
