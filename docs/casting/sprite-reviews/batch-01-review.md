# Sprite review: batch 01 and clash fixes G1–G6

From Kasting, 17 Dec 2026. Reviewed against `sprite-briefs/batch-01.md`, `concept-briefs/gamer-suggestions.md`, Gamer's `art/character-designs/cast-revamp/AUDIT.md`, the revamp art, the Atelier concepts in `art/character-designs/concepts/` (01a: Amane, Miya, Otoha, Kozue, Urara; 01b: Koume, Momiji, Yaeko, Hisame, Gekka) and Saga's scripts in `docs/story/` (c01–c07, plus the uncommitted c08 draft).

Deliveries reviewed:
- **Sprite batch 01**, commit `6214f91`: `art/character-designs/variety-sprites/<slug>/` (design.png, pixel.png, sheet.png, frames, GIFs).
- **Clash fixes G1–G6**, commit `14ac26c`: `art/character-designs/cast-revamp/`.

For each character I looked at the standalone pixel sprite, the full 4x4 sheet and enlarged idle and attack frames at native chibi size. Verdicts: **approved**, **approved with notes** (usable now; notes are optional polish or small clean-ups) and **needs fixes** (signature feature missing; re-review before "sprite done").

## Summary
| # | Character | Delivery | Verdict | Main point |
|---|---|---|---|---|
| V01 | Ruri Caelestis (SSR+) | batch 01 | approved with notes | Idle has no constellation aura; attack is a ground crystal burst, not a starfall |
| V02 | Hiiro Favilla (SSR) | batch 01 | approved | Burning grimoire and fire orbs read well; no black armour |
| V06 | Tsubaki Catenata (SSR+) | batch 01 | **needs fixes** | The chain is missing at chibi size; the attack is a red crescent slash like a sword arc |
| V09 | Tamao Zarpa (SR) | batch 01 | approved | Calico cream/black with orange streak, paw-print spark |
| V10 | Rin Campana (SSR) | batch 01 | approved with notes | Bell reads on the sheet; attack rings are yellow bursts, not round sound rings |
| V12 | Inaho Dorada (SR) | batch 01 | approved | Dog ears, green cloak, one-handed sword |
| V13 | Wakaba Espina (SSR) | batch 01 | approved with notes | Vine bow good; arrow doesn't split; almost no leaf particles |
| V14 | Raika de Ventisca (SR) | batch 01 | approved with notes | Lightning reads; cyan tips subtle at chibi size |
| V15 | Saeka de Colmillo (SSR) | batch 01 | approved | Tan skin, charcoal hair, silver streak, aurora-teal claws |
| G1 | Hinata Ori (R) | 14ac26c | approved with notes (fix delivered; new clash with Kotone resolved in §3) | Chestnut high ponytail, olive ribbon, sunflower tower shield |
| G2 | Renka Kuro (SSR+) | 14ac26c | approved with notes | Long hime cut and magenta wisps delivered; hair now matches Shirase's |
| G3 | Sumire Hai (R) | 14ac26c | approved with notes | No hat, braid delivered; hair reads taupe, not ash grey |
| G4 | Sora Ao (SR) | 14ac26c | approved | Cobalt underlayer visible |
| G5 | Akari (SR) | 14ac26c | approved | Dark curls and white-gold Mender robes match c01 |
| G6 | Hotaru Ame (SSR) | 14ac26c | approved | Auburn with gold flame tips |

Counts: batch 01 = 4 approved, 4 approved with notes, 1 needs fixes. G1–G6 = 3 approved, 3 approved with notes.

---

## 1. Sprite batch 01 (6214f91)

### V01 Ruri Caelestis 瑠璃 + Latin *caelestis*: SSR+, tide. **Approved with notes**
- **Features**: long flowing silver-blue hair, pointed elf ears, sapphire robe with gold filigree and a high slit, white fur stole, crystal star staff. All present in pixel.png and on the sheet.
- **Palette**: matches: silver-blue hair, deep sapphire robe, gold trim, blue magic. Star-shaped staff head and star sparkles; **no crescents or moons**. No book.
- **Weapon**: crystal star staff, correct.
- **Sprite size**: reads clearly; the star staff head is the silhouette hook.
- **Appeal**: strong and elegant, high slit, flowing hair. The most premium look in the batch.
- **Rarity extras (SSR+)**: partial. Idle has no orbiting constellation sigils or aura, and the attack is a ground burst of blue crystal shards rather than a falling star shower.
- **Lookalikes**: Shizuku Rei (short pale-blue bob, sword) is acceptable. Hisame (concept: frost-white, navy gown, icicle crown, frost lance) is close in navy/ice tones, but Ruri's elf ears, slit robe and star staff separate them. Nyxara is lavender with a crescent.
- **Notes (optional)**: add 2–3 small blue star sigils orbiting her in idle; in attack frames 2–3, add falling star streaks from above and star-shaped impacts (#4FA8FF, white cores) instead of only ground shards.

### V02 Hiiro Favilla 緋色 + Latin *favilla*: SSR, flame. **Approved**
- **Features**: short red-auburn updo with face-framing strands, crimson coat with fur collar, corset, short skirt, thigh boots, floating burning grimoire, orbiting fire orbs. All present.
- **Palette**: crimson coat, auburn hair, orange-gold fire. No black armour.
- **Weapon**: burning grimoire plus fire orbs, correct.
- **Sprite size**: reads well; book and orbs are clear.
- **Appeal**: teasing, stylish; good fanservice without being explicit.
- **Rarity extras (SSR)**: glowing orbs and embers in idle, big fire burst on attack. Met.
- **Lookalikes**: Hotaru (G6 auburn ponytail, mustard coat, flaming sword) and Beniko (long dark red, armour) differ by hair shape and weapon. Seraphine holds a book but is pale gold with a staff.

### V06 Tsubaki Catenata 椿 + Latin *catenata*: SSR+, void. **Needs fixes**
- **Features**: wine-red high ponytail, black-and-wine slit outfit, second curved knife: present. **Long chain: missing at chibi size.** In idle, walk and hurt frames only a few faint gold pixels show behind her hip; the knives read as two plain daggers. pixel.png and design.png show the chain only as thin decorative loops.
- **Palette**: matches (wine hair, black/wine outfit, antique gold).
- **Weapon**: wrong in effect. The attack frames (attack-2, attack-3) show a **solid red crescent slash**, which reads as a sword arc. The brief says "chain arcs trail dark-red light" and warns that Shirase Kuren and Renka Kuro own crimson dresses with glowing red blades.
- **Sprite size**: silhouette is a red-ponytail knife girl; the chain, her signature, is not readable.
- **Appeal**: strong; the design is very attractive. Keep it.
- **Rarity extras (SSR+)**: no chain-arc effect, no camellia petals.
- **Lookalikes**: without the chain she drifts toward the red-blade women (Shirase, Renka, Beniko).
- **Fixes (required)**:
  1. Draw the **antique gold chain #B08A3E** (highlight #D9B36A, shadow #6E5424) at least 2 px thick in chibi frames, running from her hand to the chained knife and hanging in a visible loop beside or behind her body, so it breaks the silhouette in idle and walk.
  2. Idle: animate the chained knife swinging in a slow figure-eight (chain loop changes shape across the 4 frames).
  3. Attack: replace the red crescent with a **wide chain arc**: linked gold segments along the arc, the chained knife at the arc's end, and a **dark-red light trail #6E1424 / #8E1E3A** behind the chain. Keep the second knife in the other hand for the finish.
  4. Add **camellia petals #8E1E3A with #C43A52 highlights** scattering on the impact frame.
  5. pixel.png: make the chain a held weapon with visible links, not thin decoration.

### V09 Tamao Zarpa 珠緒 + Spanish *zarpa*: SR, flame. **Approved**
- **Features**: cat ears (one black, one cream), big fluffy calico tail, twin short blades, crop top, mini skirt, thigh boots. Calico hair: cream with black patches and an orange streak.
- **Palette**: cream and black dominant, small orange; approved tweak delivered. Not Kohaku's orange.
- **Weapon**: twin daggers, correct.
- **Sprite size**: reads well; ears and tail distinct.
- **Appeal**: playful, sporty, stylish.
- **Rarity extras (SR)**: warm slash trails and a clear paw-print hit spark. Met.
- **Lookalikes**: Kohaku (orange fox, red/white) and Gin (grey, eyepatch, cleaver) are clearly separate.

### V10 Rin Campana 鈴 + Spanish *campana*: SSR, storm. **Approved with notes**
- **Features**: long black hair, black cat ears, white-tipped tail, dark indigo dress with gold trim, tall golden bell staff with ring frame. Present.
- **Palette**: indigo and gold; magic golden, no violet. Matches.
- **Weapon**: golden bell staff. The sheet shows the bell; Gamer's README says pixel.png shows the ring without the bell, but in the current pixel.png the bell is visible inside the ring.
- **Sprite size**: reads well; bell and ears are the hooks.
- **Appeal**: elegant, mysterious, attractive.
- **Rarity extras (SSR)**: partial. The attack effects are yellow ground bursts with a ring-like swirl, not clean **round golden sound rings** rippling outward.
- **Lookalikes**: black hair is shared with Renka, Shirase and Kuroha, but cat ears, indigo/gold and the bell staff separate her.
- **Notes (optional)**: in attack frames 2–3, draw 2–3 concentric golden circles (#FFD86B) expanding outward; add a faint ring pulse by the bell in idle.

### V12 Inaho Dorada 稲穂 + Spanish *dorada*: SR, flame. **Approved**
- **Features**: long wavy golden-blonde hair, dog ears, fluffy tail, green cloak, leather corset and skirt, fur-trim boots. Present.
- **Palette**: golden blonde, forest green, leather brown. Matches.
- **Weapon**: one-handed arming sword, correct (not a greatsword).
- **Sprite size**: reads well.
- **Appeal**: bright, sporty, attractive.
- **Rarity extras (SR)**: gold slash trail. Met.
- **Lookalikes**: Koume (concept: rust hair, kite shield, floppy ears) and Wakaba (elf, bow, no ears) are separate.

### V13 Wakaba Espina 若葉 + Spanish *espina*: SSR, bloom. **Approved with notes**
- **Features**: long straight pale-gold hair (no braid), long elf ears, green-and-gold gown with slit, cream cape, living vine longbow glowing green. Present.
- **Palette**: matches.
- **Weapon**: vine longbow, correct.
- **Sprite size**: reads well.
- **Appeal**: graceful, elegant, attractive.
- **Rarity extras (SSR)**: weak. The thorn arrow stays a single arrow and does not split into several; almost no leaf or petal particles in idle.
- **Lookalikes**: Hinata is now chestnut with a ponytail and tower shield, so the old honey-blonde clash is gone. Inaho is a dog girl with a sword.
- **Notes (optional)**: on attack-3, split the arrow into 3 smaller thorn shots fanning out; add a few drifting leaves (#7BE05A) in idle.

### V14 Raika de Ventisca 雷華 + Spanish *de ventisca*: SR, storm. **Approved with notes**
- **Features**: platinum hair with cyan tips, pointed elf ears, steel plate, deep navy cape, thigh-high armoured boots, tall staff used like a spear. Present.
- **Palette**: steel and navy; lightning yellow-white with cyan edges, not ice. Approved tweak delivered.
- **Weapon**: staff-spear, correct; thrust animation reads.
- **Sprite size**: reads as storm.
- **Appeal**: cool, confident, attractive.
- **Rarity extras (SR)**: spark crackle. Met.
- **Lookalikes**: Ruri (silver-blue, stars), Fuyuka (white, ice bow), Shizuku (pale-blue bob) are separated by the lightning.
- **Notes (optional)**: the cyan tips (#5FE0F0) are visible on the side locks but subtle; make them 1 px brighter/larger on the chibi so the approved tweak reads at game size.

### V15 Saeka de Colmillo 冴華 + Spanish *de colmillo*: SSR, tide. **Approved**
- **Features**: wolf ears, big fluffy tail, fur mantle, dark leather and steel with bare midriff, claw gauntlets. Tan skin, charcoal hair with a silver streak. Approved tweak delivered.
- **Palette**: matches; claws glow aurora teal with violet edges.
- **Weapon**: claw gauntlets, correct; triple swipe reads.
- **Sprite size**: reads well.
- **Appeal**: fierce, athletic, attractive.
- **Rarity extras (SSR)**: aurora ribbon trails. Met.
- **Lookalikes**: Gin (grey hair, cat ears, eyepatch, cleaver) is clearly separate.

---

## 2. Clash fixes G1–G6 (14ac26c)

### G1 Hinata Ori (W02, R, bloom tank). **Approved with notes**
- Delivered as suggested: chestnut high ponytail with an olive/green ribbon, olive-bronze armour, sword, tall bronze **tower shield with a sunflower**. Matches the c01 shield wall (tower shields). Appeal good.
- Separated from Amane (concept: honey-gold braid, temple whites) and Wakaba (pale gold, loose, bow).
- **Note**: the new look now clashes with Kotone Kin (brown high ponytail, bronze armour, shield). Hinata keeps her look; **Kotone changes** (see §3.1). No redraw needed on Hinata.

### G2 Renka Kuro (W11, SSR+, flame). **Approved with notes**
- Delivered: long black hime cut with magenta flame wisps at the tips, black dress, twin blades. Strong, glamorous appeal. No longer a black bob, so clear of Urara (concept: black bob, white/navy).
- **Note**: long black hair now matches Shirase Kuren. Minor; fix in §3.2.

### G3 Sumire Hai (W12, R, tide healer). **Approved with notes**
- Delivered: no witch hat, long braid, grey robes, violet flower hairpin, scythe. Clear of Nyxara (lavender) and Miya (concept: ash-pink twin tails, fascinator).
- **Note**: the hair reads taupe/warm grey. Sampled hair pixels are around #6C5454–#785454 with hue near 0° and ~25% saturation, i.e. brownish. Fix in §3.3.

### G4 Sora Ao (W15, SR, storm). **Approved**
- Short silver-white pixie cut with a clear cobalt-blue underlayer, white and gold sky-knight plate, gold wings, lance-sword. Distinct from Mizuki (blue ponytail), Fuyuka (white, gown, bow) and Ruri (long silver-blue, staff).

### G5 Akari (wynn, SR, bloom healer). **Approved**
- Dark brown curls, white and gold Mender robes, lantern staff. Matches c01 ("dark curls, gold-and-white Mender robes"). Clear of Seraphine and Amane (pale/honey gold). Warm, gentle appeal.

### G6 Hotaru Ame (W10, SSR, flame). **Approved**
- Auburn hair with gold flame tips in a high ponytail, mustard coat, crop top, jeans, flaming sword. Clear of Beniko (long scarlet, armour), Hiiro (short updo, crimson coat) and the black-haired group. Stylish modern appeal.

### Side note: Gin Nekomata (delivered in 6214f91)
Not part of this review's scope. Gamer's audit notes Gin's idle frames don't show the cleaver; worth fixing when her cat-ears question is settled.

---

## 3. New clashes reported by Gamer

### 3.1 Hinata Ori vs Kotone Kin (major): **Kotone changes**
**Seen**: Hinata (G1) has a chestnut high ponytail with an olive ribbon, olive-bronze armour, sword and sunflower tower shield. Kotone has a brown high ponytail, gold/bronze armour, a long spear and a round shield. At chibi size the hair colour, hair shape and metal palette are almost the same.

**Context**:
- Hinata: R, bloom tank. In story c01 and c04 as a drill-line shield-wall student; c01 locks "tower shields". c01 and c04 don't describe her hair, but the uncommitted c08 draft does: "Hinata Ori (cameo, W02: chestnut high ponytail, tower shield)". The chestnut ponytail is also the fix that cleared her from story-locked Amane (honey-gold braid) and from Wakaba.
- Kotone: SR, flame duelist. Not in any story script (c01–c08, bible, outline). Her brown ponytail comes from Gamer's revamp batch 4 and is not locked by anything.

**Decision**: **Hinata keeps her look; Kotone changes.** By rarity alone Kotone (SR) is senior, but Hinata has the stronger claim to the look: her chestnut ponytail and tower shield were set by an approved casting fix, the c01 shield wall and the c08 description, and moving her again would reopen the Amane clash or drop the story shield. Kotone has no story or approval lock, and her spear already gives room to change without touching her weapon.

**Kotone fix (hair colour + hair shape, plus a small palette accent)**:
1. **Hair colour**: jet black **#1E1A24** (highlight #3A3446, shadow #0E0C12). Black, not copper or rust, so she stays clear of Koume (concept: rust-red hair #A8452B, dog ears, kite shield) and of the red-haired swordswomen (Hotaru auburn, Beniko scarlet).
2. **Hair shape**: **high twin tails** tied with gold rings #C9A24A, instead of one high ponytail. This changes the silhouette too.
3. **Palette accent**: crimson ribbons or a short crimson waist sash **#A3222E** to tie into her flame element and break the all-bronze read.
4. **Keep**: gold/bronze armour, round shield, spear.
- Result: differs from Hinata in hair colour, hair shape, silhouette and weapon (spear + round shield vs sword + tower shield). Differs from the other black-haired women by twin tails, gold armour and spear (Renka long hime + twin blades, Shirase long + white streak + odachi, Rin cat ears + bell, Urara bob + rapier, Kuroha black coat + hook-sword).
- **Story impact**: none. Kotone is not in the scripts, and Hinata does not change.

### 3.2 Renka Kuro vs Shirase Kuren (minor): **both get small hair changes, neither changes shape drastically**
**Seen**: both have long black hair. Renka: long hime cut, magenta flame wisps, black dress, twin blades. Shirase: long black hair with a white streak, crimson/white dress, red odachi. Palette and weapons separate them, but the hair mass matches at chibi size. Both are SSR+, and Renka's hime cut was the fix that cleared her from story-locked Urara, so neither should lose its shape.

**Fixes**:
- **Renka**: keep the hime cut, but turn the lower half into a **magenta ombre**: from mid-length down, black blends to deep magenta **#8E1F5E**, tips **#D6338A** (highlight #F06BB0). Make the magenta flame wisps larger so the lower hair reads magenta, not black, at chibi size.
- **Shirase**: widen the white streak into a **broad white front panel** on her left side, from the crown to the shoulder, about a third of the visible hair: white **#F1EFF3**, shadow #C9C6D0. Add a thin crimson hair cord **#B11226** at the back.
- Result: Renka reads black-to-magenta, Shirase reads black-and-white. Hair colour now differs as well as palette and weapon.

### 3.3 Sumire Hai reads taupe (minor): **cooler blue-grey**
**Seen**: Sumire's "ash grey" braid reads slightly brown at sprite size (sampled ~#6C5454, warm hue).

**Fix (hair and cloth to cool blue-grey)**:
- Hair base **#8E97A8** (cool blue-grey), shadow **#5B6478**, highlight **#C3CBD9**. Keep saturation low (under ~12%) and blue above red in every hair tone.
- Robes: charcoal blue-grey **#3B3F4A**, steel **#6B7385**, pale blue trim **#A9C4DC**.
- Keep the violet flower hairpin and the violet scythe as accents; they are fine against cool grey.
- Her name 灰 (ash) then reads correctly at sprite size, and she stays clear of Miya (ash pink) and Nyxara (lavender).

---

## 4. Story impact (for Saga)
- **No story character's described look changes.** Hinata keeps her chestnut high ponytail and tower shield, which the c08 draft now describes, and the c01 tower shield.
- Kotone Kin changes (black twin tails), but she is not in c01–c08, the bible or the outline.
- Renka and Shirase hair colour tweaks and Sumire's grey correction do not touch any script.
- Akari (G5) already matches c01.

## 5. Actions for Gamer
1. **Tsubaki Catenata**: required fixes in §1 (chain readable, chain-arc attack, dark-red trail, camellia petals). Re-review before "sprite done".
2. **Kotone Kin**: black high twin tails with gold rings, crimson accent (§3.1).
3. **Renka / Shirase**: magenta ombre on Renka's lower hair; broad white front panel on Shirase (§3.2).
4. **Sumire**: cool blue-grey hair and robes (§3.3).
5. Optional polish: Ruri constellation idle and starfall, Rin round sound rings, Wakaba splitting arrow and leaves, Raika brighter cyan tips.

## Re-review — Gamer batch 7 (d0be86c, 4eb7a72, a35a551), 2026-12-17

- **Kotone Kin — approved.** Jet black twin tails, gold accents and crimson sash read clearly; the Hinata clash is resolved.
- **Renka Kuro — approved.** Magenta ombre lands; no longer reads as a red-haired twin of Tsubaki or Shirase.
- **Shirase Kuren — approved.** The white front panel and crimson cord split her from the red-robe group.
- **Sumire Hai — approved.** Blue-grey with charcoal and steel reads cool. Watch her next to Shizuku Rei in team comps, but the silhouettes differ (scythe versus blade).
- **Tsubaki Catenata — accepted for now.** The gold chain loop is readable in idle and walk, and attack-3 has a good crimson arc. Polish is deferred to a low-priority pass, not blocking:
  1. Attack-2: draw one continuous chain from the hand to the sickle instead of floating fragments.
  2. Thicken the chain links to 2px with a dark outline at chibi size.
  3. Boost petal opacity, or drop the petals entirely.
