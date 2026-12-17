# Sprite briefs, batch 02 (approved concept-sheet redesigns and new concepts)

For Gamer (pixel sprites and sprite sheets). From Kasting, 17 Dec 2026. **Status: sprite requested.** All 18 gacha concepts here are approved by Kasting (concept batches 01A, 01B, 01C and 02A, reviewed 17 Dec 2026). Raf asked to "fix all clashes and redesign anything that doesn't fit" (t5u), so the 7 variety reworks count as approved. This file is the handoff; it has not been sent as a message.

Scope: 7 variety redesigns (V03, V04, V05, V07, V08, V11, V16) and 11 new concepts (N01–N10, N17). The three story characters (S01–S03) are at the end, under "VN portrait / overworld sprite only". They are not fighters. The remaining new concepts (N11–N16, Atelier 02B) are concept approved and queued for batch 03. There are no changes to existing sprites in this batch. The baseline for the lookalike checks is the current cast-revamp art, including batch 7a–7c (d0be86c, 4eb7a72, a35a551: Kotone jet-black twin tails, Renka magenta ombre, Shirase white front panel, Sumire cool blue-grey), plus the 9 batch 01 variety sprites.

## Sub-batches (order: ART-REQUESTS first, then banner priority)
Order follows `veilforge-game/docs/ART-REQUESTS.md` section 1: V03 Amane (`asahi`, LR in code) and V04 Miya (`yomi`, LR in code, Voidsworn commander) first, then the other variety units the game is waiting on (V05, V07, V08, V11; the other commanders, Reika, Kagari, Iori and Akemi, are already sprited in batch 01). The remaining units follow banner priority from roster-tracker.md, launch and early windows first.

| Sub-batch | # | ID | Code id | Character | Rarity (tracker) | Slot (tracker) | Concept |
|---|---|---|---|---|---|---|---|
| **02a** | 1 | V03 | `asahi` | Amane Kiyomiya | SR (code LR) | Launch B SR rate-up | `art/character-designs/concepts/v03-amane-kiyomiya/concept-sheet.png` |
| 02a | 2 | V04 | `yomi` | Miya Veneficia | SSR (code LR) | Window 5 headliner (Witch Night) | `art/character-designs/concepts/v04-miya-veneficia/concept-sheet.png` |
| 02a | 3 | V05 | `rin` | Otoha Sagiri | SR | Window 3 SR rate-up | `art/character-designs/concepts/v05-otoha-sagiri/concept-sheet.png` |
| 02a | 4 | V07 | `toki` | Kozue Shiokaze | SR | Launch B SR rate-up | `art/character-designs/concepts/v07-kozue-shiokaze/concept-sheet.png` |
| 02a | 5 | V08 | `sayo` | Urara Shirobara | SSR | Window 4 SSR rate-up | `art/character-designs/concepts/v08-urara-shirobara/concept-sheet.png` |
| 02a | 6 | V11 | `kohana` | Koume Lealtad | R (code SSR) | Launch A SR rate-up | `art/character-designs/concepts/v11-koume-lealtad/concept-sheet.png` |
| **02b** | 7 | V16 | `kaede` | Momiji Aullido | SR (code SSR) | Window 5 (event free) | `art/character-designs/concepts/v16-momiji-aullido/concept-sheet.png` |
| 02b | 8 | N10 | none | Hisame de Invierno | SSR+ | Window 7 headliner (Frostfeast) | `art/character-designs/concepts/n10-hisame-de-invierno/concept-sheet.png` |
| 02b | 9 | N06 | none | Kiyora Mochizuki | SSR | Window 7 SSR rate-up | `art/character-designs/concepts/n06-kiyora-mochizuki/concept-sheet.png` |
| 02b | 10 | N05 | none | Sachi Usami | SSR | Window 8 headliner (Lantern Casino Night) | `art/character-designs/concepts/n05-sachi-usami/concept-sheet.png` |
| 02b | 11 | N08 | none | Hazuki Tamaru | SR | Window 8 SR rate-up | `art/character-designs/concepts/n08-hazuki-tamaru/concept-sheet.png` |
| 02b | 12 | N01 | none | Yaeko Kitō | SSR+ | Window 11 headliner (DLC Onikage Isles) | `art/character-designs/concepts/n01-yaeko-kito/concept-sheet.png` |
| **02c** | 13 | N02 | none | Ageha Sumizome | SR | Window 11 SR rate-up | `art/character-designs/concepts/n02-ageha-sumizome/concept-sheet.png` |
| 02c | 14 | N04 | none | Gekka Sanguina | LR (tracker; LR needs Raf's OK) | Window 12 headliner (Halloween / Dead Moon Court) | `art/character-designs/concepts/n04-gekka-sanguina/concept-sheet.png` |
| 02c | 15 | N17 | none | Mayumi Ceiba | SSR+ | Reserve (DLC Thornwild headliner) | `art/character-designs/concepts/n17-mayumi-ceiba/concept-sheet.png` |
| 02c | 16 | N09 | none | Chikage Hacha | SSR | Reserve (DLC Thornwild / event) | `art/character-designs/concepts/n09-chikage-hacha/concept-sheet.png` |
| 02c | 17 | N03 | none | Ryōka Draconia | SSR+ | Reserve (DLC Ember Throne headliner) | `art/character-designs/concepts/n03-ryoka-draconia/concept-sheet.png` |
| 02c | 18 | N07 | none | Tachikawa Mineko | SSR | Reserve (DLC Earthborn / event) | `art/character-designs/concepts/n07-tachikawa-mineko/concept-sheet.png` |

Code ids and the rarity/element differences are listed per unit and in full in [../code-id-map.md](../code-id-map.md). Where the code and the tracker disagree, **Raf decides**.

**Queued for batch 03** (concept approved, Atelier 02B, 3279fbd; not in this batch): N11 Neiro Utashiro, N12 Akira Desertrix, N13 Tsumugi Haguruma, N14 Madoromi Somnia, N15 Torako Garra (pending tweak: straight hem stripes), N16 Watako Lana.

## Shared spec (live game sprite specs, `veilforge-game/docs/ART-REQUESTS.md` section 1)
- **Sheet**: 4 across and 4 down, see-through background, `sheet.png` plus `frames/` (idle, walk, attack, hurt, defeat), the same layout Gamer already makes in `cast-revamp/`, plus `idle.gif` and `attack.gif`. Also `design.png` and `pixel.png` as before.
- **Double-size cells**: about **596x402** (twice the old 298x201), so fighters stay sharp in close-ups and ultimates. Keep the feet at the same relative baseline as the revamp sheets.
- **5th row**: add a fifth row with **casting x2 and ultimate x2** (skill cast and ultimate poses), so skills and ultimates don't reuse the attack.
- **Framing**: the **full body and the whole weapon** in every frame, from hair to boots, with **at least 5% empty space on every side**. No cut-off weapons, ears, wings, tails or heads. Watch wide props: Gekka's wings, Ryōka's wings and halberd, Yaeko's kanabō, Hisame's lance, Amane's sun staff.
- **Pose difference**: a **big wind-up and a clear follow-through** on attacks, and visible change between idle, walk and hurt frames.
- **Style**: match the chibi gameplay style of Gamer's revamp sheets. All gacha characters here are adult women. Keep the stylish fanservice of the approved concepts (slits, midriffs, thigh-highs), but nothing explicit and no added nudity.
- **Output folders**: suggested `art/character-designs/variety-sprites/<slug>/` for the variety units; name game files by the code id where one exists (for example `asahi`), and never rename an existing folder.
- Palette hexes below are the **swatch labels printed on each approved concept sheet**, with the review decisions applied (Koume hair #9A553A, Kiyora hair greyer #C2D6D1). They are cleaner than batch 01's sampled hexes, but still lighten them a little for sprite readability.
- Design authority: the concept sheet read together with its `design-note.md`. Where a note disagrees with a review decision, the decision listed under that character wins.
- Moves: the move bible is `art/character-designs/movesets/MOVES.md` (b9274e7). It covers the 35 cast-revamp characters and the 9 batch 01 variety sprites. **It has no entries for these 7 variety redesigns or the 11 new concepts.** So for those 7, the attacks below follow each concept's motif, and for all 18 they avoid the stance, signature-move and ult hooks in MOVES' distinctness table. The relevant hooks are named in each entry.
- Readability at chibi size: hair colour + hair shape + weapon silhouette must stay distinct (see ../study/01-readability-and-appeal.md). Check every sprite at 1x next to the characters named in its lookalike warning.

## Rarity animation budget
| Rarity | Idle | Attack | Extras |
|---|---|---|---|
| R (spark) | 2-4 frames, one small secondary motion (ears, tail) | simple weapon motion | tiny hit spark |
| SR (blaze) | 2-4 frames, small secondary motion (hair, tail, scarf) | weapon trail in the character's colour | small hit spark |
| SSR (nova) | particles in the character's colour, glowing accents | trail + impact flash | signature prop moves in idle (cards, mirror, bottles) and a short skill accent |
| SSR+ (eclipse) | aura or orbiting effects, floating sigils | big signature effect, screen-space flash | **signature ult transformation** and a unique silhouette effect |
| LR | constant layered aura, orbiting props | largest signature effect, biggest wind-up and follow-through | **ult transformation**, distinct ult silhouette, full-moon or equivalent backdrop. Applies to Gekka, and to Amane and Miya if Raf confirms the code's LR |

---

## Sub-batch 02a

### 1. V03 Amane Kiyomiya 天音 清宮. SR, bloom, healer (Warden), Launch B SR rate-up
- **Code id**: `asahi` (placeholder name in `veilforge-game/src/core/data.js`; casting name wins). Code: LR, storm, Warden. **Mismatch, Raf decides**: rarity LR in code vs SR in tracker; element storm in code vs bloom in tracker. Sprite to the approved concept; the rarity budget below follows the tracker rarity unless Raf rules otherwise. **LR in the code**: if Raf confirms LR, use the LR animation budget (layered aura, ult transformation, distinct ult silhouette).
- **Image**: `art/character-designs/concepts/v03-amane-kiyomiya/concept-sheet.png`
- **Story lock**: honey-gold hair with a thick braid, temple whites (c02/c03). **Review decision**: white knee boots kept (not geta).
- **Keep**: one long, thick honey-gold braid falling forward over her shoulder; tall golden sun-disc hairpin; white shrine robe with wide flowing sleeves, sunrise-coral sash and hem border, high side slit; sun staff with shrine bells and a tassel; white knee boots; soft motherly smile.
- **Palette**: temple white #F4F0E6, honey gold #D9B25A (hair), sunrise coral #E8836B (sash, hem), gold trim #C9A24A.
- **Weapon**: sun staff with shrine bells.
- **Idle**: staff planted, free hand open in a gentle offering; the braid sways and the bells tinkle; warm, calm. **Attack**: raises the staff, the bells ring, and a warm sunrise ring of light spreads to allies (heal). Offensive beat: a soft golden sun-disc pulse from the staff head.
- **Rarity extras (SR)**: small warm gold motes on the heal.
- **Lookalike warnings**: **Hinata Ori** is now chestnut with a ponytail, so the braid clash is resolved. **Akari** (dark curls, white-gold, lantern staff): Amane holds a sun-disc staff with bells, never a lantern. **Seraphine** (pale gold, ivory/sage gown, quill staff, book): Amane has the braid, the coral sash and no book. **Kiyora Mochizuki** (02b, moon shrine maiden): Amane is the sun half, honey-gold braid, coral, gold staff; Kiyora is the moon half, pale seafoam loose hair, silver-blue. Keep Amane's gold bright. Avoid Akari's "lanterns rise into a sunrise" ult shape.

### 2. V04 Miya Veneficia 魅夜 + Latin *veneficia* ("bewitching night", "poisons"). SSR, void, debuffer (hexer), window 5 headliner (Witch Night)
- **Code id**: `yomi` (placeholder name in `veilforge-game/src/core/data.js`; casting name wins). Code: LR, void, Finisher. **Mismatch, Raf decides**: rarity LR in code vs SSR in tracker. Sprite to the approved concept; the rarity budget below follows the tracker rarity unless Raf rules otherwise. Yomi leads the Voidsworn army in the code. **LR in the code**: if Raf confirms LR, use the LR animation budget (layered aura, ult transformation, distinct ult silhouette).
- **Image**: `art/character-designs/concepts/v04-miya-veneficia/concept-sheet.png`
- **Review decision**: dusty rose-ash pink hair kept.
- **Keep**: long ash-pink hair in high twin tails tied with large black ribbon bows; small tilted deep-plum fascinator with a short black lace veil and gold buckle; deep-plum off-shoulder gown with gold filigree and a high thigh slit; black thigh-high heeled boots; ring of floating corked potion bottles orbiting her like a halo; goblet ring-sigil staff; potion belt; half-lidded sly smile.
- **Palette**: hair ash pink #C9A3B4, dress deep plum #3B1F3A, black #14101A, antique gold #B08A3E, hex glow green-gold #A8D84A / #E3C24F. No violet light.
- **Weapon**: goblet ring-sigil staff + potion bottles.
- **Idle**: hand on hip; the potion halo orbits slowly, one bottle bobs; she glances sideways with a sly smile; twin tails sway. **Attack**: plucks a bottle from the halo and tosses it in an arc; it bursts into a green-gold hex cloud, and the staff sigil flares. Finish with a mocking little toast of the staff.
- **Rarity extras (SSR)**: orbiting potion halo in idle, green-gold hex sigils, bubbles on the burst.
- **Lookalike warnings**: **Sumire Hai** (cool blue-grey braid, no hat) and **Kuroha** (black hair, black/plum coat): clear now. **Himari Rosa** (bright rose-pink twin braids): keep Miya's pink dusty and ashen. **Sachi** (sandy-pink bob) and **Gekka** (pale silver-pink, long straight): different shapes. Miya wears a small fascinator, **never a pointed witch hat**. **Seraphine** is a staff healer; Miya's staff has the goblet ring.

---

### 3. V05 Otoha Sagiri 音羽 狭霧. SR, void, attacker (Skirmisher, crit), window 3 SR rate-up
- **Code id**: `rin` (placeholder name in `veilforge-game/src/core/data.js`; casting name wins). Code: SSR, void, Skirmisher. **Mismatch, Raf decides**: rarity SSR in code vs SR in tracker. Sprite to the approved concept; the rarity budget below follows the tracker rarity unless Raf rules otherwise.
- **Image**: `art/character-designs/concepts/v05-otoha-sagiri/concept-sheet.png`
- **Story lock**: spiky platinum undercut (c02), twin daggers. Otoha **keeps her long charcoal leather coat** with the high collar (it is on the approved sheet).
- **Keep**: spiky platinum undercut with the shaved side visible; long charcoal leather coat, high collar; vermilion scarf with trailing ends; chest blade bandolier of throwing knives and a knife belt at the back; a dagger in each hand; loose throwing blades in the air; cool, androgynous-chic look, cropped top and bare midriff.
- **Palette**: hair platinum #D9D6CC, leather charcoal #2A2A30, scarf vermilion #C8442E, steel #C8C8D0.
- **Weapon**: twin daggers + throwing knives.
- **Idle**: spins one dagger on a finger and flips it; coat tails and scarf ends sway; the other hand rests near the bandolier. Knife-juggler feel. **Attack**: throws two knives underhand from the bandolier in quick succession, then dashes in with a crossing twin-dagger slash. Thin grey mist wisps trail the knives.
- **Rarity extras (SR)**: mist wisps, small steel glints.
- **Lookalike warnings**: **Shizuku Rei** (icy-blue undercut, white/blue armour): Otoha's undercut is platinum, her outfit charcoal with vermilion. **Yoru Shiro** (ash-blonde swept low tail, navy coat): keep Otoha's hair spiky and short with the shaved side showing. **Sora Ao** (silver-white hair): same rule. **Tamao Zarpa** (batch 01, twin daggers, calico cat): Tamao crouches and back-flips; Otoha stands tall in a long coat. **Ageha** (kunai): Ageha is black/gold with butterfly FX. Otoha is void, but her FX stay grey mist and steel, not violet clouds like Kuroha.

### 4. V07 Kozue Shiokaze 梢 潮風. SR, storm, attacker (Marksman), Launch B SR rate-up
- **Code id**: `toki` (placeholder name in `veilforge-game/src/core/data.js`; casting name wins). Code: SSR, water, Marksman. **Mismatch, Raf decides**: rarity SSR in code vs SR in tracker; element water in code vs storm in tracker. Sprite to the approved concept; the rarity budget below follows the tracker rarity unless Raf rules otherwise.
- **Image**: `art/character-designs/concepts/v07-kozue-shiokaze/concept-sheet.png`
- **Keep**: short, spiky bright-cyan high ponytail; brass scout goggles pushed up on her head; long orange scarf trailing behind; charcoal cropped jacket, shorts, thigh straps; brown lace-up boots; repeating crossbow held across the body; quiver of feather-fletched bolts; thigh knives; cheerful tomboy grin.
- **Palette**: hair bright cyan #3FC7D6, jacket charcoal #2E3138, scarf orange #F08A24, leather #5A4336.
- **Weapon**: repeating crossbow (+ thigh knives).
- **Idle**: crossbow cradled across the body, weight on one hip; scarf and ponytail flutter as if in a breeze; cheeky. **Attack**: shoulders the crossbow, fires two quick bolts in a short burst, then cranks the lever; small wind streaks follow the bolts.
- **Rarity extras (SR)**: wind-streak trails on bolts.
- **Lookalike warnings**: **Kairi** (dark-teal braid, tricorn, anchor), **Kaien/dren** (muted mint, teal coat, spear) and **Mio Aoba** (mint hair, leaf sword): Kozue's hair must stay **bright** cyan, short and spiky, with the orange scarf. **Ageha Sumizome** (02c) has near-black ink-teal hair in a long side ponytail: keep Kozue's ponytail short, high and bright. **Hazuki Tamaru** (02b) is also a ranged shooter but uses twin flintlocks and a tricorne. Bows in MOVES (Fuyuka crouched, Wakaba proud vertical draw): Kozue fires from the hip/shoulder with a crossbow, so no bow draw pose.

### 5. V08 Urara Shirobara 麗 白薔薇. SSR, tide, attacker (Duelist), window 4 SSR rate-up
- **Code id**: `sayo` (placeholder name in `veilforge-game/src/core/data.js`; casting name wins). Code: SSR, void, Duelist. **Mismatch, Raf decides**: element void in code vs tide in tracker. Sprite to the approved concept; the rarity budget below follows the tracker rarity unless Raf rules otherwise.
- **Image**: `art/character-designs/concepts/v08-urara-shirobara/concept-sheet.png`
- **Story lock**: sharp ink-black bob, rapier with a white-rose guard (c03). **Review note**: the white capelet falls to about the hip at the back; accepted as drawn.
- **Keep**: sharp ink-black bob with blunt ends and neat bangs; small tilted navy hat with a white rose; white-and-navy noble coat-dress with silver trim and filigree; white capelet; white gloves; navy knee-high heeled boots; white rose corsage; slim rapier with a white-rose guard; proud, cool stare.
- **Palette**: hair ink black #14141A, white coat #F2F1EE, navy #1F2A55, silver #C8CCD6, white rose #FFFFFF.
- **Weapon**: rapier.
- **Idle**: side-on, poised; rapier tip resting low, free hand at her chest; capelet stirs; proud ojou-sama. **Attack**: a precise fencing lunge, a quick riposte, then a finishing thrust that scatters white rose petals.
- **Rarity extras (SSR)**: white rose petal particles, silver glint on the blade, a short flourish of the hat/capelet in idle.
- **Lookalike warnings**: **Mizuki** (bright blue high ponytail, slim silver rapier with a coral guard): both are rapier duelists. Urara's guard is a white rose, her outfit white/navy, and her hair a black bob. Give Urara a formal upright stance, not Mizuki's deck-roll. **Renka Kuro** (long hime cut, magenta ombre): no longer a bob, so clear. **Sachi Usami** (02b, sandy-pink bob): same bob length, different colour and bunny headband. **Lord Shirobara** (story, navy-black robe, white rose): the family link is intentional; Urara is mostly white. No red, crimson or magenta anywhere on Urara.

### 6. V11 Koume Lealtad 小梅 + Spanish *lealtad* ("small plum", "loyalty"). R, bloom, tank (Bulwark), Launch A SR rate-up
- **Code id**: `kohana` (placeholder name in `veilforge-game/src/core/data.js`; casting name wins). Code: SSR, grass, Vanguard. **Mismatch, Raf decides**: rarity SSR in code vs R in tracker. Sprite to the approved concept; the rarity budget below follows the tracker rarity unless Raf rules otherwise.
- **Image**: `art/character-designs/concepts/v11-koume-lealtad/concept-sheet.png`
- **Review decision**: copper-brown hair **#9A553A**. Add a **plum-blossom outline** around the paw crest on the shield at sprite stage.
- **Keep**: big floppy drooping dog ears and fluffy tail; long loose wavy copper-brown hair with a plum-blossom hair pin; cream cropped tunic and short pleated skirt, rust leather harness; tall cream kite shield (pointed base, about half her height); steel-tipped spear held upright; warm fanged smile.
- **Palette**: hair copper-brown #9A553A, tunic/shield cream #E8D9BE, rust leather #7A3E2A, steel #B8BCC4. No green.
- **Weapon**: spear + kite shield.
- **Idle**: shield planted in front, spear upright, ears droop and twitch, tail wags slowly; earnest and loyal. **Attack**: steps in behind the shield and shoves with a shield bash, then thrusts the spear over the shield rim; a few plum petals puff on the hit.
- **Rarity extras (R)**: plain and simple, minimal trim, no glow.
- **Lookalike warnings**: **Hinata Ori** (G1: chestnut high ponytail, olive armour, sunflower tower shield) is the other shield tank. Koume's shield is a cream **kite** shield, her hair is loose copper-brown (not a ponytail), and she has dog ears; keep the kite's pointed base visible. **Kotone Kin** now has jet-black twin tails, bronze armour and a round buckler: no overlap left, but don't give Koume a round shield. **Inaho Dorada** (batch 01, blonde dog girl, green cloak, sword): Koume has no green and no sword. **Momiji** (V16, same batch, 02b): pointed wolf ears, bow, ash-brown hair. Avoid MOVES shield hooks: Hinata's planted wall that moves as one block, Kotone's danced buckler parry.

## Sub-batch 02b

### 7. V16 Momiji Aullido 紅葉 + Spanish *aullido* ("maple", "howl"). SR, bloom, attacker (Skirmisher), window 5 (event free)
- **Code id**: `kaede` (placeholder name in `veilforge-game/src/core/data.js`; casting name wins). Code: SSR, fire, Marksman. **Mismatch, Raf decides**: rarity SSR in code vs SR in tracker; element fire in code vs bloom in tracker. Sprite to the approved concept; the rarity budget below follows the tracker rarity unless Raf rules otherwise.
- **Image**: `art/character-designs/concepts/v16-momiji-aullido/concept-sheet.png`
- **Keep**: pointed wolf ears and big bushy tail curling up behind her; shaggy ash-brown hair with maple-orange tips; short hooded moss mantle with maple-leaf charms; cropped leather top, bare midriff, fur-trimmed shorts, knee boots; plain wooden recurve bow; quiver of maple-fletched arrows; short sword at the hip (make the hilt visible, since the tail hides it on the sheet); cheeky wink and fanged grin.
- **Palette**: hair ash brown #7A6657, maple tips #D9742B, moss leather #4F5D3A, rust #8C4A2F, cream fur #D8CBB5.
- **Weapon**: recurve bow (primary) + short sword at the hip.
- **Idle**: bow held loosely at her side, ears flick, tail swishes; she tilts her head with a mischievous grin. **Attack**: quick half-draw and two maple-fletched arrows in fast succession; on the second hit a few maple leaves scatter. Close-range option: a short-sword slash if the kit needs melee.
- **Rarity extras (SR)**: maple-leaf particles on hits.
- **Lookalike warnings**: **Wakaba Espina** (batch 01, pale-gold elf, glowing living-vine longbow): Momiji's bow is plain wood with no glow or vines, and her hair is ash brown. **Saeka de Colmillo** (batch 01, charcoal wolf, tan skin, claws): Momiji is a bow ranger with wolf ears and rust/moss leathers, not a brawler. **Koume** (02a): dog ears and shield. **Inaho** (blonde dog girl, green cloak): Momiji is moss with rust, not a forest-green cloak; ears are pointed wolf ears. Avoid the MOVES bow stances (Fuyuka's crouch, Wakaba's proud vertical full draw).

### 8. N10 Hisame de Invierno 氷雨 + Spanish *de invierno* ("icy rain", "of winter"). SSR+, tide, debuffer (freeze, Finisher), window 7 headliner (Frostfeast)
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n10-hisame-de-invierno/concept-sheet.png`
- **Keep**: tall icicle crown with sharp spikes; long frost-white hair with pale blue tips; long white fur mantle trailing on the ground; navy slit gown with silver snowflake filigree; long gloves, heeled boots; crystal frost lance held upright; icy, dignified cold stare.
- **Palette**: hair frost white #EEF3F8 → pale blue tips #BFD9EE, gown navy #1B2547, silver #C9CEDA, fur white #F5F5F2, ice glow #9FD8FF.
- **Weapon**: crystal frost lance.
- **Idle**: lance upright beside her, chin level, almost still; snow drifts down; the fur mantle and hair sway slowly; imperious. **Attack**: lowers the lance and thrusts; a line of ice spikes races along the ground to the target, and frost crystals bloom on impact.
- **Rarity extras (SSR+)**: snow particles and a faint ice aura in idle; **ult transformation**: the icicle crown flares and grows, a ring of giant icicles rises around her, and the field freezes over in a verdict of winter. Keep her on the ground (no rise-and-slam).
- **Lookalike warnings**: **Fuyuka** (white hair, pale blue-white gown, icy antlers, ice bow): Hisame's gown is **navy**, her crown is icicles (no antlers), and she holds a lance. **Ruri Caelestis** (silver-blue, sapphire robe, crystal staff): Ruri floats and casts stars. **Sora Ao** (silver-white, cobalt underlayer). **Shizuku Rei** (icy undercut, armour). Hisame's trailing white fur mantle plus navy gown is her read; keep the navy dark. **Raika** is storm: no lightning or cyan tips. No crescents (Nyxara).

### 9. N06 Kiyora Mochizuki 清良 望月. SSR, bloom, healer (Warden), window 7 SSR rate-up
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n06-kiyora-mochizuki/concept-sheet.png`
- **Review decision**: hair paler silvery seafoam #B8DDD2 (on the sheet after 3279fbd). **Pending tweak (Kasting): hair goes greyer, to #C2D6D1.** Sprite the hair at **#C2D6D1**. The moon mirror becomes her **ult halo**.
- **Keep**: very long straight grey-seafoam hair with a hime-cut fringe; crescent hair ornament and tie; white off-shoulder robe with detached sleeves and crescent tassels; silver-blue hakama with a side slit, white stockings; round silver moon mirror on her back; paper ofuda with moon glyphs; folding fan; serene smile.
- **Palette**: hair grey-seafoam #C2D6D1, shrine white #E9E6E8, silver-blue #9599AF, navy-silver obi #636984, moon-mirror silver #ABABB6. No red.
- **Weapon**: moon mirror + ofuda (+ fan).
- **Idle**: holds the fan near her face, sleeves and tassels sway; the mirror on her back glints softly; calm and graceful. **Attack**: flicks ofuda forward in a gentle arc, then turns so the mirror catches the light and sends a soft moonlit ring over allies (heal/purify).
- **Rarity extras (SSR)**: moon sparkles and floating charms; on the ult the mirror rises from her back and enlarges into a **full-moon halo** behind her head.
- **Lookalike warnings**: **Mio Aoba** (bright mint hair): Kiyora's hair is greyer #C2D6D1 and she wears robes, no sword. **Amane** (02a): sun vs moon, braid vs loose hair. **Kohaku** (orange fox, red/white): Kiyora has no red and no fox features. **Nyxara** owns crescent shapes: Kiyora's tassels and hair ornament have small crescents, so make her signature the **round mirror / full moon**, and keep ult and skill shapes circular, never crescent arcs. Keep the mirror round and readable at chibi size.

### 10. N05 Sachi Usami 幸 宇佐美. SSR, storm, debuffer (luck), window 8 headliner (Lantern Casino Night)
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n05-sachi-usami/concept-sheet.png`
- **Story lock**: bunny ears, dice, cards (c02). **Review decision**: the ears are a **headband** (she is human). Raf hasn't decided on real ears, so sprite the headband.
- **Keep**: tall black rabbit-ear headband with gold rims; short sandy-pink bob; black tailcoat with split tails over a crimson satin corset leotard; crimson bow tie; dice charms at the hip; dice cufflinks; spade and heart earrings; sheer tights, heels; fan of glowing gold cards; floating gold dice; teasing smile and wink.
- **Palette**: hair sandy pink #D8A9A0, tailcoat black #17151A, crimson satin #8C1F33, gold cards and trim #D4AF4A.
- **Weapon**: thrown gold cards (+ dice).
- **Idle**: one hand on hip, the other fanning glowing cards; the headband ears bounce slightly; a gold die tumbles in the air beside her; sly. **Attack**: throws the card fan in a spread, then snaps her fingers and a die lands showing a high roll; small storm sparks crackle on the cards.
- **Rarity extras (SSR)**: glowing card fan, floating dice, small storm sparks. No halo or heavy particles (stays below SSR+).
- **Lookalike warnings**: **Urara** (02a, black bob): Sachi's bob is sandy pink with bunny ears on top, and her palette is black/crimson/gold. **Himari Rosa** (rose-pink braids), **Miya** (ash-pink twin tails): different shapes. **Rin Campana** and **Gin** (cat ears): Sachi's ears are tall upright rabbit ears on a headband. **Tamao** (calico): no overlap. Sachi is the only bunny dealer.

### 11. N08 Hazuki Tamaru 葉月 玉丸. SR, tide, attacker (Marksman), window 8 SR rate-up
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n08-hazuki-tamaru/concept-sheet.png`
- **Keep**: black tricorne with gold trim and a white feather; short tousled sandy-blonde bob; cropped navy musketeer coat with gold buttons; open ruffled shirt; leather corset; short shorts with twin thigh holsters; over-knee buckled heeled boots; twin brass flintlock pistols with aqua tide runes; freckles; cocky wink.
- **Palette**: hair sandy blonde #C29F75, navy coat #232E47, leather corset #4F3323, tide glow #68BCBA, tricorne black #232123.
- **Weapon**: twin flintlock pistols.
- **Idle**: one pistol resting on her shoulder, the other hand on hip; she spins a pistol once per loop; confident. **Attack**: fires the right pistol, then the left, with aqua water-splash muzzle flashes; finishes with both pistols crossed and fired together.
- **Rarity extras (SR)**: aqua splash muzzle flashes.
- **Lookalike warnings**: **Shiden** (ash-blond, black coat, long rifle, yellow lightning) stays the only rifle user: Hazuki uses short pistols, navy not black, aqua not yellow. Avoid Shiden's kneeling-shot stance. **Kairi** (dark-teal braid, bandana, anchor): Hazuki has a sandy bob and a tricorne. **Kozue** (02a, crossbow, cyan ponytail, orange scarf). First gun-wielding woman in the cast; keep both pistols readable.

### 12. N01 Yaeko Kitō 八重子 鬼頭. SSR+, flame, tank/attacker (Vanguard), window 11 headliner (DLC Onikage Isles)
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n01-yaeko-kito/concept-sheet.png`
- **Keep**: two tall glossy red-lacquer oni horns; long ivory hair with a crimson under-layer; black-and-gold lamellar kimono-armour, off-shoulder, high slit; gold oni-mask pauldron; teal cords; red sake gourd at the hip; giant gold-studded black kanabō on her shoulder; lacquered platform sandals; haughty fanged grin.
- **Palette**: hair ivory #EDE6D6, crimson under-layer #9E1B2B, black lacquer #121014, gold #C9A24A, teal cords #2AA6A0, skin #F1D3BE.
- **Weapon**: kanabō (gold-studded club).
- **Idle**: club resting on her shoulder, weight on one hip; hair and crimson under-layer sway; a few orange-gold firework sparks pop lazily around her; haughty. **Attack**: swings the club off the shoulder in a heavy horizontal smash, then an overhead slam that bursts into orange-gold firework sparks.
- **Rarity extras (SSR+)**: firework-spark aura; **ult transformation** ("Oni Hanabi"): the oni-mask pauldron flares, a giant oni-mask apparition roars behind her, and the club slams down in a burst of fireworks. Grounded slam, no lift.
- **Lookalike warnings**: **Vorr** (blue-grey oni, white hair, chains, lightning): Yaeko has warm skin, black and gold, red horns, no chains or lightning. **Renka** (magenta ombre hime, twin blades): Yaeko's hair is ivory/crimson and her weapon a club. **Homura** (black armour, red flames): Yaeko is female and horned with ivory hair. **Hisame** and **Fuyuka** (white hair): Yaeko's hair has a crimson under-layer and horns. **Ryōka** (02c, dragon horns): Ryōka's horns are ivory-gold and swept back under a crown, and she has wings.

---

## Sub-batch 02c

### 13. N02 Ageha Sumizome 揚羽 墨染. SR, void, debuffer (Skirmisher), window 11 SR rate-up
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n02-ageha-sumizome/concept-sheet.png`
- **Review decision**: stays as drawn (hip-high side slits).
- **Keep**: long dark ink-teal side ponytail swept over one shoulder; gold swallowtail kanzashi; fitted high-neck black bodysuit with keyhole cut-out and high side slits; thigh-high stockings; sheer teal detached sleeves; big gold butterfly obi bow with two long tails at the back; twin black kunai with gold ring pommels; smoke-void butterflies; wink and smirk.
- **Palette**: hair ink teal #263C3D, lacquer-black suit #1F1E21, sheer teal sleeves #567C7F, gold obi #C9A04E, void butterflies #41314F, skin #EBCCBE.
- **Weapon**: twin kunai.
- **Idle**: kunai twirled on a finger near her lips; the obi tails and sheer sleeves drift; a butterfly circles her; flirty and slippery. **Attack**: throws one kunai, blinks behind the target in a puff of butterflies, and slashes with the second; smoke-void butterflies linger (Swallowtail Veil).
- **Rarity extras (SR)**: small void-butterfly FX only.
- **Lookalike warnings**: **Kozue** (02a, bright cyan, short high tail, orange scarf), **Kairi** (dark-teal braid, pirate), **Mio Aoba** (mint, green sword), **Seiran** (dark plum, black bodysuit + long coat, syringe lance): Ageha's hair is near-black teal, long, in a side ponytail; keep it dark. **Otoha** (02a, knives): Otoha is platinum with a charcoal coat and vermilion scarf. **Yaeko** shares the Onikage black/gold/teal palette but is a tall horned oni with a club.

### 14. N04 Gekka Sanguina 月華 + Latin *sanguina* ("moonflower", "blood"). LR (tracker; LR needs Raf's OK), void, attacker (Finisher), window 12 headliner
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n04-gekka-sanguina/concept-sheet.png` (Version A, primary). Alt: `art/character-designs/concepts/n04-gekka-sanguina/variant-b.png` (Version B cloak).
- **Review decision**: **Version A with real bat wings is primary.** Version B's scalloped fabric cloak is her alt outfit / idle cloak look, and **her ult turns the cloak into wings** (B → A).
- **Keep**: wide black bat wings with crimson lining spread behind her; long straight pale silver-pink hair with a red rose; black-and-bone-white corset gown with a high slit and ruffled tiers; lace choker, long gloves; tall blood-rose scythe with a long curved blade; full red moon halo; drifting rose petals; languid fanged smile.
- **Palette**: hair silver-pink #D8C6D0, black #0E0B10, bone white #E9E1D3, crimson #8E1226, skin #F3E6E0.
- **Weapon**: blood-rose scythe.
- **Idle**: scythe held upright; wings breathe open and closed slightly; petals drift; hair sways; the full red moon glows faintly behind her; languid. **Attack**: a wide scythe sweep that leaves a crimson arc of rose petals, then a downward reap; a swarm of small bats scatters (petals only, nothing gory).
- **Rarity extras (LR)**: layered aura, petal drift, red full-moon glow; **ult transformation**: she starts cloaked (Version B), the cloak bursts open into full bat wings (Version A), the wings spread to full span, the red full moon swells behind her, and she delivers one finishing scythe arc. Full moon only, **no crescents**.
- **Lookalike warnings**: **Shirase** (crimson/white, white front panel, odachi), **Renka** (magenta ombre), **Beniko**, **Tsubaki**: Gekka's gown is black and bone white, with crimson only as an accent. **Nyxara** (LR, crescent): Gekka's moon is a full circle. **Miya** (ash-pink twin tails). **Sumire** has a curved scythe-sword but is small, blue-grey and mournful. **Ryōka** (02c, dragon wings): Gekka's wings are black bat membrane with crimson lining. Wing ults in MOVES: Beniko's cape becomes flame phoenix wings, Himari grows rose-light wings; Gekka's wings are dark bat wings opening from a cloak. **Pale-haired cluster** (Hisame, Fuyuka, Sora): Gekka is silver-pink with wings and a scythe. If Raf does not approve LR, sprite her at SSR+ budget but keep the wing transformation.

### 15. N17 Mayumi Ceiba 檀 + Spanish *ceiba*. SSR+, bloom, attacker (Duelist, spellblade), reserve (DLC Thornwild headliner)
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n17-mayumi-ceiba/concept-sheet.png`
- **Review note**: the long front skirt panel may be shortened at sprite stage for a lighter duelist read (optional).
- **Keep**: long pointed dark-elf ears; very high ash-gold ponytail; dark skin; black-and-gold light armour with leaf-shaped gold guards, bare midriff; split skirt panels, thigh boots; gold leaf circlet and ear cuffs; twin curved leaf-rune blades held low and wide; green-gold blade runes; confident smirk.
- **Palette**: skin #6B4636, hair ash gold #C7B07A, black armour #151316, gold #C9A24A, bloom glow #9BD65A.
- **Weapon**: twin curved leaf-rune blades.
- **Idle**: blades held low and wide at her sides, weight on one leg; ponytail sways; green-gold leaves drift; poised smirk. **Attack**: spins into a crossing double slash, then a lunging thrust with both blades; leaf runes flare green-gold and leaves scatter.
- **Rarity extras (SSR+)**: leaf-particle signature effect, glowing blade runes; **ult transformation**: a spectral ceiba tree blooms behind her and its roots and leaves surge with her final twin-blade cross cut.
- **Lookalike warnings**: **Wakaba** (pale-gold elf, bow), **Ruri** (silver-blue elf), **Raika** (platinum/cyan elf), **Fuyuka** (white elf): Mayumi is the only dark-skinned elf, with a high ash-gold ponytail and twin blades. **Kotone** (jet-black twin tails, bronze, buckler). **Chikage** (02c, bronze skin, black braids, twin axes): keep Mayumi elegant black/gold. **Inaho** (blonde, sword).

### 16. N09 Chikage Hacha 千景 + Spanish *hacha* ("thousand views", "axe"). SSR, flame, attacker (Vanguard), reserve (DLC Thornwild / event)
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n09-chikage-hacha/concept-sheet.png`
- **Review decision**: stays as drawn (barefoot with sandal wraps and fur cuffs).
- **Keep**: bronze skin; high mane of black box braids with red feathers; horned beast-skull pauldron on one shoulder; ochre war paint and ember swirls on skin; forest-green chest wrap, bone necklace; fur skirt over leather shorts, green cloth wrap; bone clasps; twin bone-handled axes trailing flame; fierce grin, muscular amazon build.
- **Palette**: skin bronze #905332, braids black #1A1310, forest-green wrap #3E5A3A, bone and fur #DCB895, ember flame #F6883E, red feathers #98341D.
- **Weapon**: twin flaming axes.
- **Idle**: wide warrior stance, axes loose at her sides; braids and feathers sway; embers drift off the axe heads; fierce. **Attack**: alternating axe chops in a war-dance rhythm, a spinning double sweep, then a crossed-axe slam with a fire burst (Bloodroot Dance).
- **Rarity extras (SSR)**: ember trails on the axes, fire burst on the slam, small ember swirls glowing on her skin.
- **Lookalike warnings**: **Renka** and **Shirase** (black hair): Chikage has bronze skin, box braids with feathers, the skull pauldron and twin axes. **Saeka** (tan skin, charcoal wolf, claws): different weapon and build. **Hiiro** (fire mage, book), **Homura**, **Yaeko**: no armour plates, green/bone/ember palette. **Mayumi** (dark skin, ash-gold ponytail). Adds muscular build and bronze skin to the roster, so keep the build strong at chibi size.

### 17. N03 Ryōka Draconia 燎華 + Latin *draconia* ("bonfire flower", "dragon"). SSR+, flame, attacker (Vanguard), reserve (DLC Ember Throne headliner)
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n03-ryoka-draconia/concept-sheet.png`
- **Review decision**: wings **folded in idle, spread in her ult**.
- **Keep**: large crimson dragon wings with gold ribs (folded in idle); tall ruby crown between swept-back ivory-gold horns; long molten-gold hair with ember tips; red-gold scale bodice with sweetheart neckline and side cut-outs; gold pauldrons; long scarlet tasset skirt split high at the front; gold thigh greaves and heels; flame-trimmed cape; huge gold dragon-crest halberd with a flame blade; haughty amused smile.
- **Palette**: hair molten gold #F8AF52, ember tips and flame #EC8536, scarlet scale #A11E18, royal gold armour #C58D4C, skin #F6C3A3.
- **Weapon**: gold dragon-crest halberd.
- **Idle**: halberd planted upright, wings folded behind her; hair tips flicker like embers; cape stirs; regal. **Attack**: a sweeping halberd cut with a flame trail, then a forward thrust that breathes a gout of fire from the dragon-crest blade.
- **Rarity extras (SSR+)**: ember particle aura (Throneflame); **ult transformation** (Throneflame Decree): the folded wings **spread wide**, flames run along the wing edges, a dragon silhouette rears behind her, and she brings the halberd down in a decree of fire.
- **Lookalike warnings**: **Homura** (black/red armour, dragon arm, red sword): Ryōka is gold and scarlet with no black armour, has wings and a halberd. **Hiiro** (auburn updo, crimson coat, book). **Beniko** (long dark-red hair). **Yaeko** (red oni horns): Ryōka's horns are ivory-gold under a crown. **Gekka** (black bat wings): Ryōka's wings are crimson dragon wings. **Amane** (gold sun staff): unrelated palette overlap only. Beniko's ult turns her cape into phoenix wings, so Ryōka's ult must read as dragon wings spreading, not a cape.

### 18. N07 Tachikawa Mineko 立川 峰子. SSR, storm, support (buffer), reserve (DLC Earthborn / event "Summoned Again")
- **Code id**: none yet (not in `veilforge-game` data; new concept).
- **Image**: `art/character-designs/concepts/n07-tachikawa-mineko/concept-sheet.png` (Version A, base). Panels reference: `art/character-designs/concepts/n07-tachikawa-mineko/variant-b.png`.
- **Review decision**: **Version A's rectangular steel clipboard-shield** (big spring clip, sticky notes) **plus Version B's floating cyan holo status-screen panels**. The panels are part of her design, not only buff VFX.
- **Keep**: dark brown hair in a loose bun with a pencil; thin glasses; white blouse open at the collar; charcoal pencil skirt, sheer tights, low heels; big square enchanted steel pauldrons with cyan rune lines; lanyard ID badge glowing as a status screen; clipboard-shield on the forearm; laser-pointer wand; floating cyan status panels; dry stare.
- **Palette**: hair dark brown #3B2E2A, blouse white #F4F4F2, skirt charcoal #3A3A42, steel pauldrons #9AA3B2, UI glow cyan #5FD3E6.
- **Weapon**: clipboard-shield + laser-pointer wand.
- **Idle**: pushes her glasses up with the wand; the clipboard rests on her forearm; status panels flicker and scroll numbers; tired but sharp. **Attack**: points the laser wand and a cyan beam tags the target, then she slams the clipboard-shield forward; the status panels flash "BUFF" arrows over allies.
- **Rarity extras (SSR)**: floating cyan status panels, glowing badge, cyan wand tip; buff VFX as status windows popping up over allies.
- **Lookalike warnings**: only suit-wearing woman in the cast. **Itsuki** (story, slate hoodie): different. Brown hair is shared with **Tsubame** and **Koume**, but the bun, glasses and office armour are unique. Keep the clipboard **rectangular**, not a heater shield, and don't let it read as a tower shield (Hinata).

---

## VN portrait / overworld sprite only (story NPCs, not fighters)

These are story characters, not gacha units. No battle frames. Deliver VN bust portraits on transparent background, plus optionally a small overworld walk sprite (4 directions if easy). Suggested folder: `art/character-designs/story-portraits/<slug>/`.

### S01 Itsuki Hayase 樹 早瀬 (protagonist, the Binder; renamable)
- **Image**: `art/character-designs/concepts/s01-itsuki-hayase/concept-sheet.png`
- **Keep**: slightly oversized slate blue-grey convenience-store hoodie, hood down; white tee; indigo jeans; white sneakers; messy dark brown hair; tired eyes with eye bags; cracked phone with a glowing screen. The ch1 hoodie is unpatched; Akari's grey elbow patch comes in ch2+.
- **Palette**: hoodie slate #5C6B7A, tee white #EEEEEE, jeans indigo #2B3244, hair dark brown #3A2E2B, eye-bag violet-grey #8E8299, phone glow #9FD0FF.
- **Needs his 6 c01 VN expressions**, as separate portraits: **dead-eyed, panic, dizzy, smile, wretched, determined whisper** (sheet order: top row left to right, then bottom row). The "dizzy" face reads woozy; swirl eyes can be an overlay.
- **Lookalike warnings**: Toma Arata (orange jacket): no orange on Itsuki.

### S02 Headmaster Gensai Amakura
- **Image**: `art/character-designs/concepts/s02-gensai-amakura/concept-sheet.png`
- **Keep**: tall upright old man; long white beard; low white ponytail at the back (as drawn; Saga may ask to cut it); academy white-and-grey robes, charcoal stole with key emblems; tall cane with a seal-key head; scarred right hand on the cane; ring of old keys at the belt; small amber lantern charm; stern calculating eyes.
- **Palette**: academy white #EDEBE4, academy grey #8C8F96, charcoal #2F3138, beard #E6E4DE, lantern amber #F2B24A.
- Expressions: neutral/stern, plus a gentle one if easy.
- **Lookalike warnings**: Garan (stone monk, beads), Jin (young, straw hat, red coat). Name files `s02-amakura` (family name under review).

### S03 Lord Shirobara 白薔薇
- **Image**: `art/character-designs/concepts/s03-lord-shirobara/concept-sheet.png`
- **Review decision**: **navy-black robe #1F2A55 and white rose** (delivered; story synced in db7273d).
- **Keep**: short swept-back silver hair; clean-shaven; navy-black wide-sleeved layered outer robe with gold trim, white inner robe; folding fan with a white-rose crest; white-rose boutonnière; white-rose crest on the back; gold lantern tassel; pleasant smile, cold eyes. Fan can hide his mouth in close-ups.
- **Palette**: hair silver #C9CCD3, navy-black robe #1F2A55, white inner robe #F1EFEA, gold trim #C9A24A, white rose #FFFFFF.
- **Lookalike warnings**: Urara (daughter; shared white rose is intentional). Silver-haired cast: he is an older man with the fan as the read.

---

## Batch 02 checklist for review when sprites come back
- [ ] 02a: Amane (`asahi`), Miya (`yomi`), Otoha (`rin`), Kozue (`toki`), Urara (`sayo`), Koume (`kohana`; copper #9A553A, plum-blossom crest outline, kite shield)
- [ ] Spec: 4x4 sheet + frames, ~596x402 cells, 5th row casting x2 / ultimate x2, full body and whole weapon with 5% margin, big wind-up and follow-through
- [ ] 02b: Momiji (bow), Hisame (navy gown), Kiyora (hair #C2D6D1, mirror ult halo), Sachi (headband ears), Hazuki, Yaeko
- [ ] 02c: Ageha, Gekka (Version A wings; cloak-to-wings ult), Mayumi, Chikage, Ryōka (wings folded idle, spread ult), Mineko (clipboard + cyan panels)
- [ ] Story: Itsuki (6 expressions), Amakura, Shirobara: VN portraits / overworld only
- [ ] Adults, stylish fanservice, nothing explicit.
