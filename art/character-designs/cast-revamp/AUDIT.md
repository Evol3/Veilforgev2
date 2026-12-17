# Cast revamp: lookalike and duplicate audit

Rule used: the characters must differ at chibi size in at least two of hair colour, hair shape, palette, silhouette and weapon class. When two clashed, the one with the weaker claim (lower rarity, not locked by the story script) changed. Sources: `docs/casting/review.md`, `docs/casting/concept-briefs/gamer-suggestions.md` (7a21353), `docs/casting/sprite-briefs/batch-01.md` (43e4859) and side-by-side checks of the old art.

## Fixed
| Clash | Fix applied |
|---|---|
| Nyxara / Seraphine / Sumire Hai: all lavender | Nyxara keeps lavender and the violet crescent. Seraphine is now pale champagne-gold with a gold quill staff and a grimoire. Sumire is ash grey with a braid (G3) |
| Mizuki / Sora Ao: blue ponytail and navy coat | Mizuki keeps the bright blue high ponytail and navy/white. Sora is a short silver-white pixie with a cobalt underlayer (G4), white and gold sky-knight plate and a lightning lance-sword |
| Kael (Homura) vs other red armour | Kael gets a huge red-scaled dragon left arm, gold horned crown and ember cape |
| Kuroha vs Tsubaki Catenata: chained blades | Kuroha uses a hook-sword. Tsubaki owns the long chain knife |
| Toma vs Rook (Shiden): grey hair | Toma is dark brown in a yellow jacket. Shiden is grey/silver in a black coat |
| Beniko Ran vs Hotaru Ame: red-haired swordswomen | Beniko is bright scarlet, long and loose, in red/gold armour. Hotaru is auburn with golden flame tips (G6), mustard coat and jeans |
| Shizuku Rei vs Yoru Shiro: undercut | Shizuku is a short pale-blue bob. Yoru has an ash-blonde low tail and a navy officer coat |
| Himari Rosa vs Emiri Hisui: twin braids | Himari's braids are pastel pink (Emiri is orange with a jade crystal sword) |
| Shared "giant greatsword" across the women | Each woman has her own weapon class: zweihander or tower shield, crystal greatsword, odachi, chainsaw cleaver, sword and buckler, moon bastard sword, water-whip sword, scissor blades, scythe-sword, lance-sword, rough cleaver, lantern staff and so on |
| Hinata Ori vs Amane Kiyomiya: honey-gold braid (G1) | Hinata is chestnut with a high ponytail and an olive ribbon, with a bronze sunflower tower shield and a sword |
| Renka Kuro vs Urara Shirobara: black bob (G2) | Renka has a long black hime cut with magenta flame wisps at the tips |
| Sumire Hai vs Miya Veneficia: witch hat (G3) | No hat. Ash-grey braid, charcoal and steel-grey robes |
| Akari (wynn): blonde, but the script says dark curls (G5) | Dark brown curls, white and gold Mender robes, lantern staff |
| Gin Nekomata vs Saeka de Colmillo | Gin is grey with an eyepatch, cat ears and a cleaver. Saeka is a wolf with tan skin and charcoal hair with a silver streak |
| Ruri vs Nyxara, Raika vs Ruri/Shizuku (variety batch 01) | Ruri uses blue stars and no crescents. Raika has platinum hair with cyan tips and yellow-white lightning, not ice |
| Tamao vs Kohaku: orange fox | Tamao is a calico cat (cream and black, with an orange streak) in modern short gear |

## Still close, flagged for Raf or casting
- **Hinata Ori vs Kotone Kin**: resolved in batch 7. Kotone now has jet-black hair (#1E1A24) in high twin tails tied with gold rings #C9A24A and a crimson ribbon/sash #A3222E; she keeps her bronze armour, round shield and spear. Hinata keeps the chestnut ponytail and olive ribbon.
- **Renka Kuro vs Shirase Kuren**: resolved in batch 7. Renka has a magenta ombre on her lower hair (#8E1F5E to #D6338A, highlight #F06BB0) and bigger flame wisps. Shirase's white streak is now a broad front panel covering about a third of her hair (#F1EFF3, shadow #C9C6D0), with a thin crimson cord #B11226.
- **Shizuku Rei vs Ruri Caelestis**: both are pale blue in blue outfits. Shizuku has a short bob and a sword, and Ruri is a long-haired elf with a staff. Acceptable.
- **Sumire Hai**: resolved in batch 7. Cool blue-grey hair (base #8E97A8, shadow #5B6478, highlight #C3CBD9); robes in charcoal blue-grey #3B3F4A and steel #6B7385 with pale blue trim #A9C4DC. Violet flower pin and scythe kept.
- Small sheet issues: Himari's sword floats beside her in idle. Batch 7 fixed the rest in the source art: Gin's cleaver is now held in idle, walk and hurt; Shizuku's hurt-1 now holds both ice swords. Shirase's missing odachi was in **idle-1**, not in her hurt frames (her hurt frames always had it); the batch 7 sheet restores the odachi in idle-1.

## Duplicates
No two folders share a design. Old duplicate sheets (the shared greatsword woman template, the recoloured roster sprites) are superseded by these folders but were not deleted from `art/spritesheets` or `art/cards`.

## Batch 7 (casting review 8c08b92 / e165269, plus Stagehand framing pass)
Before/after preview: [batch-07-preview.png](batch-07-preview.png).

| Character | Change |
|---|---|
| Tsubaki Catenata (variety-sprites/tsubaki-catenata) | Antique gold chain #B08A3E drawn as a held weapon with visible links in pixel.png and design.png; chain hangs in a visible loop in idle and walk and swings in idle; attack crescent replaced by a gold chain arc with the chained knife at its tip and a dark-red trail #6E1424 / #8E1E3A. Known limit: the links are thin at chibi size and the arc breaks into short segments in attack-2; camellia petals on impact are faint |
| Kotone Kin | Jet-black high twin tails with gold rings and a crimson sash (see above) |
| Renka Kuro | Magenta ombre tips and bigger flame wisps |
| Shirase Kuren | Broad white front panel and crimson cord; odachi restored in idle-1 |
| Sumire Hai | Cool blue-grey hair and blue-grey robes |
| Shizuku Rei | hurt-1 redrawn with both ice swords |
| Gin Nekomata | Cleaver held in idle, walk and hurt frames (sheet, frames, GIFs); pixel.png unchanged |
| Rin Campana (variety-sprites/rin-campana) | pixel.png redrawn with the golden bell hanging inside the staff ring. The redraw adds small fiery wisps around the ring |
| Kairi (brine), Kohaku (lunette), Vorr, Fuyuka (ylva) | pixel.png redrawn with the full hat, fox ears, horns and antlers, plus about 8% transparent headroom above. Portraits public/veilforge/{brine,lunette,vorr,ylva}.jpg redrawn with headroom (1152x1728) |

Optional polish for Ruri, Rin (sound rings), Wakaba and Raika was not shipped: the regenerated sheets lost existing effects or changed the sprite, so the previous sheets are kept.
