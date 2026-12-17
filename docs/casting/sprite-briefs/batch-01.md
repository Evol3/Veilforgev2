# Sprite briefs, batch 01 (approved variety designs)

For Gamer (pixel sprites and sprite sheets). From Kasting, 17 Dec 2026. **Status: sprite requested.** Update 17 Dec 2026: Raf approved the Tamao, Raika and Saeka tweaks, so all 9 are cleared to sprite. Not sent as a message; this file is the handoff.

Scope: 9 approved variety designs. It has no roster or named-women characters, because Gamer is revamping those in `art/character-designs/cast-revamp/`. Please keep this batch visually apart from revamp batch 1 (Nyxara, Homura, Seraphine, Vorr, Mizuki, Shiden, Kohaku, Jin): the warnings for each character below list what to avoid.

## Shared spec
- Match the chibi gameplay style and sheet layout of Gamer's revamp sheets (`cast-revamp/<id>/sheet.png`, 4x4 grid: idle, walk, attack, hurt, defeat), plus `idle.gif` and `attack.gif`. Use the same cell size as the revamp sheets.
- Deliver per character: `design.png` (the reference, or redraw if the brief changes the design), `pixel.png`, `sheet.png`, frames, and the GIFs, in `art/character-designs/variety-sprites/<slug>/` (suggested).
- All characters are adult women. Keep the stylish fanservice of the designs (slits, midriffs, thigh boots), but nothing explicit and no added nudity.
- Palette hexes below are **approximate**, sampled from the shadowed concept art. Treat them as hue guides and lighten them for sprite readability.
- Readability at chibi size: hair colour + hair shape + weapon silhouette must stay distinct (see ../study/01-readability-and-appeal.md).

## Rarity animation budget
| Rarity | Idle | Attack | Extras |
|---|---|---|---|
| SR (blaze) | 2-4 frames, small secondary motion (hair, tail, scarf) | weapon trail in the character's colour | small hit spark |
| SSR (nova) | particles in the character's colour, glowing accents | trail + impact flash | signature prop moves in idle (book, bell) |
| SSR+ (eclipse) | aura or orbiting effects, floating sigils | big signature effect, screen-space flash | unique silhouette effect (constellations, chains) |

---

## 1. V01 Ruri Caelestis 瑠璃 + Latin *caelestis* ("lapis lazuli", "heavenly"). SSR+, tide, attacker (Finisher, AoE)
- **Design**: `art/character-designs/variety/mages.jpg`, panel 1. Pixel concept: `art/character-designs/pixel-sprites/variety/mage-silver-blue-elf.png`.
- **Keep**: long flowing silver-blue hair, pointed elf ears, deep sapphire robe with gold filigree and a high thigh slit, white fur stole, crystal staff with a star-sapphire head, floating constellation sigils.
- **Palette**: hair silver-blue #A9B4D6 (shadow #565B7F), robe deep sapphire #141A3A, gold #C9A24A, magic blue #4FA8FF, fur #E8E4DC.
- **Idle**: calm, floating slightly; hair drifts; sigils orbit slowly. **Attack**: raises the staff, stars gather, then a falling star-shower sweep.
- **Rarity extras (SSR+)**: constellation aura, star particles in idle, a big starfall on the skill.
- **Lookalike warnings**: **revamp Nyxara** is now lavender-purple with a violet crescent energy arc. Keep Ruri's magic blue and star-shaped sigils, and **no crescents or moon motifs**. Revamp Seraphine is lavender with a gold staff and a book: Ruri's staff is a crystal, and she holds no book. Raika de Ventisca (V14) is recoloured to electric cyan/yellow lightning, so don't make Ruri cyan.

## 2. V02 Hiiro Favilla 緋色 + Latin *favilla* ("scarlet", "glowing ember-ash"). SSR, flame, attacker (Marksman, burn)
- **Design**: `variety/mages.jpg`, panel 2. Pixel concept: `pixel-sprites/variety/mage-auburn-fire.png`.
- **Keep**: short-to-medium red-auburn hair in a loose updo with face-framing strands, crimson coat with a fur collar, corset, short skirt, thigh boots, floating **burning grimoire**, orbiting fire orbs.
- **Palette**: hair auburn-red #8A2A1C, coat crimson #5A1512 → #8E1F1A, fur #6B4A3A, fire orange #FF7A1A / gold #FFC24A.
- **Idle**: flips a page of the burning book; embers rise. **Attack**: flicks fire orbs at the target, then snaps the book shut for a burst.
- **Rarity extras (SSR)**: ember particles, glowing page runes, burn sparks on hit.
- **Lookalike warnings**: **revamp Homura** is black armour with red flames, so Hiiro wears a crimson coat and has **no black armour**. Revamp Seraphine is the purple book mage, so Hiiro's book burns orange-gold with no purple. Beniko Ran and Hotaru Ame have long red/auburn hair, so keep Hiiro's hair up and short.

## 3. V06 Tsubaki Catenata 椿 + Latin *catenata* ("camellia", "chained"). SSR+, void, debuffer/attacker (bleed)
- **Design**: `variety/assassins.jpg`, panel 2. Pixel concept: `pixel-sprites/variety/assassin-wine-red-ponytail.png`.
- **Keep**: long wine-red high ponytail, black-and-wine outfit with a high slit, curved knife on a **long chain**, second curved knife.
- **Palette**: hair wine red #5A1A28, outfit black #0B080A, wine panels #3A1420, chains antique gold #B08A3E, chain-blade steel #C8C8D0.
- **Idle**: spins the chained knife in a slow figure-eight; ponytail sways. **Attack**: whips the chain out in a wide arc, pulls back, then finishes with the second knife.
- **Rarity extras (SSR+)**: chain arcs trail dark-red light, camellia petals scatter on hits.
- **Lookalike warnings**: Shirase Kuren and Renka Kuro wear crimson slit dresses with **glowing red swords**. Tsubaki has no glowing sword: her signature is the chain, so make the chain big and readable in the sprite silhouette. Beniko Ran has long dark-red hair but wears gold/red armour.

## 4. V09 Tamao Zarpa 珠緒 + Spanish *zarpa* ("jewel cord", "paw swipe"). SR, flame, attacker (Skirmisher)
- **Design**: `variety/cat-and-dog-ladies.jpg`, panel 1. Pixel concept: `pixel-sprites/variety/cat-lady-cream.png`. **Tweak approved by casting and by Raf (17 Dec 2026)**.
- **Keep**: cat ears and a big fluffy tail, twin short blades, crop top, mini skirt, belts, thigh boots.
- **Tweak**: **calico** hair and ears: cream base with black patches and a small orange streak; one black ear, one cream. Outfit cream/black with small orange accents.
- **Palette**: cream #D9B9A0 → #E8D3BC, black patches #2A2222, orange streak #D9772E, outfit dark #322726 with cream.
- **Idle**: tail curls and flicks; she twirls one blade. **Attack**: quick double dash-slash, then a flip back.
- **Rarity extras (SR)**: small warm slash trails, a paw-print spark on hit.
- **Lookalike warnings**: **revamp Kohaku** is an orange fox in a red/white kimono-style outfit with big orange tails. Tamao must stay cream-and-black dominant (orange only as a streak), wear modern short gear rather than kimono, and have cat ears (pointed) rather than fox ears. Gin Nekomata (W16) is grey with an eyepatch.

## 5. V10 Rin Campana 鈴 + Spanish *campana* ("bell", "bell"). SSR, storm, support (Warden, buffs)
- **Design**: `variety/cat-and-dog-ladies.jpg`, panel 2. Pixel concept: `pixel-sprites/variety/cat-lady-black.png`.
- **Keep**: long black hair, black cat ears and tail, ornate dark dress with armour pieces and gold trim, tall **golden bell staff** with a ring frame.
- **Palette**: hair black #171318, dress near-black indigo #1E1A2C, gold #C9A24A, bell glow golden #FFD86B.
- **Idle**: the bell sways and gives a faint golden ring. **Attack**: strikes the ground or swings the staff; golden **sound rings** ripple outward to allies.
- **Rarity extras (SSR)**: golden sound-ring particles, bell glow pulse.
- **Lookalike warnings**: black hair is common (Kuroha, the witch Miya), so her signature is the **golden bell and sound rings**. Magic is golden, **never violet**. Outfit leans indigo, not purple.

## 6. V12 Inaho Dorada 稲穂 + Spanish *dorada* ("golden rice ears", "golden"). SR, flame, attacker (Vanguard)
- **Design**: `variety/cat-and-dog-ladies.jpg`, panel 4. Pixel concept: `pixel-sprites/variety/dog-lady-blonde.png`.
- **Keep**: long wavy golden-blonde hair, floppy-to-pointed dog ears and a fluffy tail, green embroidered cloak, leather corset and skirt, fur-trimmed boots, one-handed arming sword.
- **Palette**: hair golden blonde #C9A05A, cloak forest green #2F4A2E, leather #534138, fur #C3B5AE, steel #C8C8D0.
- **Idle**: tail wags, ears perk. **Attack**: eager forward charge and a wide sword swing.
- **Rarity extras (SR)**: warm gold-green slash trail.
- **Lookalike warnings**: Koume Lealtad (V11, same sheet) is being moved to rust/cream with a shield, so Inaho keeps the green cloak and sword. Wakaba Espina is blonde but an elf with a bow and no ears. Her sword is large but not a greatsword; keep it a one-hander.

## 7. V13 Wakaba Espina 若葉 + Spanish *espina* ("young leaves", "thorn"). SSR, bloom, attacker (Marksman)
- **Design**: `variety/elves-and-wolf-ladies.jpg`, panel 1. Pixel concept: `pixel-sprites/variety/elf-pale-gold-bow.png`.
- **Keep**: long straight pale-gold hair, long pointed elf ears, green-and-gold gown with a high slit, cream cape, **living vine longbow** glowing green.
- **Palette**: hair pale gold #D8BE8E → #AC8B74, gown forest green #2F3A22, gold trim #B8973F, nature glow #7BE05A / #B6FF6A.
- **Idle**: vines on the bow curl; leaves drift. **Attack**: draws and releases a glowing thorn arrow that splits into several.
- **Rarity extras (SSR)**: leaf and petal particles, green glow on the bowstring.
- **Lookalike warnings**: Hinata Ori (W02) is honey-blonde with a **braid** and olive armour, so Wakaba's hair stays long and loose, never braided. Fuyuka (ice archer) and Momiji (V16, reworked to ash-brown) are bow users; Wakaba's bow is a glowing living vine.

## 8. V14 Raika de Ventisca 雷華 + Spanish *de ventisca* ("thunder flower", "of the blizzard"). SR, storm, attacker (Duelist, spellblade)
- **Design**: `variety/elves-and-wolf-ladies.jpg`, panel 2. Pixel concept: `pixel-sprites/variety/elf-silver-ice.png`. **Tweak approved by casting and by Raf (17 Dec 2026)**.
- **Keep**: pointed elf ears, silver plate armour with a blue cape, thigh-high armoured boots, tall staff used like a spear.
- **Tweak**: hair becomes **platinum with electric-cyan tips**. Magic becomes **yellow-white lightning** with cyan edges, not ice-blue. Armour stays steel, cape deep blue.
- **Palette**: hair platinum #D8D6E0 with cyan tips #5FE0F0, armour steel #8C93A8, cape deep blue #1F2A55, lightning #FFF27A / #7FF0FF.
- **Idle**: small sparks jump along the staff. **Attack**: thrusts the staff like a spear, and lightning runs down the shaft into the target.
- **Rarity extras (SR)**: spark crackle on hit.
- **Lookalike warnings**: Ruri Caelestis (silver-blue, sapphire, ice-blue magic), Fuyuka (white ice elf archer) and Shizuku Rei (icy-blue undercut) all own pale hair + blue. Raika must read as **storm**: jagged lightning shapes, cyan tips, yellow-white bolts, never soft ice-blue swirls.

## 9. V15 Saeka de Colmillo 冴華 + Spanish *de colmillo* ("clear-cold flower", "of the fang"). SSR, tide, attacker (Vanguard, brawler)
- **Design**: `variety/elves-and-wolf-ladies.jpg`, panel 3. Pixel concept: `pixel-sprites/variety/wolf-lady-silver.png`. **Tweak approved by casting and by Raf (17 Dec 2026)**.
- **Keep**: wolf ears, big fluffy wolf tail, fur mantle, dark leather and steel armour with a bare midriff, **claw gauntlet**, aurora sky mood.
- **Tweak**: **tan skin**, **charcoal-black hair with one silver streak**, claw glow aurora teal.
- **Palette**: skin tan #C68A62, hair charcoal #2B2A33 with silver streak #B9BCC8, fur grey-white #8A8694, armour dark #24232E, claw glow aurora teal #3FE0C8 / violet-green #7A6BFF.
- **Idle**: tail swishes; she flexes the claws. **Attack**: lunging triple claw swipe with aurora trails.
- **Rarity extras (SSR)**: aurora ribbon particles, frost on claw hits.
- **Lookalike warnings**: Gin Nekomata (W16) is grey-haired with fur and cat ears, so Saeka's hair is charcoal with a streak and she is a **wolf** (larger, pointed ears, bushy tail). Fuyuka is a pale ice elf. Keep Saeka's skin tone tan so she stands out from the pale cast.

---

## Batch 01 checklist for review when sprites come back
- [ ] Silhouette readable at game size; hair, ears and weapon distinct.
- [ ] Tamao cream/black (not orange), Rin gold rings (not violet), Raika lightning (not ice), Saeka charcoal + tan.
- [ ] No crescent or moon props on Ruri; no black armour on Hiiro; Tsubaki's chain clearly visible.
- [ ] Adults, stylish fanservice, nothing explicit.
