# Veilforge move bible

Motion's design bible for how every playable character moves in battle: 44 characters (35 in art/character-designs/cast-revamp/ and 9 in art/character-designs/variety-sprites/). It is a design document only. No sheets yet. Frame size, frame counts, fps, file naming and manifests come from [SPEC.md](SPEC.md) (Gamer). This file does not set any of those.

Core rule: no two characters move alike. Each entry gives a stance silhouette, idle personality, weapon handling, 2-3 basic attack styles, choreography for every real skill, and ult staging (cut-in, charge, release, finisher). The table at the end checks stance, signature move and ult hook across all 44.

## Changelog: matched to veilforge-game (17 Dec 2026)
The first version of this file used the old prototype data (top-level src/game/data.ts and kits.ts), the story bible's Veil Art names and proposed names. This version checks every character against the live game in veilforge-game/ (src/core/data.js for ult names, element, role and rarity; src/core/kits.js for skills and their effects; src/core/weapons.js for signature weapon names). **42 of the 44 characters changed.** Each changed entry starts with a "Changed to match veilforge-game" note. Gin Nekomata and Sumire Hai are not in veilforge-game, so their names stay (proposed).

- **Every live skill is now listed.** R fighters have 1 skill, SR fighters 1, and SSR, UR and LR fighters 2 (Nyxara, an LR, has 3). Each skill line gives its target (one enemy, all enemies, random, or self/squad) and its effect.
- **Old kit strike names are now basics or skills.** Crescent Step is now Nyxara's first skill. Cinder Hook, Ink Prick, Chain Tap and Tide Feint are not in the live game, so they stay only as unnamed basic styles.
- **Old skill names that became ult names:** Ash Line (Shiden), Ribbon Theft (Kohaku), Rain Cut (Jin), Planet Bead (Garan), Kraken Wake (Kairi), Antler Shot (Fuyuka), Green Measure (Seiran), Steam Hammer (Tetsu), Academy Form (Aoi), Hawk Dive (Tsubame) and Mute Hook (Kuroha). Their old skill choreography moved to the ult where it fitted.
- **Story-bible ult names dropped:** Nine-Tail Encore, Share's Due, Form Zero, Quiet Gate, Split Current, Ink Mile and Lantern Till Morning. The live ult names replace them.
- **Elements and roles now use the live data** (fire, water, grass, storm, void; R to LR). Where the live element differs from the casting tracker, docs/casting/code-id-map.md marks it "Raf decides", so these may change again. Changes: Hotaru is storm, Shirase fire, Renka void, Mio water, Kotone storm, Yoru void, Suzume fire; Beniko, Suzume and Sora are Bulwarks, Emiri a Finisher, Himari a Warden, and so on, as each header says.
- **Variety designs map to live ids** through the table in ART-REQUESTS.md: Ruri = reika, Hiiro = kagari, Tsubaki = akemi, Tamao = mikan, Rin Campana = suzuha, Inaho = mugi, Wakaba = iori, Raika = tsurara, Saeka = ginka. All nine are on hold in the live game until they get battle sprites. The live code uses placeholder names (Reika, Kagari and so on); ART-REQUESTS says Kasting's names win, so the folder slugs stay.
- **Shizuku Rei's weapon** follows the current design art (an ice-crystal sword with water ribbons), not the older whip-sword.

## Changelog: Raf's answers (17 Dec 2026)
- **Raika and Ruri follow their live kits** (frost and silence Wardens). Their motion was checked for leftovers: Raika's static and lightning mentions are removed; Ruri had no star motifs left.
- **Gin Nekomata keeps the cleaver and Sumire Hai keeps the scythe**, not greatswords. The revamp designs win over ART-REQUESTS.
- **Elements follow Kasting's tracker, not the live data.** 12 characters switched: Shirase fire to void, Renka void to flame, Hotaru storm to flame, Mio water to bloom, Suzume fire to storm, Kotone storm to flame, Yoru void to storm, Tsubaki fire to void, Saeka storm to tide, Raika water to storm, Rin Campana water to storm, Tamao storm to flame. FX colours and element-flavoured beats were adjusted; live skill names and effects are kept. Headers now use the tracker element names (flame, tide, bloom, storm, void).
- **5th row:** noted the planned casting x2 and ult x2 poses, and added a one-line casting and ult-pose description to every character.

## Sources and naming
- **Live game data:** veilforge-game/src/core/data.js (name, title, rarity, element, role, ult name), veilforge-game/src/core/kits.js (skills with targets and effects, passives, ult effects) and veilforge-game/src/core/weapons.js (signature weapon names). The top-level src/ is the old prototype and is no longer used here.
- **42 of 44 characters are in the live data**: the 19 roster units, 14 of the named banner women, and the 9 variety designs (under placeholder ids, on hold). **Gin Nekomata and Sumire Hai are not in veilforge-game**, so their skill and ult names stay (proposed), with element and role from docs/casting/roster-tracker.md.
- Personality comes from docs/casting/review.md and docs/story/bible.md. Looks follow each character's current design.png and the cast-revamp AUDIT (batch 7).
- Names follow the current folders and data. The pending renames in docs/casting/review.md have not been applied here.
- Signature weapon names in the live game are flavour names (for example Tsubame's "Errand Spear"). Motion follows the weapon in the design art; mismatches are listed under judgement calls.

## Anchor and framing compatibility (Stagehand and SPEC.md)
- SPEC.md (v2) sets the moveset format: body cells 768x512 with the feet anchor at (320, 488), twice the cast-revamp size as ART-REQUESTS asks; VFX layers in 1280x768 cells with the same pivot; and half the per-slot scale Stagehand computed in art/presentation/framing/framing.json. Characters face right, and enemies are mirrored around the pivot. Each moveset also exports a game-sheet.png in the live game's 8x8 layout (SPEC section 8).
- **Airborne beats** (marked AIR) keep the feet drawn on the ground line; height goes in the manifest offsets, per SPEC 3.4.
- **Wide-reach weapons** (marked REACH), such as chains, the anchor and the odachi, put the part that leaves the body cell on a VFX layer, per SPEC 3.2.
- Dashes across the platform (marked DASH) are a stage translation done by the engine (the existing rush/hop). The sprite plays in place.
- **5th row (casting x2 and ultimate x2 poses):** SPEC.md v3 adds a 5th row to the exported game sheet: 4 columns x 5 rows of 596x402 cells, row 5 holding casting x2 and ultimate x2. SPEC.md is the source of truth for its layout, cell size and anchors. Note: Claude's message G7 (docs/messages/to-grok.md) asks Gamer to keep the 8x8 game sheet instead, so this export layout may still change. Each character entry ends with a one-line "Casting and ult poses" description for those stills.

## Forge FX sync notation (for Echo)
"fx-id @ beat (hits fN)": the beat is the character beat the effect starts on. fN are the hit frames from that effect's meta.json sync.hits in Evol3/Veilforge-Attacks (0-based), which is where Echo puts the SFX transients. **(gap)** means no Forge FX effect fits yet, and a new one is proposed, listed at the end.

Ult cut-in standard for every ult: a full-width diagonal band, a bust close-up of the character with a personal gesture (written per character), the ult name, and a 0.5-0.8 s hold. Then charge, release and finisher in battle view. charge-up (hits f6) plays under any charge unless a character-specific charge is listed.

---

## Roster (live ids as in veilforge-game)

### nyxara: Nyxara Mikazuki (LR, void, Finisher). Crescent-moon sword (live weapon: Moonfall)
- **Changed to match veilforge-game:** From the old prototype kits to veilforge-game/src/core/kits.js. Crescent Step is now her first skill (it marks), not a basic. Borrowed Moon is a new third skill. Veil Cross and Moonfall now hit all enemies.
- **Stance and idle:** tall and almost motionless. The crescent sword is held reversed along her right forearm, so the blade curls behind her like a second moon. Weight is on the back foot and the chin is level. The idle is the stillest in the cast: only the floor-length hair and the slit skirt drift, and she blinks slowly once per loop. She never fidgets.
- **Weapon handling:** reverse grip at rest, and it flips to a forward grip only at the moment of the cut. The blade never swings wide. It is drawn in short lunar arcs close to the body.
- **Basics:** (A) Crescent glide: one glide on the lead foot, the grip flips, one cut, and back to stillness. (B) Waning cut: a backhand reverse-grip slash without stepping, so the arc reads as a thin moon. (C) Eclipse thrust: the crescent tip hooks forward, and she pulls back through the target.
- **Skill 1: Crescent Step** (one enemy, marks): one glide on the lead foot, the grip flips, one cut, and back to stillness. A thin violet crescent stays on the target (the mark).
- **Skill 2: Veil Cross** (all enemies, chance to break guard; DASH): she sinks, then crosses the platform as a violet afterimage, and the cut lands on every enemy as an X of two lunar arcs. She ends behind the line with her back to it, and the cuts show one beat later as cracked guards.
- **Skill 3: Borrowed Moon** (self: power, haste, shield): she turns the crescent sword flat like a mirror and catches a shaft of borrowed moonlight in its curve. The light sinks into her, and a pale crescent shield closes round her.
- **Ult: Moonfall** (all enemies; marks, chance to stun, pierce). Cut-in: violet eye, the crescent hairpin catching light, and she says the enemy line's name without moving her lips. Charge (AIR): she leaves the ground straight up, with no crouch and no effort. She hangs at the apex as a silhouette against a rising dead moon, the sword held above her head as the moon's edge. Release: she falls as one giant crescent arc that sweeps across the whole enemy line. Finisher: she lands on one knee, the arc closes behind her like an eyelid, and she rises with her back to the enemy.
- **FX:** moonhunt-eclipse-charge @ charge (no hits; SFX swell), moonfall @ release (hits f3, f4, f5), void-rift @ Veil Cross exit (hits f2, f3), riptide-mark is Mizuki's, so the Crescent Step mark uses debuff-curse recoloured violet (no hits), critical-hit-flash @ Moonfall crit (hits f2), hit-spark @ Crescent Step contact (hits f1), charge-up @ Borrowed Moon (hits f6). Ambient: rift-mote in idle.
- **Casting and ult poses (5th row):** casting: she stands perfectly still, crescent sword reversed along her forearm, eyes half closed. Ult pose: she hangs in the air as a silhouette against a dead moon, sword raised as the moon's edge.

### kael: Homura Infernum (UR, flame, Vanguard). Flame greatsword in the right hand, dragon left arm (live weapon: Ember Arm)
- **Changed to match veilforge-game:** From the old prototype kits to veilforge-game. Cinder Hook, Throne Arc and Ember Throne are gone. New skills: Ember Fist (burns one) and Throne's Decree (all enemies, burns). Dragonwake stays the ult and now hits all enemies, burns and breaks guard. Heat stacks are gone.
- **Stance and idle:** wide showboat stance, chest out. The greatsword rests on his right shoulder, and the dragon arm hangs low with its claws flexing and smoking. The idle is loud: he rolls the shoulder, the sword bounces once on it, the ember cape snaps, and every second loop he grins and thumps his chest with the dragon fist.
- **Weapon handling:** the sword is mostly a prop for posing. The real weapon is the dragon arm. The sword swings only in big committed arcs.
- **Basics:** (A) Dragon-arm hook: a short step and a dragon-arm hook with an ember spray from the knuckles. (B) Shoulder drop: the sword falls straight off his shoulder in a heavy chop. (C) Royal backhand: a dragon-claw rake out wide, then he poses.
- **Skill 1: Ember Fist** (one enemy, burns): a short step and a dragon-fist punch, knuckles first, that bursts into embers on contact and leaves the target burning.
- **Skill 2: Throne's Decree** (all enemies, chance to burn): he plants his feet, points the dragon arm at the enemy line like a king giving an order, and sweeps it through a wide 270-degree lava arc from the floor over his head. The arc rolls across the whole line, and he ends with the sword planted like a throne he leans on.
- **Ult: Dragonwake** (all enemies; burns and breaks guard). Cut-in: a roaring close-up, the crown flaring and the dragon eye opening on his arm. Charge (AIR): the dragon arm's scales light ring by ring, and a pillar of flame lifts him. Release: he slams the dragon arm down into the ground, and a dragon-head eruption bursts under the whole enemy line and cracks their guards. Finisher: he stands up out of the fire, sword back on his shoulder, and points at the enemy.
- **FX:** buff-power-up @ charge (no hits), dragonwake @ release (hits f2, f4), fire-burst @ Ember Fist contact (hits f1), burn loop on burning enemies, guard-break loop after Dragonwake, heavy-impact-burst @ shoulder drop contact (hits f1). Ambient: ember-mote.
- **Casting and ult poses (5th row):** casting: greatsword on his shoulder, dragon fist thumping his chest, grinning. Ult pose: mid-slam, the dragon arm driving into the ground as fire erupts.

### seraphine: Seraphine Shion (UR, bloom, Warden). Giant golden quill-pen staff (live weapon: Margin Quill)
- **Changed to match veilforge-game:** From the old prototype kits to veilforge-game. Cross Out and Margin Note are gone. New skills: Mending Margin (heals and gives the squad regen) and Unwritten Line (silences one enemy). Unwritten End stays the ult and now weakens, heals and cleanses.
- **Stance and idle:** upright scholar. The quill staff is held vertical like a pen, nib down. A floating ledger page hovers at her left hand. In the idle she writes small notes in the air with the nib (glyphs fade), and adjusts her round glasses with one finger every second loop.
- **Weapon handling:** the nib is the business end. Every attack is a writing stroke (jab, underline, cross-out), and there are no sweeping club swings.
- **Basics:** (A) Ink prick: a short needle jab that barely marks the stone. (B) Underline: a horizontal stroke that leaves a green ink line under the target, which then snaps. (C) Full stop: three quick dotting taps and a final firm dot.
- **Skill 1: Mending Margin** (squad: heal and regen): she writes a small note in the margin of the floating page, tears the margin off and lets it drift over the squad, where it settles as soft green regen light.
- **Skill 2: Unwritten Line** (one enemy, silences; DASH): she steps through and draws one straight line through the target's words. The line seals shut, and the target's next shout comes out as nothing (silence).
- **Ult: Unwritten End** (all enemies, weakens; heals and cleanses the squad). Cut-in: her glasses glint, lips moving mid-citation. Charge: the ledger opens to full size, pages spiral around her, and she lifts the needle. Release: she writes the ending in the air in large calligraphy, the words drop onto the whole enemy line, and the blow lands as written, leaving them weakened. Finisher: she closes the book with one finger, ink-tipped petals fall over every ally (the heal and cleanse), and she bows slightly.
- **FX:** unwritten-end @ release (hits f3), ink-petal loop in idle and finisher, heal-sparkle @ Mending Margin and the ult heal (hits f3), debuff-curse @ Unwritten Line silence (no hits), hit-spark @ ink prick (hits f1), radiant-beam optional @ words landing (hits f2, f3, f4).
- **Casting and ult poses (5th row):** casting: quill staff held like a pen, writing a small glyph in the air, glasses glinting. Ult pose: brush mid-stroke on a giant calligraphy character in the air, ledger pages spiralling.

### vorr: Vorr (UR, storm, Bulwark). Iron chain flail with lightning (live weapon: Star Anchor)
- **Changed to match veilforge-game:** From the old prototype kits to veilforge-game. Bind the Name is gone. New skills: Anchor (squad guard and shield) and Chain Drag (stuns one enemy; he now pulls the target, not himself). Star Chain stays the ult and now stuns and chills all enemies.
- **Stance and idle:** huge and hunched forward. Broken chain is wrapped round both forearms, and the flail head rests on the ground beside his foot. The idle is slow, deep breathing (the chest rises over a long count) while lightning crawls along the links. Once per loop he looks down gently, as if checking for something small.
- **Weapon handling:** he never twirls the flail for show. The chain moves only with purpose: short snaps, planting it as an anchor, or dragging a caught enemy in.
- **Basics:** (A) Chain tap: one step, and a flat snap of the chain across (REACH). (B) Forearm hammer: a chain-wrapped forearm drops like a club. (C) Ground drag: he drags the flail head in an arc along the floor and sparks trail.
- **Skill 1: Anchor** (squad: guard and shield): he lifts the flail head and drives it into the ground in front of the squad like a ship's anchor. The chain spreads out along the floor in a ring round the allies and hardens into a guard.
- **Skill 2: Chain Drag** (one enemy, chance to stun; REACH): he throws the flail, it wraps the target, and he hauls the chain back hand over hand, dragging the enemy across the floor toward him. It ends dazed at his feet.
- **Ult: Star Chain** (all enemies; chance to stun, chills). Cut-in: the oni horns lit from below, storm in his eyes, saying nothing. Charge (AIR): he hurls the chain straight up into a storm cloud, it catches, and **the storm hauls him off the platform** by his own chain. Release: he comes down with the chain and the lightning together, like a falling link of sky, across the whole enemy line. Finisher: he kneels braced, links clatter round him, and the lightning settles into his arms while the enemies stay chilled.
- **FX:** star-chain @ release (hits f3, f4), lightning-strike @ the chain catching the cloud (hits f2, f4), heavy-impact-burst @ forearm hammer and Anchor plant (hits f1), hit-spark @ chain tap (hits f1), frozen loop recoloured storm-grey on chilled enemies. (gap) chain-wrap bind effect.
- **Casting and ult poses (5th row):** casting: flail head planted, chain round his forearms, head bowed. Ult pose: coming down from the storm cloud on his own chain, lightning around him.

### mira: Mizuki (SSR, tide, Duelist). Slim silver rapier with a coral guard (live weapon: Tidewright Rapier)
- **Changed to match veilforge-game:** From the old prototype kits to veilforge-game. Tide Feint, Black Lunge and Coral Waltz are gone. New skills: Low Tide (two hits) and Undertow (weakens). Third Tide stays the ult and is now 6 hits spread at random.
- **Stance and idle:** classical fencing line, side-on, rapier en garde, free hand raised behind her head, on the balls of her feet. The idle **rolls with a ship's deck**: a slow pitch of the upper body while the ankles stay planted, so the anchor holds. The blade tip makes small circles.
- **Weapon handling:** point work only, with no slashing arcs. Every hit is a thrust or a flick off the point, and she recovers to guard after each.
- **Basics:** (A) Tide feint: a half-step, a feint high, then a thrust low that leaves the riptide mark. (B) Balestra: a small hop forward, then a lunge. (C) Circle parry: the blade circles, binds and ripostes.
- **Skill 1: Low Tide** (one enemy, 2 hits): two low thrusts in a row, both below the guard, as the water round her ankles pulls back.
- **Skill 2: Undertow** (one enemy, weakens): a thrust that sinks into the target, then she draws the blade back low and slow, and the pull drags the target's strength out with it (weaken).
- **Ult: Third Tide** (6 hits spread at random). Cut-in: a rapier salute to her face, the guard touching her lips. Charge: water rises round her ankles and ghost wakes line up behind her. Release: six cuts in the space of one step, flicking from enemy to enemy at random, each from a different wake. Finisher: she lands on the back foot and turns away, and a wave breaks behind her over the enemy line.
- **FX:** third-tide @ release (hits f1, f2, f3; repeat for six hits), hit-spark @ basics and Low Tide (hits f1), debuff-curse @ Undertow (no hits). Ambient: rain fits her sunk-deck stages.
- **Casting and ult poses (5th row):** casting: rapier en garde, free hand raised, coat lifted by sea wind. Ult pose: mid-lunge with three ghost wakes behind her, wave breaking.

### rook: Shiden (SSR, storm, Marksman). Very long antique rifle with a bayonet (live weapon: Ash Repeater)
- **Changed to match veilforge-game:** Skill Ash Line changed from Ash Line (skill) to Deadeye and Spotter; the ult changed from Last Feather (proposed) to Ash Line, to match veilforge-game.
- **Stance and idle:** standing tall, the rifle held vertical at his side like a pilgrim's staff, the raven mantle closed like folded wings, scarf up. In the idle the mantle feathers ruffle in the wind, and he tips his head to read the sky.
- **Weapon handling:** a deliberate musketeer. Every shot is a measured shoulder, and his melee uses the bayonet and the stock, never a hip fire spray.
- **Basics:** (A) Standing shot: the rifle snaps to his shoulder, fires, and the recoil rocks the mantle. (B) Bayonet lunge: a short thrust with the rifle held low. (C) Stock sweep: a butt-stroke turn.
- **Skill 1: Deadeye** (one enemy, pierce): he drops to one knee and **the mantle spreads like wings** to steady him. There is a long, still aim hold, then one shot: a straight line of grey ash and lightning through the target's guard.
- **Skill 2: Spotter** (one enemy, marks): he whistles once and a black raven drops from above to circle the target. He fires a quick shot past it, and the raven's shadow stays on the target as a mark.
- **Ult: Ash Line** (all enemies, pierce). Cut-in: a yellow eye through the iron sights, the scarf pulled down. Charge: raven feathers whirl up and form a barrel-length corridor, and he holds his breath (everything holds). Release: one shot whose ash-and-lightning line runs straight through the whole enemy line, and the recoil slides him back a full step. Finisher: a single black feather lands on the hot barrel, and he lowers the rifle and looks away.
- **FX:** ash-line @ Deadeye shot and ult release (hits f2), riptide-mark is Mizuki's, so Spotter's mark uses debuff-curse (no hits), lightning-strike @ ult impact (hits f2, f4), critical-hit-flash @ ult (hits f2), hit-spark @ bayonet and stock (hits f1). (gap) muzzle flash and raven feather burst.
- **Casting and ult poses (5th row):** casting: rifle to his shoulder, mantle spread like wings, eye on the sights. Ult pose: the shot fired, recoil sliding him back, a feather falling.

### lunette: Kohaku (SSR, bloom, Skirmisher). Two red ribbon war fans with blade edges (live weapon: Nine Ribbons)
- **Changed to match veilforge-game:** Skill changed from Ribbon Theft to Ribbon Snare and Foxfire; ult changed from Nine-Tail Encore (bible) to Ribbon Theft, to match veilforge-game. The old heal beat is dropped (Ribbon Theft now weakens all enemies and powers her up).
- **Stance and idle:** hip cocked. One fan is open and hides her lower face, the other closed and resting on her shoulder, and the nine tails fan out behind her. In the idle **the tails sway one after another** like a wave, her bells jingle, and she winks over the fan.
- **Weapon handling:** a dancer. The fans open and close on the beat, the edges cut when open, and the ribbons trail every movement.
- **Basics:** (A) Fan flick: snap open, cut, snap shut. (B) Turning pair: a spin with both fans open in a double arc. (C) Tail feint: the tails sweep one way and the fan comes from the other side.
- **Skill 1: Ribbon Snare** (one enemy): ribbons lash out from the fans, loop round the target's arms and legs and pull tight. She tugs once, and the target stumbles.
- **Skill 2: Foxfire** (all enemies, poisons): she snaps both fans shut and flicks them open, and green-gold foxfire wisps roll off her nine tails and drift across the whole enemy line.
- **Ult: Ribbon Theft** (all enemies, weakens; she gains power). Cut-in: a wink, the fan just lowering. Charge: a short stage dance, with each tail lighting on its own count from one to nine. Release: nine ribbon strikes, one for each tail, that snatch glowing motes of strength from every enemy and reel them back to her. Finisher: she tucks the stolen motes into her sleeve, pats it, and takes a curtain-call bow, the fans closing in front of her like stage curtains.
- **FX:** ribbon-theft @ ult release snatch (hits f3), nature-thorn-bloom recoloured foxfire @ Foxfire (hits f2), buff-power-up @ her power gain (no hits), double-x-slash @ turning pair (hits f1, f2), hit-spark @ fan flick (hits f1). Ambient: ink-petal (petals) or festival-lantern-sparks on festival stages.
- **Casting and ult poses (5th row):** casting: one fan open over her smile, tails spread wide. Ult pose: mid-spin in the ribbon dance, stolen motes swirling into her sleeve.

### jin: Jin Kurogane (SSR, flame, Duelist). Two katanas, never sheathed (live weapon: Twin Rain)
- **Changed to match veilforge-game:** Skill changed from Rain Cut to Twin Cut and Rain Stance; ult changed from Gate in the Rain (proposed) to Rain Cut, to match veilforge-game. Rain Cut is one enemy with pierce.
- **Stance and idle:** both katanas hang point-down at his sides, loose in his grip. The kasa brim is low and the rain veil hides his eyes. Rain drips off both blade tips. The idle has no motion except the drips and a slow tilt of the hat brim. **The blades are never sheathed, so there is no iaido.**
- **Weapon handling:** "draws" from the resting point-down position: the blades rise from the hang to the cut in one motion, then drop back to the hang.
- **Basics:** (A) Rising pair: both blades come up from the hang in a V. (B) Alternating cuts: right, left, right while walking in. (C) Turning cut: a spin with the blades held out like a waterwheel.
- **Skill 1: Twin Cut** (one enemy, 2 hits): two draws from the hang. The second blade arrives before the first is seen: one smear frame shows both arcs, then he is back at the hang. The rain is cut in a line.
- **Skill 2: Rain Stance** (self: power and guard): he raises both blades into a crossed guard above his head, and the rain runs down the steel and off the kasa brim. He holds the stance for a beat while a faint red glow gathers (power and guard).
- **Ult: Rain Cut** (one enemy, pierce). Cut-in: eyes visible for once beneath the lifted veil. Charge: the rain freezes in mid-air across the stage. Release: he walks through the frozen drops toward the one target, cutting each one, and every cut drop becomes a red line on the target. Finisher: the rain starts again, he returns to the hang, and the target's guard splits a beat late.
- **FX:** rain-cut @ Twin Cut and ult release (hits f1, f2), sword-slash-arc @ basics (hits f2), double-x-slash @ rising pair (hits f1, f2), buff-power-up @ Rain Stance (no hits), fire-burst @ the ult's last cut (hits f1). Ambient: rain (stage loop) in his idle zone, plus (gap) frozen rain drops.
- **Casting and ult poses (5th row):** casting: both katanas hanging point-down, rain dripping off the kasa brim. Ult pose: walking through frozen rain, red cut lines trailing.

### halden: Garan (SSR, bloom, Warden). Stone fists and orbiting prayer beads (live weapon: Hundred-Year Beads)
- **Changed to match veilforge-game:** Skill changed from Planet Bead to Mend and Moss Skin (squad shield); ult changed from Walking Shrine (proposed) to Planet Bead, to match veilforge-game. Planet Bead now hits all enemies, chills them and shields the squad.
- **Stance and idle:** deep horse stance with palms pressed together, and the giant beads orbit him in a slow tilted ellipse. In the idle the green cracks glow as he breathes and the beads pass behind and in front of him (draw order changes per frame). He is the only character with an orbit system.
- **Weapon handling:** the beads move like planets. He directs them with open-palm gestures and hits with stone palms, never fists clenched in anger.
- **Basics:** (A) Palm strike: one step and a straight open palm, with stone dust. (B) Bead fling: a palm pushes one bead out of orbit into the target, and it boomerangs back into orbit. (C) Temple stomp: one foot lifts slowly and comes down in a ground shockwave.
- **Skill 1: Mend** (heal): he presses his palms together and one bead leaves orbit to hover over the wounded ally, glowing green until the wound closes, then returns.
- **Skill 2: Moss Skin** (squad shield): he stamps one foot, and moss spreads out from it across the ground under the squad and climbs their legs as a living shield.
- **Ult: Planet Bead** (all enemies, chills; squad shield). Cut-in: closed eyes, then the cracks across his face flare green. Charge: he sits into lotus and the beads widen into planetary rings around him (AIR: he floats a hand's width, by offsets). Release: the rings tighten, and every bead strikes in turn like a rosary being counted, each landing on the enemy line with a cold green shock that slows them. Finisher: he stands, bows, and the beads return to a calm orbit, leaving a faint shield over the squad.
- **FX:** planet-bead @ ult release (hits f3, f4), heal-sparkle @ Mend (hits f3), heavy-impact-burst @ temple stomp (hits f1), nature-thorn-bloom @ Moss Skin (hits f2), frozen loop recoloured green on chilled enemies, hit-spark @ palm (hits f1).
- **Casting and ult poses (5th row):** casting: palms together, beads orbiting in a tilted ring. Ult pose: floating in lotus, beads as planetary rings striking outward.

### brine: Kairi (SR, tide, Vanguard). Giant iron ship anchor on a chain (live weapon: Kraken Hook)
- **Changed to match veilforge-game:** Skill changed from Kraken Wake to Broadside (all enemies); ult changed from Share's Due (bible) to Kraken Wake, to match veilforge-game. Kraken Wake now hits all enemies and weakens them.
- **Stance and idle:** wide sea legs, hip cocked, the anchor over one shoulder and the chain wrapped round her fist. In the idle the kraken tattoo's tentacles shift across her skin, she rolls her neck, and she bounces the anchor's weight off her shoulder.
- **Weapon handling:** a pendulum. The anchor always swings on its chain like a weight on a rope and lands in drops, not slashes. **Her signature: dropping anchor.**
- **Basics:** (A) Drop anchor: the anchor swings up off her shoulder and comes straight down (REACH, heavy). (B) Pendulum: a low swing of the anchor on the chain through the target and back. (C) Chain backhand: a whip of loose chain.
- **Skill: Broadside** (all enemies; REACH): she plants her feet like on a deck, swings the anchor round her head twice like a broadside being loaded, and lets it fly in a wide horizontal arc that sweeps the whole enemy line.
- **Ult: Kraken Wake** (all enemies, chance to weaken). Cut-in: a crooked grin, the tattoo glowing teal across her chest and arm. Charge: an ink pool spreads under her feet and the kraken rises behind her with the anchor in its tentacles. Release: the kraken and Kairi bring the anchor down together, and the splash and ink wake roll across the whole enemy line, sapping their strength. Finisher: she plants a boot on the anchor, and the kraken sinks back into her tattoo.
- **FX:** heavy-impact-burst @ drop anchor and Broadside contact (hits f1), verdant-tide recoloured teal-ink @ Kraken Wake (hits f2, f3) or (gap) ink tentacle, debuff-curse @ weaken (no hits), third-tide is not used (it belongs to Mizuki). (gap) anchor splash.
- **Casting and ult poses (5th row):** casting: anchor on her shoulder, fist on hip, kraken tattoo glowing. Ult pose: the kraken rising from ink behind her, anchor raised.

### ylva: Fuyuka (SR, tide, Marksman). Living antler longbow, frost arrows (live weapon: Grown Bow)
- **Changed to match veilforge-game:** Skill changed from Antler Shot to Frost Arrow (chills, pierce); ult changed from Winter Remembers (proposed) to Antler Shot, to match veilforge-game. Antler Shot now hits all enemies and chills them.
- **Stance and idle:** **hunter's crouch**, low with one knee bent. The ice-antler crown leans forward like a stag's, and the bow is canted almost horizontal across her body. In the idle her breath fogs, frost sparkles drift, and she sniffs the air without blinking.
- **Weapon handling:** canted, fast draws from the crouch. The antler-shaped limbs double as a hooking weapon up close.
- **Basics:** (A) Canted snap shot from the crouch. (B) Antler hook: the bow limbs swing in like antlers and catch the target. (C) Kneeling point-blank: a full kneel and a slow draw.
- **Skill: Frost Arrow** (one enemy, chills, pierce): she rises to full height for the only time, frost crawls up the arrow as she draws, and the shaft finds the gap, shatters into frost and leaves the target chilled.
- **Ult: Antler Shot** (all enemies, chills). Cut-in: pale eyes, the antlers rimed in frost. Charge: a white stag spirit forms from her breath. Release: she looses one frost arrow that rides inside the stag's chest, and the stag charges through the whole enemy line, leaving frost on everyone it passes. Finisher: the stag breaks into snow, and she returns to the crouch.
- **FX:** spirit-arrow recoloured ice @ arrow flight (loop during flight), ice-shard-burst @ Frost Arrow impact (hits f2), frozen loop on chilled enemies, snowflake ambient in idle.
- **Casting and ult poses (5th row):** casting: low hunter's crouch, bow canted, breath fogging. Ult pose: the white stag spirit charging past her, arrow inside it.

### ivyne: Seiran (SR, void, Warden). Long syringe lance with a glowing green serum barrel (live weapon: Measured Glass)
- **Changed to match veilforge-game:** Skill Green Measure is now a heal that cleanses, not a cut; ult changed from The Last Dose (proposed) to Green Measure, to match veilforge-game. The ult hits all enemies, poisons them and heals the squad.
- **Stance and idle:** clinical. The lance is held vertical, the barrel at eye height, the beak mask pushed up on her head. In the idle she flicks the glass barrel with a fingernail to clear a bubble, checks the dose against the light, and taps a vial on her belt.
- **Weapon handling:** a medical instrument. Every attack is measured: precise stabs, one dose at a time.
- **Basics:** (A) Injection: a precise lunge and a stab, then she presses the plunger (a pulse of green). (B) Barrel sweep: the lance swings flat and green droplets spray. (C) Vial toss: she throws a glass vial underhand and it pops.
- **Skill: Green Measure** (heal, cleanse): she measures one dose with a click of the plunger ring, turns to the wounded ally and presses the lance tip gently to them. A pulse of green runs in, and any dark status flakes off them.
- **Ult: Green Measure** (all enemies, poisons; squad heal). Cut-in: **the beak mask snaps down over her face**, with green glass eyes. Charge: the barrel fills to bright green and bubbles. Release: she drives the lance into the ground, and the serum spreads as a green crack network under the whole enemy line, turning to poison mist. Finisher: a fine green spray drifts back over the squad (the heal), and she pulls the lance free, lifts the mask and looks at the empty barrel.
- **FX:** nature-thorn-bloom recoloured toxic green @ the ult crack network (hits f2), heal-sparkle @ skill heal and ult heal (hits f3), hit-spark @ injection (hits f1). (gap) glass-shatter vial pop.
- **Casting and ult poses (5th row):** casting: lance upright, checking the serum barrel against the light. Ult pose: beak mask down, lance driven into the ground, green cracks spreading.

### puck: Tetsu (SR, flame, Vanguard). Steam hammer that is also a wrench (live weapon: Doorstop)
- **Changed to match veilforge-game:** Skill changed from Steam Hammer to Steam Vent (all enemies, chance to burn); ult changed from Workshop Saint (proposed) to Steam Hammer, to match veilforge-game. Steam Hammer now hits all enemies and breaks guard.
- **Stance and idle:** he leans on the hammer, head down on the floor, both hands on the end of the handle, goggles up. In the idle he tightens a bolt on the hammer with a little wrench motion, a steam vent puffs, he wipes soot off his cheek, and he scowls.
- **Weapon handling:** steam-driven. Swings get a kick from the vent mid-arc, so there is a jolt of acceleration that no other hammer has. The wrench jaw hooks and twists.
- **Basics:** (A) Overhead with a mid-swing steam kick. (B) Wrench twist: the jaw grabs the target's guard and twists it. (C) Vent blast: he points the hammer and a steam jet shoves the target back.
- **Skill: Steam Vent** (all enemies, chance to burn): he opens every valve on the hammer at once and swings it low, and a wall of scalding steam rolls out across the whole enemy line.
- **Ult: Steam Hammer** (all enemies, breaks guard). Cut-in: goggles down, the pressure gauge needle hitting red. Charge: the hammer vents scream and he winds up a full body spin. Release: a steam-rocket spin, three revolutions, the last one smashing down in the middle of the enemy line, cracking every guard. Finisher: he props the hammer, opens a valve, and the steam cloud clears to show him giving a thumbs-up, grudgingly.
- **FX:** heavy-impact-burst @ overhead and ult slam (hits f1), fire-burst @ Steam Vent (hits f1), burn loop on burning enemies, guard-break loop after the ult, buff-power-up @ ult charge. (gap) steam burst and vent puff.
- **Casting and ult poses (5th row):** casting: leaning on the hammer, goggles down, steam venting. Ult pose: mid spin with the steam-rocket hammer, vents screaming.

### aoi: Aoi Ren (R, flame, Duelist). Katana with a red academy tassel (live weapon: Academy Steel)
- **Changed to match veilforge-game:** Skill changed from Academy Form to First Form (2 hits); ult changed from Form Zero (bible) to Academy Form, to match veilforge-game.
- **Stance and idle:** textbook chudan-no-kamae: perfectly square, two-handed, the tip aimed at the enemy's throat. The idle is the giveaway: **a tiny nervous re-grip every loop, then he snaps back to a perfect form.** The tassel swings.
- **Weapon handling:** academy-precise. Every cut is a named kendo target, made from the textbook stance and returned to it.
- **Basics:** (A) Men: a straight overhead cut with a step. (B) Kote: a small fast wrist cut. (C) Do: a passing torso cut, ending in a formal zanshin pause.
- **Skill: First Form** (one enemy, 2 hits): the first kata performed in full, two cuts with every position held for a beat, as if being graded. It ends with a crisp return to kamae.
- **Ult: Academy Form** (one enemy). Cut-in: his eyes widen with fear, then focus. Charge: he breathes in, and for the first time **he lets the stance break.** His shoulders drop and the grip loosens. Release: one wild, un-textbook upward cut with flame trailing the tassel. Finisher: his hands shake, then he bows formally to the target.
- **FX:** sword-slash-arc @ basics and First Form (hits f2), heavy-crescent-slash recoloured red-flame @ Academy Form (hits f2), fire-burst @ Academy Form contact (hits f1), hit-spark @ kote (hits f1).
- **Casting and ult poses (5th row):** casting: perfect chudan stance, tassel still. Ult pose: the stance broken, one wild upward cut with flame on the tassel.

### pell: Tsubame (R, storm, Skirmisher). Two curved wing-shaped boomerang blades, hawk Kaze (live weapon: Errand Spear, see judgement calls)
- **Changed to match veilforge-game:** Skill changed from Hawk Dive to Talon; ult changed from Errand of the Wind (proposed) to Hawk Dive, to match veilforge-game. Hawk Dive marks the target.
- **Stance and idle:** light on her toes, **arms out like wings** with a blade in each hand, and the scarf streaming. In the idle the hawk Kaze lands on her forearm, she glances at it, and it takes off again.
- **Weapon handling:** thrown. The blades leave her hands in arcs and come back, and she catches them without looking.
- **Basics:** (A) Single boomerang: a throw that curves and returns (REACH). (B) Wing spin: a spin with both blades held out. (C) Kaze strike: she points and the hawk pecks the target.
- **Skill: Talon** (one enemy): she flicks one blade low so it skims the ground, and Kaze drops onto the target's guard with its talons at the same moment.
- **Ult: Hawk Dive** (one enemy, marks). Cut-in: Kaze's eye and hers in one panel. Charge: she sprints in a tight circle and the wind lifts her scarf into a spiral. Release: both blades and the hawk circle the target in three crossing loops, and Kaze stoops from off-screen above it. Finisher: she catches the blades and the hawk lands on her head, leaving its mark on the target.
- **FX:** spirit-arrow @ boomerang flight (loop), double-x-slash @ wing spin (hits f1, f2), lightning-strike @ Hawk Dive impact (hits f2, f4), debuff-curse @ mark (no hits). (gap) wind boomerang trail.
- **Casting and ult poses (5th row):** casting: arms out like wings, Kaze on her forearm. Ult pose: Kaze stooping, both blades circling.

### sable: Kuroha (UR, void, Finisher). Large black hook-sword, no chain (live weapon: Mute Hook)
- **Changed to match veilforge-game:** Skill changed from Mute Hook to Drink the Sound (silences one) and Hush (all enemies, weakens); ult changed from Quiet Gate (bible) to Mute Hook, to match veilforge-game. The ult hits all enemies and silences and weakens them.
- **Stance and idle:** drooping and loose, head tilted, the hook-sword hanging hooked over one shoulder. The idle **sways to a lullaby rhythm**, slow and side to side. The stitched eye stays shut, and the torn cape barely moves.
- **Weapon handling:** the hook catches and pulls. Every attack hooks a limb or a guard and drags it. **There is never a chain, and the hook doesn't fly.**
- **Basics:** (A) Hook pull: a reach in, the hook catches, and she yanks the target off balance. (B) Silent draw: a slow cut whose smear frame shows no trail at all. (C) Shoulder drop: the sword rolls off her shoulder into a hooked chop.
- **Skill 1: Drink the Sound** (one enemy, silences): sound rings visibly collapse inward toward the hook, the cut lands in a frame with no FX at all, then the impact shows one beat late, and the target is left silent.
- **Skill 2: Hush** (all enemies, chance to weaken): she raises one finger, and a wave of silence rolls out from her across the enemy line. Every enemy's shoulders sag (weaken).
- **Ult: Mute Hook** (all enemies; silences and weakens). Cut-in: **a finger to her lips, "hush"**, the open eye half-closed. Charge: the stage desaturates to grey, and every other effect and particle freezes. Release: one long hook sweep through the silence that catches the whole enemy line. Finisher: colour and sound return all at once, and she has already turned away.
- **FX:** mute-hook @ Drink the Sound and ult release (hits f3), void-rift @ ult release (hits f2, f3), debuff-curse @ Hush (no hits), critical-hit-flash @ ult (hits f2). Echo: Drink the Sound and the ult charge need a sound dropout, not an SFX hit.
- **Casting and ult poses (5th row):** casting: hook-sword over her shoulder, finger to her lips. Ult pose: mid hook sweep in a grey, silent world.

### dren: Kaien (SSR, tide, Vanguard). Chain-needle harpoon spear (live weapon: Split Chain)
- **Changed to match veilforge-game:** Skill changed from Chain Needle to Chain Pin (stuns one) and Split Current (all enemies, chance to chill); ult changed from Split Current (bible) to Green Chain, to match veilforge-game.
- **Stance and idle:** sideways and cool. The harpoon is held reversed along his back, with a few loops of chain in the free hand. In the idle he coils and uncoils the chain round his wrist, and touches the academy mark on his neck once.
- **Weapon handling:** **he sews**. The needle goes through and the chain stitches, and **the target stays where he left it** (the opposite of Vorr, who pulls himself in).
- **Basics:** (A) Needle thrust: a short stab with the harpoon. (B) Throw and yank: the needle flies, catches and is yanked back (REACH). (C) Chain lash: a sideways whip of chain.
- **Skill 1: Chain Pin** (one enemy, chance to stun): the needle goes through the guard and into the floor behind the target, and the chain pins them in place with a taut line (stun).
- **Skill 2: Split Current** (all enemies, chance to chill): he drives the harpoon into the ground, and the current splits round him in two streams that run out across the enemy line and chill it.
- **Ult: Green Chain** (all enemies; chance to stun, breaks guard). Cut-in: the academy mark glowing on his neck, "Stay." Charge: green-lit chain uncoils from his arm and rises. Release: he stitches the enemy line in a zigzag with the needle going back and forth (four passes), and the green chain snaps taut across everyone. Finisher: he pulls the thread tight and the stitches close with a water snap, cracking their guards.
- **FX:** hit-spark @ needle thrust (hits f1), guard-break loop after Chain Pin and the ult, ice-shard-burst recoloured sea-green @ Split Current and Green Chain close (hits f2). (gap) chain stitch line.
- **Casting and ult poses (5th row):** casting: harpoon reversed along his back, chain coiled on his wrist. Ult pose: pulling the green chain taut across the enemy line.

### toma: Toma Arata (R, storm, Skirmisher). Compass knife and a glowing map page (live weapon: Compass Knife)
- **Changed to match veilforge-game:** Skill changed from Margin Run to Ink the Edge (breaks guard); ult changed from Ink Mile (bible) to Mapped Step, to match veilforge-game. Mapped Step chills and breaks guard.
- **Stance and idle:** **always reading**. The map page is held up in his left hand, the compass knife loose in his right, and his feet keep shuffling as if he is about to run. In the idle he turns the map, the compass needle spins, and he squints, then grins.
- **Weapon handling:** the map shows where to go and the knife marks the spot. The attacks are dash-bys that trace lines.
- **Basics:** (A) Dash-by: a running cut past the target. (B) Paper cut: a slap with the glowing page edge. (C) Compass flick: he throws the knife a short way and catches it on the bounce.
- **Skill: Ink the Edge** (one enemy, breaks guard; DASH): he draws a line across the map with the knife tip, and the same line appears along the target's guard. He runs along it through the opening, and the guard cracks.
- **Ult: Mapped Step** (one enemy; chills and breaks guard). Cut-in: the map held up in front of his face, eyes over the top. Charge: **the map unfolds and unfolds until it is the size of the stage**, and a route draws itself. Release: he sprints the route, a full mile in one second, through the target. Finisher: he stamps an X on the spot with the knife, and the X explodes, cracking the guard and leaving the target slowed.
- **FX:** lightning-strike @ X explosion (hits f2, f4), hit-spark @ dash-by (hits f1), guard-break loop after Ink the Edge and the ult, ink-petal accent on the map unfold. (gap) ink line trail.
- **Casting and ult poses (5th row):** casting: map held up, compass knife ready, mid-step. Ult pose: sprinting along the drawn route, X glowing ahead.

### wynn: Akari (SR, bloom, Warden). Tall staff with a big paper lantern (live weapon: Chapel Lantern)
- **Changed to match veilforge-game:** Skill changed from Mend Lamp to Mend the Gate (heal); ult changed from Lantern Till Morning (bible) to Living Cut, to match veilforge-game. Living Cut hits all enemies, heals and cleanses the squad.
- **Stance and idle:** the lantern staff is planted, her other hand on her hip, and she is clearly about to scold someone. In the idle she taps her foot, trims the lantern wick, and the lantern light pulses warmly.
- **Weapon handling:** the lantern is always held up and out of harm's way. Attacks use the staff butt, and the lantern swings safely behind.
- **Basics:** (A) Bonk: a quick staff-butt tap to the head. (B) Hot flash: she opens the lantern shutter and a burst of hot light comes out. (C) Staff jab: two short jabs.
- **Skill: Mend the Gate** (heal): she raises the lantern high, and warm light spreads and closes small tears in the wounded ally.
- **Ult: Living Cut** (all enemies; squad heal and cleanse). Cut-in: a brisk look ("Did you eat?"), lantern raised. Charge: many small lanterns rise from her one by one. Release: she swings the lantern staff in one clean cut across the enemy line, and the light spills out of the lantern like a sunrise over the party (heal and cleanse). Finisher: she lowers the staff, hand back on hip.
- **FX:** holy-pillar @ Mend the Gate (hits f2), heal-sparkle @ heals (hits f3), radiant-beam @ ult sunrise (hits f2, f3, f4), sword-slash-arc @ Living Cut (hits f2), festival-lantern-sparks as the rising lanterns, hit-spark @ bonk (hits f1).
- **Casting and ult poses (5th row):** casting: lantern raised, other hand on hip, stern look. Ult pose: lantern swung in a clean cut, small lanterns rising like sunrise.

---

## Named banner women (cast-revamp folders; live ids in each header)
Skill and ult names come from veilforge-game, except Gin Nekomata and Sumire Hai, who are not in the live game and keep (proposed) names.

### beniko-ran: Beniko Ran (SSR, flame, Bulwark; live id beniko). Wavy flamberge (live weapon: Forge Heart)
- **Changed to match veilforge-game:** Skill changed from Royal Pyre (proposed) to Hammered Guard (squad guard and shield) and Sparks Fly (burns one); ult Crimson Phoenix Ascension now matches veilforge-game. Role changed from Vanguard to Bulwark.
- **Stance and idle:** a **queen's guard pose**: the flamberge is planted point-down in front of her with both hands stacked on the pommel, and the long red cape billows. In the idle she lifts her chin, the cape rolls, and the wavy blade shimmers with heat.
- **Weapon handling:** ceremonial and heavy. She draws the blade out of its planted position, and the wavy edge rips (saws) rather than slices.
- **Basics:** (A) Rip cut: a pull-through draw cut, the wavy edge leaving a sawtooth flame trail. (B) Cape spin: a full turn with the cape wrapping round, ending in a horizontal cut. (C) Pommel strike: a short drive with the pommel, and she replants the sword.
- **Skill 1: Hammered Guard** (squad: guard and shield): she flips the flamberge and hammers its pommel down onto the planted blade like a smith at an anvil. Each strike sends a ring of forge light out over the squad (guard and shield).
- **Skill 2: Sparks Fly** (one enemy, burns): a pull-through draw cut, and the sawtooth edge throws a spray of forge sparks that set the target burning.
- **Ult: Crimson Phoenix Ascension** (all enemies, burns). Cut-in: the tiara gleams and she looks down past her nose. Charge (AIR): **the cape bursts into phoenix wings** and lifts her slightly. Release: one rising diagonal cut, and the phoenix flies up and sweeps across the whole enemy line, setting it burning. Finisher: feathers of flame drift down as she replants the sword in the guard pose.
- **FX:** crimson-phoenix-ascension @ release (hits f2, f4), fire-burst @ Sparks Fly (hits f1), heavy-impact-burst @ Hammered Guard strikes (hits f1), burn loop on burning enemies, sword-slash-arc recoloured crimson @ rip cut (hits f2), buff-power-up @ charge.
- **Casting and ult poses (5th row):** casting: flamberge planted, hands on the pommel, cape spread. Ult pose: cape blazing into phoenix wings, rising cut.

### emiri-hisui: Emiri Hisui (SSR, bloom, Finisher; live id emiri). Giant glowing jade crystal greatsword (live weapon: Hisui Greatsword)
- **Changed to match veilforge-game:** Skill changed from Jade Splinter (proposed) to Jade Edge (breaks guard) and Green Surge (all enemies, drains); ult Jade Tempest Cleave now matches veilforge-game. Role changed from Duelist to Finisher.
- **Stance and idle:** casual and cocky. The greatsword lies flat across her shoulders behind her neck with both wrists draped over it, and her twin braids swing. In the idle she shifts her weight from hip to hip, bounces the sword once, and the jade glow pulses.
- **Weapon handling:** **a greatsword used like a fencing blade**. She is fast and precise, and the crystal **splinters into shards** that follow each cut and reform.
- **Basics:** (A) Shoulder roll: the sword rolls off her shoulders straight into a forward cut. (B) Crystal flick: a quick wrist flick, and three jade shards fly off the edge. (C) Pivot cleave: a half-spin on one foot.
- **Skill 1: Jade Edge** (one enemy, chance to break guard): she taps the blade on the floor, it splits into a fan of floating crystal shards, she fences with the shard-blade (three thrusts), and it reassembles, cracking the target's guard.
- **Skill 2: Green Surge** (all enemies, drains): she swings the greatsword low and a green tide of jade light surges across the enemy line, pulling their strength back into her blade.
- **Ult: Jade Tempest Cleave** (all enemies, poisons, pierce). Cut-in: an orange braid whips across a green-lit grin. Charge: the shards orbit her in a tight tornado. Release: one huge cleave with the tornado wrapped round the blade, and the jade storm sweeps the whole enemy line, leaving poison. Finisher: the sword is back across her shoulders, and she shrugs.
- **FX:** jade-tempest-cleave @ release (hits f1, f3), nature-thorn-bloom @ Jade Edge (hits f2), verdant-tide recoloured jade @ Green Surge (hits f2, f3), guard-break loop after Jade Edge, heavy-crescent-slash recoloured jade @ pivot cleave (hits f2).
- **Casting and ult poses (5th row):** casting: greatsword across her shoulders, cocky grin. Ult pose: the jade tornado wrapped round one huge cleave.

### hinata-ori: Hinata Ori (R, bloom, Bulwark; live id hinata). Sunflower tower shield and short sword (live weapon: Orchard Steel)
- **Changed to match veilforge-game:** Skill changed from Sunward Wall (proposed) to Orchard Wall (squad guard and shield); ult changed from Field of Noon (proposed) to Autumn Stand (one enemy, breaks guard), to match veilforge-game.
- **Stance and idle:** **a fortress**. The tower shield is planted fully in front of her body and she peeks over the top rim, the short sword resting on the rim. In the idle her ponytail swings over the shield edge, she peeks left and right, and the sunflower crest gleams.
- **Weapon handling:** the shield never leaves the ground for long. The sword pokes out from behind it, and she moves the whole wall forward.
- **Basics:** (A) Shield shove: a step and a shield push. (B) Rim poke: a short sword thrust over the rim. (C) Shield slam: she lifts the shield and slams the edge down.
- **Skill: Orchard Wall** (squad: guard and shield): she turns the shield's crest toward the sky, and the sunflower opens in light over the party (guard and shield).
- **Ult: Autumn Stand** (one enemy, breaks guard). Cut-in: she grins over the shield rim. Charge: she drives the shield into the ground and autumn leaves swirl up round her. Release: she charges behind the shield and rams the one target with the full tower, cracking its guard. Finisher: she pulls the shield back up and peeks over it again.
- **FX:** heavy-impact-burst @ shield slam and ult ram (hits f1), holy-pillar recoloured sun-gold @ Orchard Wall (hits f2), guard-break loop after the ult, ink-petal recoloured autumn leaves @ ult charge. (gap) shield bash flash.
- **Casting and ult poses (5th row):** casting: peeking over the tower shield rim. Ult pose: charging behind the shield in a ram.

### hotaru-ame: Hotaru Ame (SSR, flame, Vanguard; live id hotaru). Glowing amber greatsword (live weapon: Lantern Cleaver)
- **Changed to match veilforge-game:** Skill changed from Ember Drift (proposed) to Static Coat (self power and shield) and Amber Swing (all enemies, chance to stun); ult Firefly Rain now matches veilforge-game. Element changed from flame to storm, role from Finisher to Vanguard. **Raf, 17 Dec:** element changed from storm (live data) to flame (Kasting tracker). Static and electric beats restyled as embers and fire; live skill names and effects kept (Amber Swing and Firefly Rain can still stun).
- **Stance and idle:** **the greatsword is dragged behind her**, low, the tip resting on the ground. She stands slouched and cool in jeans and coat, one hand in a pocket. In the idle she shifts the tip on the stone and sparks come off it, and her ponytail's flame tips flicker.
- **Weapon handling:** drag, then a heave. Every attack starts from the trailing tip scraping forward, so sparks lead every swing.
- **Basics:** (A) Drag lift: the sword scrapes forward and up in a rising cut. (B) Over-the-top: a full overhead arc from behind. (C) Spark kick: she kicks the trailing blade up, and the spark shower hits.
- **Skill 1: Static Coat** (self: power and shield): she drags the blade tip up along her own side, and the sparks cling to her coat as a glowing shell of embers (power and shield).
- **Skill 2: Amber Swing** (all enemies, chance to stun): she scrapes a full circle on the ground with the tip, and the line of sparks rises into burning fireflies that sweep the whole enemy line and burst on them.
- **Ult: Firefly Rain** (all enemies; chance to stun, breaks guard). Cut-in: amber eyes under the flaming ponytail. Charge: thousands of fireflies rise off the blade into the sky. Release: they come down as rain over the whole enemy line, and she cuts once through the falling light. Finisher: the blade back to dragging, hand in pocket again.
- **FX:** firefly-rain @ release (hits f3), fire-burst @ Amber Swing and firefly bursts (hits f1), buff-power-up @ Static Coat (no hits), guard-break loop after the ult, ember-mote ambient in idle.
- **Casting and ult poses (5th row):** casting: greatsword dragging behind, hand in pocket, embers drifting. Ult pose: cutting through falling firefly light.

### kotone-kin: Kotone Kin (SR, flame, Duelist; live id kotone). Golden broadsword and round gold buckler (live weapon: Gold Leaf)
- **Changed to match veilforge-game:** Skill changed from Koto Chord (proposed) to Leaf Cutter (2 hits); ult changed from Thirteen Strings (proposed) to Sunlit Arc (all enemies, marks), to match veilforge-game. Element changed from flame to storm. Look note: batch 7 gave her jet-black hair in high twin tails with gold rings and a crimson sash. **Raf, 17 Dec:** element changed from storm (live data) to flame (Kasting tracker). Sunlight beats kept gold but warmed to flame-gold with embers.
- **Stance and idle:** **musical rhythm**. The buckler is held forward at chest height, the sword up and back like a hand about to pluck a string, and she bounces on a 4-count. In the idle she taps the buckler with the flat of the sword, and it chimes in rhythm.
- **Weapon handling:** the buckler is active: it parries, rings and is thrown. The sword attacks on the beat. (This is what separates her from Hinata's immovable wall.)
- **Basics:** (A) Parry-riposte: the buckler rings a parry, then a sword cut follows. (B) Strum: three quick cuts like a strummed chord. (C) Buckler punch: she punches with the round buckler.
- **Skill: Leaf Cutter** (one enemy, 2 hits): two quick cuts like snipping a leaf, the second flicked off the buckler edge.
- **Ult: Sunlit Arc** (all enemies, marks). Cut-in: a gold ring in her twin tails catches the light and her eyes close as if listening. Charge: flame-gold light and embers gather along the broadsword's edge. Release: one wide flame-gold arc of light that sweeps the whole enemy line, leaving every enemy marked in gold. Finisher: the buckler is thrown and spins back into her hand on the final glint.
- **FX:** sword-slash-arc recoloured flame-gold @ Leaf Cutter and Sunlit Arc (hits f2), ember-mote @ Sunlit Arc charge, hit-spark @ parry (hits f1), debuff-curse recoloured gold @ marks (no hits), critical-hit-flash @ ult finisher (hits f2).
- **Casting and ult poses (5th row):** casting: buckler forward, sword raised like a hand about to pluck, twin tails swinging. Ult pose: mid-swing of the wide flame-gold arc.

### mao-enka: Mao Enka (SSR, void, Skirmisher; live id mao). Huge serrated chainsaw-tooth cleaver (live weapon: Loud Pink)
- **Changed to match veilforge-game:** Skill changed from Feedback Shred (proposed) to Cheap Shot (2 hits, chance to silence) and Turn It Up (self haste and power); ult Enka Ranbu now matches veilforge-game. The ult is 6 hits spread at random and can silence.
- **Stance and idle:** **a rocker on stage**. The cleaver is held across her body like a guitar, one foot up on an invisible monitor speaker. In the idle she headbangs on the beat, the teeth rev for one frame, and she sticks out her tongue.
- **Weapon handling:** rev and rip. The teeth spin up before every big hit, and swings are guitar-style windmills.
- **Basics:** (A) Windmill: a full overhead circle and down. (B) Rev rip: she holds the teeth against the target, and they spin and grind. (C) Stage kick: a boot to the target, then she swings the cleaver back to the guitar position.
- **Skill 1: Cheap Shot** (one enemy, 2 hits, chance to silence): a boot to the shin, then a revving rip with the teeth that drowns out the target's voice (silence).
- **Skill 2: Turn It Up** (self: haste and power): she revs the cleaver like a guitar cranked to full volume, headbangs twice, and the teeth blur (haste and power).
- **Ult: Enka Ranbu** (6 hits spread at random, chance to silence). Cut-in: a mid-headbang shot, magenta hair flying, the cleaver overhead. Charge: stage lights in magenta come down round her. Release: a wild dance of six cuts, spinning like a guitar solo, each landing on a random enemy. Finisher: she slides on her knees with the cleaver held up like a guitar to the crowd.
- **FX:** enka-ranbu @ release (hits f1, f2, f3), double-x-slash recoloured magenta @ Cheap Shot (hits f1, f2), heavy-impact-burst @ windmill (hits f1), buff-power-up @ Turn It Up (no hits). Note: the element is void in veilforge-game too, and the design has flame decals, so the FX are magenta, not orange.
- **Casting and ult poses (5th row):** casting: cleaver held like a guitar, mid-headbang. Ult pose: knee slide with the cleaver raised to the crowd.

### mio-aoba: Mio Aoba (SSR, bloom, Duelist; live id mio). Teal leaf-shaped greatsword (live weapon: Lakebed Sword)
- **Changed to match veilforge-game:** Skill changed from Leafwind Glide (proposed) to Riptide Feint (2 hits) and Deep Breath (drains); ult Verdant Tide Breaker now matches veilforge-game. Element changed from bloom to water, role from Skirmisher to Duelist. **Raf, 17 Dec:** element changed from water (live data) to bloom (Kasting tracker). Water beats restyled as leaves and wind; live skill names and effects kept (Verdant Tide Breaker still chills and weakens).
- **Stance and idle:** **a crouched spring**. The leaf greatsword is held reversed along her back like a folded leaf, and she squats low and ready. In the idle leaves drift past her, her mint hair lifts in the breeze, and she rocks on her heels.
- **Weapon handling:** **she rides her own blade like a leaf on the wind**, flipping over it and surfing on it. It is the only greatsword in the cast that she stands on.
- **Basics:** (A) Leaf flip: she vaults over her planted sword and cuts on the way down (AIR, short). (B) Back draw: the sword whips off her back in a reverse arc. (C) Spin hop: two small hops, cutting each time.
- **Skill 1: Riptide Feint** (one enemy, 2 hits; DASH): she throws the sword flat, jumps onto it and surfs it past the target on a gust of leaves, cutting once on the way through and once on the way back, then hops off and catches it.
- **Skill 2: Deep Breath** (one enemy, drains): she stops, draws in a long breath like a diver, and drives the leaf blade in slowly. Leaves swirl away from the target as its strength drains into her.
- **Ult: Verdant Tide Breaker** (all enemies; chills and weakens). Cut-in: mint hair blown back with leaves crossing the frame. Charge: a wave of leaves and green light rises behind her. Release: she surfs the wave down onto the enemy line on her blade, then breaks it with a cut that scatters leaves over everyone. Finisher: she lands crouched with the sword back on her back.
- **FX:** verdant-tide @ release (hits f2, f3), hit-spark @ Riptide Feint (hits f1), frozen loop recoloured leaf-green on chilled enemies, ink-petal recoloured leaves ambient.
- **Casting and ult poses (5th row):** casting: crouched spring, leaf sword on her back. Ult pose: surfing a wave of leaves on her blade.

### renka-kuro: Renka Kuro (UR, flame, Duelist; live id renka). Giant scissor blades that split into two swords (live weapon: Parade Ruby)
- **Changed to match veilforge-game:** Skill changed from Thread Cutter (proposed) to Present Arms (2 hits, chance to break guard) and Dress the Ranks (self power, squad haste); ult Ruby Lotus Severance now matches veilforge-game. The ult is 9 hits spread at random. Element changed from flame to void, role from Finisher to Duelist. **Raf, 17 Dec:** element changed from void (live data) to flame (Kasting tracker). FX moved back to magenta flame.
- **Stance and idle:** the scissors are closed and held vertically in front of her like shears, blades up, and her long hime-cut hair trails magenta wisps. In the idle **she snips the air slowly**, open and shut, with a small smile.
- **Weapon handling:** joined, the scissors cut by closing. Split, they work as two swords. **SNIP is her signature**: the scissors close on the target.
- **Basics:** (A) Snip: the scissors open, close on the target and snap. (B) Split pair: the blades separate and she cuts with both swords in an X. (C) Rejoin thrust: she rejoins them into a long closed point and thrusts.
- **Skill 1: Present Arms** (one enemy, 2 hits, chance to break guard): a parade drill. She snaps the closed scissors upright in front of her like a soldier presenting arms, then makes two crisp cuts, the second cracking the guard.
- **Skill 2: Dress the Ranks** (self power, squad haste): she splits the blades and raises both like a parade colonel's signals. The squad snaps into line and moves faster, and she powers up.
- **Ult: Ruby Lotus Severance** (9 hits spread at random). Cut-in: eyes over the open scissors, magenta flame wisps. Charge: the split blades spin round her like lotus petals opening. Release: a spinning dance with both blades, nine cuts landing on random enemies, then one huge rejoined snip. Finisher: she shuts the scissors with a soft click and flames fall like petals.
- **FX:** ruby-lotus-severance @ release (hits f2, f3, f4), double-x-slash recoloured magenta-ruby @ Present Arms (hits f1, f2), fire-burst @ snip (hits f1), buff-power-up @ Dress the Ranks (no hits), guard-break loop after Present Arms. (gap) snip flash.
- **Casting and ult poses (5th row):** casting: closed scissors held upright, mid-snip. Ult pose: split blades spinning like lotus petals.

### shirase-kuren: Shirase Kuren (UR, void, Finisher; live id shirase). Extremely long crimson odachi (live weapon: Kuren, the Last Petal)
- **Changed to match veilforge-game:** Skill changed from Crimson Horizon (proposed) to Petal Verdict (burns one) and Red Field (all enemies, chance to mark); ult Crimson Requiem now matches veilforge-game. Element changed from void to fire. **Raf, 17 Dec:** element changed from fire (live data) to void (Kasting tracker). Live skill names and effects kept (Petal Verdict and Crimson Requiem still burn); FX moved to void colours.
- **Stance and idle:** **the odachi is held high and horizontal over her head** with both hands, the blade running far past both shoulders, her head turned back over the open-back dress toward the enemy. In the idle the white streak in her hair drifts, and the blade tip barely trembles.
- **Weapon handling:** reach. Every cut uses the full length of the blade in long sweeps across the stage (REACH). She never makes a short cut.
- **Basics:** (A) Long reach: a horizontal sweep across the whole platform. (B) Descending line: an overhead drop straight down. (C) Turning draw: she spins on one heel and the blade follows a full circle.
- **Skill 1: Petal Verdict** (one enemy, burns; REACH): one long downward cut, like a judge's sentence, that leaves a burning crimson petal edged in void-violet shadow on the target.
- **Skill 2: Red Field** (all enemies, chance to mark; REACH): one horizontal cut so long that it crosses the whole enemy line. The cut line hangs in the air for a beat, then lands, leaving the enemies marked.
- **Ult: Crimson Requiem** (all enemies, burns, pierce). Cut-in: red eyes looking back over her bare shoulder. Charge: **she turns her back on the enemy and walks slowly away**. Release: behind her, a series of crimson cuts lands across the whole enemy line, one per step. Finisher: she turns her head on the last step, and the odachi comes to rest over her shoulders.
- **FX:** crimson-requiem @ release (hits f1, f2, f3), heavy-crescent-slash recoloured crimson @ Petal Verdict and Red Field (hits f2), void-rift @ Petal Verdict (hits f2, f3), burn loop recoloured violet-crimson on burning enemies.
- **Casting and ult poses (5th row):** casting: odachi held overhead, looking back over her shoulder. Ult pose: walking away, crimson cuts landing behind her.

### shizuku-rei: Shizuku Rei (SR, tide, Bulwark; live id shizuku). Ice-crystal sword with flowing water ribbons (live weapon: Cold Drop)
- **Changed to match veilforge-game:** Skill changed from Stillwater Coil (proposed) to Ice Over (chills one, self shield); ult changed from Zero Droplet (proposed) to Glacier Line (all enemies, chills), to match veilforge-game. Weapon description changed: the current design art (batch 7) shows an ice-crystal sword and water ribbons, not a segmented whip-sword. Stance and basics reworked.
- **Stance and idle:** upright and cold, the ice-crystal sword held point-down beside her, while **two water ribbons circle her slowly** like a tide. In the idle the ribbons drift and curl, the droplet ornaments in her hair sway, and frost creeps along the blade.
- **Weapon handling:** the sword cuts, and the water ribbons follow every cut a beat later and freeze where they land. The ribbons never whip out and snap back like a lash.
- **Basics:** (A) Cold cut: one downward sword cut, and a water ribbon follows it and freezes on the target. (B) Ribbon sweep: she turns, and both water ribbons sweep out in a ring at ankle height and freeze. (C) Crystal thrust: a straight thrust with the ice blade.
- **Skill: Ice Over** (one enemy, chills; self shield): she touches the blade tip to the ground, and frost races along the floor to the target and ices its feet (chill), while a thin ice shell forms over her (shield).
- **Ult: Glacier Line** (all enemies, chills). Cut-in: a single water droplet falls past her eye and freezes mid-air. Charge: the two water ribbons rise around her into a tall frozen spire. Release: the spire falls forward and shatters into a line of glaciers that runs along the whole enemy line. Finisher: the ribbons settle back into their slow circle, and one frozen droplet hits the floor.
- **FX:** ice-shard-burst @ Ice Over and ult release (hits f2), frozen loop on chilled enemies.
- **Casting and ult poses (5th row):** casting: ice sword point-down, water ribbons circling. Ult pose: the frozen spire falling into a glacier line.

### sora-ao: Sora Ao (SR, storm, Vanguard; live id sora). Long double-edged lance-sword (live weapon: Lightning Rod)
- **Changed to match veilforge-game:** Skill changed from Skybolt Dive (proposed) to Ground Wire (all enemies, chance to stun); ult changed from Cobalt Thunderfall (proposed) to Skybreak (all enemies, chance to stun), to match veilforge-game. Role changed from Duelist to Vanguard.
- **Stance and idle:** **a sky-knight's high guard**. The lance-sword is held couched high above her shoulder pointing forward and down, her front knee raised slightly as if ready to jump. In the idle her short hair sparks, and she lifts onto her toes and settles.
- **Weapon handling:** a lance in her hands and a bolt in the air. **She is the lightning**, diving point-first.
- **Basics:** (A) Couched thrust: a straight drive from the high guard. (B) Edge sweep: she turns the lance-sword and uses the double edge to cut. (C) Hop thrust: a short jump and a downward thrust (AIR, short).
- **Skill: Ground Wire** (all enemies, chance to stun): she drives the lance-sword point-down into the floor, and lightning runs along the ground in lines to every enemy.
- **Ult: Skybreak** (all enemies, chance to stun). Cut-in: silver hair lifting to show the cobalt underlayer, lightning-yellow streaks crackling. Charge: she plants the lance and lightning gathers to its point from the sky. Release (AIR): she rides the bolt up and the sky breaks open, driving back down three times in a zigzag across the enemy line. Finisher: she lands on one knee, the lance planted, crackling.
- **FX:** lightning-strike @ Ground Wire and each ult landing (hits f2, f4), sword-slash-arc recoloured cobalt @ edge sweep (hits f2), charge-up @ ult charge (hits f6).
- **Casting and ult poses (5th row):** casting: lance-sword couched high, knee raised. Ult pose: riding a zigzag bolt down from a broken sky.

### sumire-hai: Sumire Hai (R, tide, Warden). Curved scythe-sword
- **Raf, 17 Dec:** keeps the scythe from the revamp design, not a greatsword (the revamp design wins over ART-REQUESTS).
- **Stance and idle:** gentle and mournful. The scythe-sword rests behind her with the curve over her shoulder, and her long ash braid lies over her other shoulder. In the idle she touches the small violet flower in her hair, and ash drifts off the blade.
- **Weapon handling:** **a reaper who harvests hurt**. Toward enemies she cuts. Toward allies she makes a reversed reaping stroke that cuts grey ash (the wound) away from them.
- **Basics:** (A) Reaping draw: a slow, long pull cut toward herself. (B) Petal cut: a quick flick with violet petals. (C) Handle push: the shaft pushes the target back.
- **Skill: Ashen Harvest** (proposed): she turns toward the party and reaps the air over them in reverse, grey ash peels off their wounds onto her blade, and she flicks it away (heal).
- **Ult: Violet Remembrance** (proposed). Cut-in: a soft gaze and the violet hairpin in focus. Charge: ash rises from the whole party into a grey spiral round her blade. Release: one wide reap releases the ash as violet petals over the allies (big heal) while the edge cuts the enemy. Finisher: she plants the handle, head bowed.
- **FX:** heal-sparkle @ Ashen Harvest (hits f3), ink-petal recoloured violet @ ult release, sword-slash-arc recoloured grey-violet @ reaping draw (hits f2).
- **Casting and ult poses (5th row):** casting: scythe over her shoulder, touching the violet hairpin. Ult pose: one wide reap releasing violet petals over the allies.

### suzume-kogane: Suzume Kogane (SR, storm, Bulwark; live id suzume). Two short heavy falchions (live weapon: West Road Slab)
- **Changed to match veilforge-game:** Skill changed from Sparrow Flurry (proposed) to Hold the Road (squad guard); ult changed from Gold Sparrow Storm (proposed) to Gatefall (all enemies), to match veilforge-game. Element changed from storm to fire, role from Vanguard to Bulwark. **Raf, 17 Dec:** element changed from fire (live data) to storm (Kasting tracker). Fire beats restyled as storm wind and lightning.
- **Stance and idle:** **a sparrow brawler**. The falchions are crossed in front of her chest, and she bounces on her toes in quick little hops. In the idle she hops twice, cocks her head like a bird, and the fur collar ruffles.
- **Weapon handling:** heavy chops from a tight guard. The falchions are swung like cleavers, short and powerful, never at full arm's length.
- **Basics:** (A) Hop chop: two hops in, then a heavy overhand chop. (B) Cross shear: the crossed blades open outward across the target. (C) Pommel jab: a quick jab with the butt of one falchion.
- **Skill: Hold the Road** (squad guard): she stops hopping, plants both feet wide, and crosses the falchions in front of her like a gate bar. A guard glow crackling with small sparks spreads to the squad behind her.
- **Ult: Gatefall** (all enemies). Cut-in: the sparrow feather clip and a cheeky grin. Charge: she hops back and lifts both falchions overhead while storm wind and lightning gather on the blades. Release: she brings both falchions down together like a falling gate, and the shockwave rolls across the whole enemy line. Finisher: she lands crossed-guard and hops once.
- **FX:** heavy-impact-burst @ hop chop and Gatefall (hits f1), double-x-slash @ cross shear (hits f1, f2), lightning-strike @ Gatefall impact (hits f2, f4), buff-power-up @ Hold the Road (no hits).
- **Casting and ult poses (5th row):** casting: falchions crossed, mid-hop. Ult pose: both falchions coming down like a falling gate.

### yoru-shiro: Yoru Shiro (SR, storm, Finisher; live id yoru). Black bastard sword with a silver moon engraving (live weapon: Midnight Post)
- **Changed to match veilforge-game:** Skill changed from Midnight Bind (proposed) to Night Shift (weakens one); ult changed from Thunder at Midnight (proposed) to White Hour (all enemies, weakens), to match veilforge-game. Element changed from storm to void, role from Vanguard to Finisher. Lightning beats replaced with void beats. **Raf, 17 Dec:** element changed from void (live data) to storm (Kasting tracker). Void beats restyled as storm lightning; the blackout stays.
- **Stance and idle:** cool. The bastard sword is held in one hand, pointing down and slightly out, the other hand in her coat pocket, and the midnight coat flaring. In the idle she flicks her long fringe out of her eyes, and the silver moon on the blade gleams. There is no crescent motif in the motion (that belongs to Nyxara).
- **Weapon handling:** **half-swording**. She grips the blade itself with her gloved free hand for thrusts and binds, and flips the sword to strike with the crossguard (a murder-stroke).
- **Basics:** (A) One-hand cut from the pocket stance. (B) Half-sword thrust: a hand on the blade and a short armoured thrust. (C) Murder-stroke: she flips the sword and hammers with the crossguard.
- **Skill: Night Shift** (one enemy, chance to weaken): she binds the enemy guard with a half-sword, twists it open, and a crack of lightning runs from the blade into the target, draining its strength (weaken).
- **Ult: White Hour** (all enemies, weakens). Cut-in: the fringe lifting off a cold eye, silver buckles gleaming. Charge: the stage goes black. Release: white-yellow lightning flashes show her in three different places in three frames, cutting across the enemy line each time, and the enemies are left weakened. Finisher: light returns, and she is back with her hand in her pocket.
- **FX:** lightning-strike @ Night Shift and each ult flash (hits f2, f4), heavy-impact-burst @ murder-stroke (hits f1), sword-slash-arc @ one-hand cut (hits f2), debuff-curse @ weaken (no hits).
- **Casting and ult poses (5th row):** casting: sword pointing down, hand in pocket, fringe over one eye. Ult pose: a lightning flash catching her mid-cut in the blackout.

### himari-rosa: Himari Rosa (SR, bloom, Warden; live id himari). White winged greatsword (live weapon: Briar Cross)
- **Changed to match veilforge-game:** Skill changed from Rose Aegis (proposed) to Shrine Song (squad regen and heal); ult changed from Paladin's Bloom (proposed) to Briar Hymn (all enemies, poisons; squad heal), to match veilforge-game. Role changed from Bulwark to Warden.
- **Stance and idle:** the greatsword is held vertical in front of her, both hands on the hilt at chin height, and the **wings on the blade spread like a shield**. Her pink braids hang down. In the idle the blade wings flex slowly like breathing, and rose petals drift. (Gamer's audit notes the sword floats beside her in the current idle. In this motion the sword is always held.)
- **Weapon handling:** the blade is a shield first. The wings open to guard and fold to cut.
- **Basics:** (A) Wing guard bash: the wings open and she shoves. (B) Folding cut: the wings fold and she cuts downward. (C) Kneeling thrust: she drops to one knee and thrusts.
- **Skill: Shrine Song** (squad: regen and heal): the blade wings open, she hums a shrine hymn, and rose petals drift from the blade over the squad (regen and heal).
- **Ult: Briar Hymn** (all enemies, poisons; squad heal). Cut-in: the rose emblem on her chest glowing, eyes determined. Charge: the blade wings grow into huge wings of rose light behind her, and briars creep out along the ground. Release: she brings the sword down, and briars burst up under the whole enemy line and poison them. Finisher: petals fall over the squad (the heal), and the wings fold back into the blade.
- **FX:** nature-thorn-bloom @ Briar Hymn release (hits f2), heal-sparkle @ Shrine Song and ult heal (hits f3), ink-petal @ petals, heavy-crescent-slash recoloured white-pink @ folding cut (hits f2).
- **Casting and ult poses (5th row):** casting: winged sword held vertical, wings spread as a shield. Ult pose: sword coming down, briars bursting from the ground.

### gin-nekomata: Gin Nekomata (SR, void, Bulwark). Claw gauntlets and a big rough cleaver
- **Raf, 17 Dec:** keeps the cleaver and claw gauntlets from the revamp design, not a greatsword (the revamp design wins over ART-REQUESTS).
- **Stance and idle:** **a lazy, heavy cat**. She crouches low on bent knees, the cleaver resting across her thighs, claws out in front, and her two tails curled. In the idle she yawns, stretches an arm, and the tails twitch. **The cleaver is always visible** (Gamer's audit notes the current idle frames lose it).
- **Weapon handling:** a butcher. The cleaver chops in short, heavy drops, and the claws swipe. When provoked, her fur puffs.
- **Basics:** (A) Butcher chop: a downward cleaver drop. (B) Claw swat: a lazy swipe. (C) Pounce: a short hop onto the target and a chop.
- **Skill: Hiss of Two Tails** (proposed): **her fur puffs up and the two tails light with ghost-fire** in a hiss that taunts the enemy (draw aggro, guard up).
- **Ult: Nine Lives Butcher** (proposed). Cut-in: her one visible eye slits, fangs bared. Charge: two ghost-fire cats peel off her tails. Release: she and both ghost cats pounce on the target together, cleaver first. Finisher: she licks a claw and sits back down.
- **FX:** double-x-slash @ claw swat (hits f1, f2), heavy-impact-burst @ butcher chop (hits f1), void-rift recoloured ghost-violet @ ult release (hits f2, f3), debuff-curse @ Hiss taunt (no hits).
- **Casting and ult poses (5th row):** casting: lazy crouch, cleaver across her thighs, yawning. Ult pose: pouncing cleaver-first with two ghost-fire cats.

---

## Variety sprites (variety-sprites folders; live placeholder ids in each header)

### ruri-caelestis: Ruri Caelestis (live: Reika Shimogami, id reika, UR, tide, Warden, on hold). Star-sapphire crystal staff (live weapon: Regent's Icicle)
- **Changed to match veilforge-game:** Skills changed from Constellation Draw (proposed) to Cold Decree (chills one, chance to break guard) and Frozen Court (squad guard); ult changed from Heavenfall Chart (proposed) to Coronation of Frost (all enemies; chills, chance to stun), to match veilforge-game. Element changed from tide to water, role from Finisher to Warden. The live code calls her Reika Shimogami, the Winter Regent; Kasting's name Ruri wins per ART-REQUESTS, so the folder name stays. **Raf, 17 Dec:** follows her live kit (frost Warden), as Raf decided. Element tide matches (tracker tide = live water). No star or constellation motifs remain in her motion.
- **Stance and idle:** **floating a hand's width above the ground** (AIR: the pivot stays on the ground line, so the hover is drawn inside the cell, with a fixed shadow under her). The staff is held diagonally, and her eyes are closed. In the idle small frost crystals orbit slowly, and her hair and fur stole drift as if underwater.
- **Weapon handling:** **she writes frost like royal decrees**. The staff tip touches points in the air and draws lines of frost between them. She never swings it.
- **Basics:** (A) Frost tap: she taps one point, and a frost shard drops on the target. (B) Line draw: she draws a frost line between two points and the line strikes. (C) Ice pulse: a ring of frost from the staff head.
- **Skill 1: Cold Decree** (one enemy, chills, chance to break guard): she touches one point in the air with the staff and draws a short line of frost down onto the target like a royal decree being signed. Frost climbs the target and its guard cracks.
- **Skill 2: Frozen Court** (squad guard): she draws a circle of frost on the ground round the squad with the staff tip, and ice walls rise from it like the pillars of a throne room.
- **Ult: Coronation of Frost** (all enemies; chills, chance to stun). Cut-in: her eyes open, frost forming on her lashes. Charge: frost spreads across the sky in a crown shape above her as she raises the staff. Release: the crown of frost comes down over the whole enemy line, freezing them in place. Finisher: she lowers the staff, closes her eyes and drifts back to a hover.
- **FX:** charge-up @ ult charge (hits f6), ice-shard-burst @ Cold Decree and ult release (hits f2), frozen loop on chilled enemies, buff-power-up @ Frozen Court (no hits).
- **Casting and ult poses (5th row):** casting: floating, staff diagonal, eyes closed, frost crystals orbiting. Ult pose: the crown of frost descending over the enemy line.

### hiiro-favilla: Hiiro Favilla (live: Kagari Enjo, id kagari, UR, flame, Finisher, on hold; Ashen Legion commander). Burning grimoire and fire orbs (live weapon: Hymnal of Ash)
- **Changed to match veilforge-game:** Skills changed from Red Ink Correction (proposed) to Read Aloud (burns one) and Choir of Cinders (all enemies, chance to burn); ult changed from Ember Folio (proposed) to Burn the Last Page (all enemies; burns and weakens), to match veilforge-game. Role changed from Marksman to Finisher.
- **Stance and idle:** the book is open in her left hand and **she reads while she fights**. Fire orbs orbit her right hand. In the idle she flips a page, embers rise, and she glances over the book at the enemy, unimpressed.
- **Weapon handling:** she annotates, then fires. The right hand flicks orbs like a teacher marking papers, and the book snaps shut for a burst.
- **Basics:** (A) Orb flick: a flick of the wrist sends one orb. (B) Margin mark: she flicks three orbs in a tick-mark pattern. (C) Snap shut: she claps the book shut, and a burst of flame hits in front of her.
- **Skill 1: Read Aloud** (one enemy, burns): she reads one line from the burning book aloud, pointing at the target, and flicks an orb that lands as the line ends, setting it burning.
- **Skill 2: Choir of Cinders** (all enemies, chance to burn): she turns the pages fast and conducts with her free hand, and a choir of cinder wisps rises from the book and sweeps the whole enemy line.
- **Ult: Burn the Last Page** (all enemies; burns and weakens). Cut-in: she lowers the book to show a smug look. Charge: pages tear out of the book and hang in a firing line in the air. Release: every page ignites and fires as a fire bolt across the enemy line, and the last page burns away in her hand, leaving the enemies weakened. Finisher: ash drifts down and she snaps the book shut.
- **FX:** fire-burst @ orb hits and ult release (hits f1), burn loop on burning enemies, debuff-curse @ weaken (no hits), ember-mote in idle. (gap) fire orb projectile. Note: the casting rule is no purple and no Seraphine-style ink, so her pages burn orange-gold.
- **Casting and ult poses (5th row):** casting: reading the burning book, orbs at her fingertips. Ult pose: torn pages firing as fire bolts.

### tsubaki-catenata: Tsubaki Catenata (live: Akemi Tsuruga, id akemi, UR, void, Skirmisher, on hold; Onikage Host commander). Knife on a long gold chain and a second knife (live weapon: Red Sickle)
- **Changed to match veilforge-game:** Skills changed from Three Knots (proposed) to Thread and Pull (2 hits, chance to chill) and Red Crossing (all enemies, chance to mark); ult changed from Camellia Tea Ceremony (proposed) to Red Thread, Cut (all enemies; burns, chance to stun), to match veilforge-game. Element changed from void to fire. **Raf, 17 Dec:** element changed from fire (live data) to void (Kasting tracker). Fire beats restyled as dark violet void glow; live skill names and effects kept (Red Thread, Cut still burns).
- **Stance and idle:** **a tea-ceremony posture**: upright, knees together, the chain draped across her body like a sash, the second knife held between two fingers like a teacup. In the idle she **spins the chain-knife in a slow, graceful figure-eight**, and her wine-red ponytail sways.
- **Weapon handling:** she ties people up. The chain wraps, binds and knots, the hand knife finishes, and she bows politely after each hit. (This is unlike Vorr, who pulls himself in, and Kaien, who pins.)
- **Basics:** (A) Chain arc: a wide sweep of the chain-knife (REACH). (B) Wrap and cut: the chain wraps the target's arm, she pulls them in, and the hand knife cuts. (C) Courtesy cut: a small cut, and a bow.
- **Skill 1: Thread and Pull** (one enemy, 2 hits, chance to chill; REACH): she threads the chain-knife past the target, loops it, and pulls. The target is jerked forward into her second knife, and the chain leaves a cold line on it.
- **Skill 2: Red Crossing** (all enemies, chance to mark; REACH): she swings the chain in a wide figure-eight that crosses the whole enemy line, and each enemy it passes is marked with a red thread.
- **Ult: Red Thread, Cut** (all enemies; burns, chance to stun). Cut-in: a polite smile over the knife held like a cup. Charge: the chain lays itself in a circle round the enemy line like a tea mat, glowing dark violet. Release: the circle pulls tight and sears, binding and jolting everyone inside, and she makes one knife cut that severs the red thread. Finisher: she bows deeply and the chain returns to her sash.
- **FX:** void-rift @ ult release (hits f2, f3), burn loop recoloured dark violet on burning enemies, debuff-curse @ marks (no hits), hit-spark @ courtesy cut (hits f1), heavy-impact-burst @ ult bind (hits f1). (gap) golden chain arc. The sprite review's fix still applies: the chain is big and readable, and the slash is not a red crescent.
- **Casting and ult poses (5th row):** casting: tea-ceremony posture, chain-knife in a figure-eight. Ult pose: the violet chain circle pulled tight, severing cut.

### tamao-zarpa: Tamao Zarpa (live: Mikan Nekozuka, id mikan, SSR, flame, Skirmisher, on hold). Twin daggers (live weapon: Left and Right)
- **Changed to match veilforge-game:** Skills changed from Paw Swipe Heist (proposed) to Scratch, Scratch (3 hits) and Mine Now; ult changed from Snack, Heart, Wallet (proposed) to Nine Lives Left (7 hits spread at random, chance to mark), to match veilforge-game. Element changed from flame to storm. **Raf, 17 Dec:** element changed from storm (live data) to flame (Kasting tracker). The lightning effect on ult dashes is replaced by small fire bursts.
- **Stance and idle:** **crouched on her toes like a cat on a fence**. The daggers are held in reverse grip, and her tail is high and curling. In the idle she twirls one dagger, her tail flicks, and she eyes something shiny off-screen.
- **Weapon handling:** a thief. She dashes in and out with acrobatic back-flips, steals on contact, and leaves a paw-print spark.
- **Basics:** (A) Double dash-slash, then a back-flip out. (B) Pickpocket: a quick dagger poke that grabs something. (C) Pounce: a jump forward with a two-dagger landing.
- **Skill 1: Scratch, Scratch** (one enemy, 3 hits): three fast scratches, left, right, left, each leaving a paw-print spark.
- **Skill 2: Mine Now** (one enemy): she dashes behind the target, a paw-print spark goes off, and she flips back holding the stolen loot over her head.
- **Ult: Nine Lives Left** (7 hits spread at random, chance to mark). Cut-in: a wink and a fang, holding a stolen fish. Charge: a crouch with the tail lashing and the eyes flaring cat-gold. Release: seven dashes that bounce from enemy to enemy at random, each leaving a paw-print mark. Finisher: she lands on her feet, juggles what she stole and pockets it.
- **FX:** double-x-slash @ Scratch, Scratch (hits f1, f2), fire-burst small @ ult dashes (hits f1), hit-spark @ Mine Now (hits f1). (gap) paw-print hit spark (Raf's approved tweak).
- **Casting and ult poses (5th row):** casting: toe crouch, tail high, twirling a dagger. Ult pose: landing on her feet, juggling stolen loot.

### rin-campana: Rin Campana (live: Suzuha Yonaka, id suzuha, SSR, storm, Warden, on hold). Golden bell staff (live weapon: Midnight Bell)
- **Changed to match veilforge-game:** Skills changed from Golden Toll (proposed) to One Bell (squad haste and heal) and Late Bell (all enemies, chance to chill); ult changed from Thousand-Bell Shrine (proposed) to Twelve Strokes (all enemies; chance to stun; squad heal), to match veilforge-game. Element changed from storm to water. **Raf, 17 Dec:** element changed from water (live data) to storm (Kasting tracker). Bells stay golden; sound rings now carry storm sparks.
- **Stance and idle:** the bell staff is held upright, her eyes are closed and her black cat ears twitch. In the idle **the bell sways and gives a faint golden ring**, and her ears turn toward each sound.
- **Weapon handling:** she rings rather than strikes. The staff butt hits the ground or the bell swings, and round golden sound rings ripple outward. Magic is gold, never violet.
- **Basics:** (A) Ground tap: the staff butt strikes the ground, and a ring ripples to the target. (B) Bell swing: the bell swings into the target. (C) Double chime: two rapid rings.
- **Skill 1: One Bell** (squad: haste and heal): she rings the bell once, bright and early, and one golden ring ripples out across the squad, speeding and mending them.
- **Skill 2: Late Bell** (all enemies, chance to chill): she rings the bell slowly, low and late, and heavy rings roll across the enemy line, slowing everyone.
- **Ult: Twelve Strokes** (all enemies, chance to stun; squad heal). Cut-in: her eyes open, gold. Charge: phantom bells appear in a ring above the field, like a midnight clock. Release: the bells toll twelve times in a row, each stroke a ring that stuns the enemy line and mends the squad. Finisher: the bells fade, and she closes her eyes again.
- **FX:** buff-power-up @ One Bell (no hits), heal-sparkle @ heals (hits f3), radiant-beam recoloured gold @ ult strokes (hits f2, f3, f4), frozen loop recoloured pale gold with sparks on chilled enemies, lightning-strike recoloured gold @ bell swing (hits f2, f4). (gap) round golden sound rings.
- **Casting and ult poses (5th row):** casting: bell staff upright, eyes closed, ears turned to the sound. Ult pose: twelve bells tolling at once.

### inaho-dorada: Inaho Dorada (live: Mugi Komahara, id mugi, SSR, flame, Vanguard, on hold). One-handed arming sword (live weapon: Breakfast Knife)
- **Changed to match veilforge-game:** Skills changed from Golden Fetch (proposed) to Catch (burns one) and Stay Behind Me (squad guard and shield); ult Harvest Sun Rush (proposed) changed to Golden Fetch, to match veilforge-game. Golden Fetch hits all enemies, burns and heals the squad.
- **Stance and idle:** **leaning forward, eager**. The sword is held up beside her face, her tail wagging hard and her ears perked. In the idle her tail wags at full speed, she bounces on the spot, and she looks back at the party for approval.
- **Weapon handling:** **fetch**. Charging runs and wide swings, and she comes back proudly after each attack.
- **Basics:** (A) Charge swing: a running wide horizontal swing. (B) Pounce slash: a jump with an overhead cut. (C) Spin: a full turn with her tail following.
- **Skill 1: Catch** (one enemy, chance to burn): she leaps up like catching a thrown ball, comes down with an overhead cut, and lands with the target's guard in her jaws of flame.
- **Skill 2: Stay Behind Me** (squad: guard and shield): she plants herself in front of the squad, sword held across her body, ears flat and tail still, and a warm guard glow covers the allies behind her.
- **Ult: Golden Fetch** (all enemies, burns; squad heal). Cut-in: an open-mouthed happy grin with ears up. Charge: golden rice-ear light gathers round her sword. Release: one full-speed charge with a wide flaming swing that carries through the whole enemy line. Finisher: she skids back carrying a glowing golden prize in her teeth, drops it for the squad (the heal), and stands proudly, tail wagging.
- **FX:** fire-burst @ Catch and ult release (hits f1), sword-slash-arc recoloured gold-flame @ charge swing (hits f2), hit-spark @ pounce slash (hits f1), heal-sparkle @ the prize drop (hits f3), buff-power-up @ Stay Behind Me (no hits).
- **Casting and ult poses (5th row):** casting: leaning forward, tail wagging, sword up. Ult pose: full-speed charge with a wide flaming swing.

### wakaba-espina: Wakaba Espina (live: Iori Fukamori, id iori, UR, bloom, Marksman, on hold; Thornwild commander). Glowing living-vine longbow (live weapon: Living Bow)
- **Changed to match veilforge-game:** Skills changed from Thorn Volley (proposed) to Marked Tree (marks one, pierce) and Bramble Rain (5 hits spread at random, chance to poison); ult changed from Living Grove (proposed) to The Forest Is Owed (9 hits spread at random, poisons), to match veilforge-game.
- **Stance and idle:** **proud and upright**, nose up, the bow held fully vertical, her pale-gold hair long and loose. (This is unlike Fuyuka's hunter crouch.) In the idle vines curl along the bow, leaves drift, and she pats the bow like a pet.
- **Weapon handling:** a classical full draw to the cheek. **Her arrows split into thorns** in flight.
- **Basics:** (A) Full draw: one arrow. (B) Splitting thorn: the arrow splits into three. (C) Bow-limb whip: a vine lashes from the bow tip.
- **Skill 1: Marked Tree** (one enemy, marks, pierce): she draws and shoots one arrow that pins a glowing leaf mark to the target, like a tree marked for felling.
- **Skill 2: Bramble Rain** (5 hits spread at random, chance to poison): she shoots one arrow high, and it splits mid-flight into brambles that rain down on random enemies.
- **Ult: The Forest Is Owed** (9 hits spread at random, poisons). Cut-in: a cool, sidelong look over the string. Charge: she shoots one arrow into the ground in front of the enemy line. Release: a thorn tree erupts from it, and its branches fire nine thorn shots at random enemies, each leaving poison. Finisher: she lowers the bow and nods at the tree.
- **FX:** spirit-arrow recoloured green @ arrow flight (loop), nature-thorn-bloom @ ult release (hits f2), debuff-curse @ mark and poison (no hits), ink-petal recoloured leaves in idle. (gap) splitting thorn arrow (flagged in the roster tracker).
- **Casting and ult poses (5th row):** casting: proud and upright, bow vertical, nose up. Ult pose: the thorn tree erupting, branches firing.

### raika-de-ventisca: Raika de Ventisca (live: Tsurara Yukimi, id tsurara, SSR, storm, Warden, on hold). Staff-spear (live weapon: Silence Staff; design art shows lightning colours, but her motion no longer uses lightning)
- **Changed to match veilforge-game:** Skills changed from Thunderflower Thrust (proposed) to Hush Now (silences one) and Cold Compress (heal, cleanse); ult changed from Blizzard of Thunder (proposed) to Quiet, Please (all enemies, chills; squad heal), to match veilforge-game. Element changed from storm to water, role from Duelist to Warden. See judgement calls on the design vs live mismatch. **Raf, 17 Dec:** follows her live kit (frost and silence Warden), as Raf decided; element set to storm (Kasting tracker), not water (live data). All lightning and static motifs dropped from her motion; her frost is lit storm-pale with a faint yellow-white glint so it reads as hers, not Ruri's or Shizuku's blue ice. Kit and element pairing flagged for Claude.
- **Stance and idle:** **rooted**: perfectly still, feet planted, the spear held vertical beside her, and her platinum hair with cyan tips lifting slightly in a cold draught. In the idle frost creeps up the shaft with a faint yellow-white glint, and nothing else moves. (This is unlike Sora, who jumps.)
- **Weapon handling:** **she never leaves her spot.** The spear thrusts or taps, and the cold or the hush travels the rest of the way.
- **Basics:** (A) Cold thrust: a spear thrust from where she stands, and frost runs down the shaft into the target. (B) Spin parry: the spear spins and frost flakes fly. (C) Butt strike: she taps the ground and a chill runs out.
- **Skill 1: Hush Now** (one enemy, chance to silence): she taps the staff butt once on the floor, like a librarian asking for quiet, and a still ring of frost closes round the target's mouth (silence).
- **Skill 2: Cold Compress** (heal, cleanse): she holds the staff across both palms, frost gathers on it, and she lays a cool light over the wounded ally, clearing any dark status.
- **Ult: Quiet, Please** (all enemies, chills; squad heal). Cut-in: she raises one finger to her lips, and the weather goes still. Charge: she raises the spear, and silence spreads as frost across the field. Release: a wave of cold stillness rolls across the whole enemy line and chills it. Finisher: cool light drifts back over the squad (the heal), she lowers the spear and is still again.
- **FX:** ice-shard-burst @ ult release (hits f2), frozen loop on chilled enemies, heal-sparkle @ Cold Compress and ult heal (hits f3), debuff-curse @ silence (no hits). Echo: Hush Now and the ult want a hush or sound dropout.
- **Casting and ult poses (5th row):** casting: perfectly still, spear vertical, frost on the shaft. Ult pose: finger to her lips, frost stillness spreading.

### saeka-de-colmillo: Saeka de Colmillo (live: Ginka Oogami, id ginka, UR, tide, Duelist, on hold). Aurora-teal claw gauntlets (live weapon: Moon-Iron Claws)
- **Changed to match veilforge-game:** Skills changed from Aurora Fang (proposed) to Iron Claws (3 hits) and Call the Pack (squad haste and power); ult changed from Northern Howl (proposed) to Aurora Hunt (9 hits spread at random, chance to stun), to match veilforge-game. Element changed from tide to storm. **Raf, 17 Dec:** element changed from storm (live data) to tide (Kasting tracker). Aurora stays (Raf approved aurora-teal trails); the lightning effect on ult hits is replaced by water-coloured impacts.
- **Stance and idle:** **an upright boxer's stance**, claws up in a high guard, grinning, her tail swishing. In the idle she bounces, flexes her claws, and laughs. (This is unlike Gin's lazy cat crouch.)
- **Weapon handling:** a brawler. She throws claw punches in combos, and aurora trails follow every swipe.
- **Basics:** (A) Triple swipe: left, right, left with aurora trails. (B) Uppercut claw. (C) Shoulder check.
- **Skill 1: Iron Claws** (one enemy, 3 hits): a lunging triple claw swipe, left, right, left, with aurora trails crossing.
- **Skill 2: Call the Pack** (squad: haste and power): she throws her head back and howls, and aurora light runs out to the squad, speeding and powering them.
- **Ult: Aurora Hunt** (9 hits spread at random, chance to stun). Cut-in: a howl at the sky, the silver hair streak blowing. Charge: an aurora ripples across the sky. Release: she hunts across the enemy line, nine claw strikes bouncing from enemy to enemy at random, while a wolf made of aurora light runs with her. Finisher: she wipes her nose with a thumb and grins ("Pup").
- **FX:** double-x-slash recoloured aurora-teal @ Iron Claws (hits f1, f2), ice-shard-burst recoloured aurora-teal @ ult hits (hits f2), buff-power-up @ Call the Pack (no hits), heavy-impact-burst @ uppercut (hits f1). (gap) aurora claw trail (Raf's approved tweak).
- **Casting and ult poses (5th row):** casting: boxer guard, claws up, grin. Ult pose: howling, aurora wolf running beside her.

---

## Distinctness check
One row per character. I checked every pair for a shared stance silhouette, signature move or ult hook. No two rows match.

| Id | Stance silhouette | Signature move | Ult staging hook |
|---|---|---|---|
| nyxara | still, sword reversed along the forearm, blade curling behind | Crescent Step glide-cut | hangs motionless against a dead moon, falls as one crescent |
| kael | wide chest-out, greatsword on shoulder, dragon arm low | dragon-arm hook, Throne's Decree lava arc | flame pillar lift, dragon-arm ground slam |
| seraphine | upright, quill staff vertical like a pen, floating page | writing strokes (Unwritten Line seal) | writes the ending in the air in calligraphy |
| vorr | huge hunch, chain round forearms, flail on the ground | Anchor plant, Chain Drag pulls the target in | the storm hauls him up by his own chain |
| mira | side-on fencing line, deck roll | Tide feint point work | ghost wakes, six cuts at random, back-foot finish and wave |
| rook | tall, rifle vertical like a staff, mantle folded | Ash Line kneeling shot, mantle spread like wings | feather corridor, one shot, recoil slide |
| lunette | hip cocked, fan over face, nine tails fanned | Ribbon Theft snatch into the sleeve | nine counted tails, curtain-call bow |
| jin | blades point-down at his sides, kasa low | Rain Cut double draw from the hang | frozen rain cut drop by drop |
| halden | horse stance, palms together, orbiting beads | bead fling and return to orbit | lotus float, beads as planetary rings |
| brine | sea legs, anchor on shoulder | drop anchor pendulum | ink pool kraken lifts the anchor |
| ylva | hunter's crouch, canted bow, antlers forward | antler-limb hook | white stag spirit charge |
| ivyne | clinical, lance vertical, flicks the barrel | measured injection | beak mask snaps down, serum crack network |
| puck | leans on the hammer, goggles up | steam-kicked swing | steam-rocket triple spin |
| aoi | textbook chudan, nervous re-grip | graded kata | stance breaks into one wild cut |
| pell | on her toes, arms out like wings | boomerang return catch | blades and hawk loop the target |
| sable | drooping lullaby sway, hook on shoulder | silent hook pull | finger to lips, grey world, one cut |
| dren | sideways, harpoon along back, chain loops | pins the target with a needle stitch | zigzag stitching pulled tight |
| toma | always reading the map, shuffling feet | Ink the Edge line dash | map unfolds to stage size, X marks the spot |
| wynn | lantern planted, hand on hip, foot tap | staff-butt bonk, lantern held safe | lanterns rise into a sunrise |
| beniko-ran | queen's guard, flamberge planted, hands on pommel | smith's pommel hammering (Hammered Guard) | cape becomes phoenix wings, rising cut |
| emiri-hisui | greatsword across shoulders, wrists draped | crystal-shard fencing | shard tornado wrapped round one cleave |
| hinata-ori | tower shield wall, peeking over the rim | rim poke from behind the wall | shield ram charge (Autumn Stand) |
| hotaru-ame | slouched, greatsword dragged behind, hand in pocket | sparks-first drag lift | fireflies rise and fall as rain |
| kotone-kin | buckler forward, sword back like plucking, 4-count bounce | buckler chime parry-riposte | one wide golden sunlit arc |
| mao-enka | cleaver held like a guitar, headbang | rev-and-rip teeth | guitar-solo dance, knee slide |
| mio-aoba | crouched spring, leaf sword reversed on her back | surfs her own blade | rides a leaf wave down |
| renka-kuro | closed scissors held vertically, slow snips | parade Present Arms drill, SNIP | lotus blade spin, nine cuts at random |
| shirase-kuren | odachi horizontal over her head, looking back | full-stage reach sweep | walks away while cuts land behind her |
| shizuku-rei | upright, ice sword point-down, two water ribbons circling | ribbons follow the cut and freeze | frozen spire falls into a glacier line |
| sora-ao | sky-knight high couch, knee raised | Ground Wire lightning along the floor | triple zigzag bolt ride |
| sumire-hai | mournful, scythe over shoulder, braid forward | reverse reap that harvests hurt from allies | party ash becomes violet petals |
| suzume-kogane | crossed falchions, bird hops | hop-hop-chop, gate-bar cross | Gatefall: both falchions down like a falling gate |
| yoru-shiro | one-hand sword pointing down, hand in pocket | half-sword murder-stroke | blackout, three pale white-flash positions |
| himari-rosa | sword vertical, blade wings spread as a shield | wing-guard bash, shrine hymn | rose wings, briars burst under the enemy line |
| gin-nekomata | lazy cat crouch, cleaver on thighs | fur-puff two-tail hiss taunt | ghost-fire cats pounce with her |
| ruri-caelestis | floating, staff diagonal, eyes closed | draws frost lines like signed decrees | crown of frost falls over the enemy line |
| hiiro-favilla | reads the open book, orbs at her fingertips | reads aloud and conducts a choir of cinders | torn pages fire, the last page burns in her hand |
| tsubaki-catenata | tea-ceremony posture, chain as a sash | Thread and Pull loop and bow | red-hot chain circle pulls tight, thread cut |
| tamao-zarpa | toe crouch on a fence, tail high, reverse daggers | dash, steal, back-flip, paw spark | three-item heist and juggle |
| rin-campana | bell staff upright, eyes closed, ears twitch | round golden sound rings | ring of shrine bells tolls at once |
| inaho-dorada | eager forward lean, tail wagging | leap-and-catch overhead cut | full-speed fetch charge, drops the prize for the squad |
| wakaba-espina | proud upright, vertical bow, nose up | splitting thorn arrow | arrow grows a thorn tree |
| raika-de-ventisca | rooted, spear vertical, frost on the shaft | librarian's staff-butt tap, still frost ring | silence spreads as frost, cold stillness wave |
| saeka-de-colmillo | upright boxer, claws high, grin | aurora triple swipe | howl, aurora wolf bite |

### Clashes found and fixed while writing
- **Chains (Vorr, Kaien, Kairi, Tsubaki, plus Kuroha's hook).** Each now uses its chain in a different way: Vorr pulls himself to the target, Kaien pins the target in place with a stitch, Kairi swings an anchor like a pendulum, and Tsubaki ties knots and bows. Kuroha's hook-sword never flies and has no chain.
- **Leaving the ground (Nyxara, Homura, Vorr, Sora).** All four had a "rise and slam" ult. Now Nyxara hangs still against a moon and falls as a crescent arc, Homura is lifted by a flame pillar and slams his arm into the ground, Vorr is dragged up by the storm on his own chain, and Sora dives point-first as a lightning bolt. Sora's dive is a skill and her ult is a zigzag. Everyone else stays on the ground.
- **Shields (Hinata, Kotone).** These match the open look clash in the AUDIT. Hinata is a planted wall that moves as one block. Kotone dances with a buckler she parries with, rings and throws. Their sound shapes differ too: Kotone makes flat chord lines and Rin makes round ripples.
- **Claws and cats (Gin, Tamao, Saeka).** Gin is a lazy, heavy butcher. Tamao is an acrobatic thief. Saeka is an upright boxer.
- **Bows (Fuyuka, Wakaba).** Fuyuka shoots from a crouch with the bow canted and also hooks with its antler limbs. Wakaba stands proud with a vertical full draw and splitting arrows.
- **Katanas (Aoi, Jin, Shirase).** Aoi is a textbook student whose form breaks in the ult. Jin holds his blades point-down, and because his lore says he never sheathes, he does no iaido. Shirase holds a long odachi overhead and cuts across the whole stage.
- **Spears and lances (Sora, Raika, Seiran, Kaien).** Sora jumps, Raika stays rooted and sends cold or a hush from her spot, Seiran injects, and Kaien stitches.
- **Seven greatswords.** Each sits in a different place at rest: Homura's on his shoulder, Beniko's planted in front of her, Emiri's across her shoulders, Hotaru's dragged behind, Mio's reversed on her back (she rides it), Himari's held vertical with its wings spread, and Shirase's held overhead.
- **Moon motif.** Yoru's moves avoid crescent shapes, which belong to Nyxara.
- **Wing ults (Beniko, Himari).** These are close in theme but read apart. Beniko's cape turns into flame phoenix wings and she cuts upward. Himari grows rose-light wings and a pillar falls from above. **I flagged this pair for review** but didn't change it.
- **Stage effects.** Kuroha turns the stage grey and silent, Jin freezes the rain in place, and Yoru blacks the stage out with lightning flashes. Each changes the stage in a different way.

### Re-check after matching veilforge-game
- **Ice and frost spread across the cast.** Ruri (Coronation of Frost), Shizuku (Ice Over, Glacier Line), Raika (Quiet, Please), Fuyuka and Garan now chill. Fixed by staging: Ruri drops a crown of frost from the sky, Shizuku's water ribbons freeze into a glacier line along the ground, Raika spreads stillness as frost with a librarian's hush, Fuyuka uses frost arrows and a stag, and Garan chills with bead strikes.
- **Anchors.** Vorr's new skill Anchor plants his flail like a ship's anchor, close to Kairi's anchor. Kept apart: Vorr plants it in front of the squad as a guard and never swings it; Kairi swings hers as a pendulum and drops it on enemies.
- **Pulling with a chain.** Vorr's Chain Drag now pulls the target toward him, and Tsubaki's Thread and Pull does too. Kept apart: Vorr hauls hand over hand like a fisher, and Tsubaki threads the chain past and jerks the target into her second knife, then bows.
- **Guards and shields for the squad** (Vorr, Garan, Beniko, Hinata, Suzume, Inaho, Ruri). Each uses its own prop: planted flail, moss from a stamp, smith's hammering, sunflower shield, crossed falchions as a gate bar, planted stance with ears flat, frost circle walls.
- **Silence** (Seraphine, Kuroha, Mao, Raika). Seraphine draws a line through words, Kuroha drinks sound into the hook, Mao drowns the voice with a revving rip, Raika taps like a librarian.
- **Heals** (Seraphine, Garan, Seiran, Akari, Himari, Rin, Raika, Inaho). Each keeps its own gesture: torn margin note, hovering bead, measured dose, raised lantern, shrine hymn petals, one bright bell, cold compress, dropped prize.
- **Wings.** Himari's ult no longer grows wings that strike from above; the wings now only frame her while briars burst from the ground. This settles the earlier Beniko/Himari wing flag.
- No two rows in the table share a stance silhouette, signature move or ult hook.

### Re-check after Raf's answers (elements to tracker, Raika and Ruri kits)
- **Storm lightning now on Yoru and Suzume.** Yoru's blackout with lightning flashes is close to her old void version but keeps the blackout, which nobody else uses except Kuroha's grey silence. Suzume's Gatefall now gathers lightning on the falchions, while Sora drives lightning along the floor and Vorr pulls it down from a cloud. No change needed.
- **Frost across tide and storm Wardens.** Ruri (tide), Raika (storm, frost kit), Shizuku (tide) and Fuyuka (tide) all use frost or cold. Staging stays distinct: Ruri drops a crown of frost, Raika spreads stillness from a rooted stance, Shizuku's ribbons freeze into a glacier line, Fuyuka shoots frost arrows. Raika's frost gets a faint yellow-white glint to set it apart.
- **Fire on Hotaru, Tamao, Kotone and Renka.** Each keeps its own signature: fireflies, paw-print dashes, flame-gold arc, magenta flame snip.
- **Void on Shirase and Tsubaki.** Shirase's crimson cuts gain a void-violet edge; Tsubaki's chain circle glows dark violet. Different weapons and staging.
- The table still has 44 rows, and no two share a stance silhouette, signature move or ult hook.

## Forge FX gaps (proposed new effects for Veilforge-Attacks)
chain-wrap bind (Vorr), chain stitch line (Kaien), golden chain arc (Tsubaki), anchor splash and ink tentacle (Kairi), steam burst and vent puff (Tetsu), wind boomerang trail (Tsubame), muzzle flash and raven feather burst (Shiden), frozen rain drops (Jin), ink line trail (Toma), glass vial pop (Seiran), shield bash flash (Hinata), golden sound rings (Rin; Kotone no longer uses sound rings), snip flash (Renka), water ribbon trail (Shizuku), gold feather burst (Suzume), frost crown (Ruri), fire orb projectile (Hiiro), paw-print hit spark (Tamao), splitting thorn arrow (Wakaba), aurora claw trail (Saeka).

## Judgement calls and open items
- **Gin Nekomata and Sumire Hai are not in veilforge-game.** HANDOFF task 4 and ART-REQUESTS still ask for their sheets to be redone with greatswords; Raf decided they keep the revamp weapons (Gin a cleaver, Sumire a scythe). Their names stay (proposed). 4 names in total.
- **Placeholder names in the live code.** The 16 held fighters have placeholder names in veilforge-game (Reika, Kagari, Akemi and so on). ART-REQUESTS says Kasting's names win, so this file uses the folder slugs and Kasting names, with the live id in each header.
- **Live weapon names vs design art.** Some live signature weapon names don't match the design: Tsubame "Errand Spear" (design: two boomerang blades), Inaho "Breakfast Knife" (arming sword), Kotone "Gold Leaf" (broadsword and buckler), Suzume "West Road Slab" (two falchions), Raika "Silence Staff" (lightning staff-spear), Yoru "Midnight Post" (bastard sword). Motion follows the design art. Raf or Claude may want to align the names.
- **Raika pairs her live kit (frost and silence) with her tracker element (storm).** Raf chose both. Flagged for Claude to check that the kit works with storm.
- **Elements now follow Kasting's tracker** (Raf, 17 Dec). The live data.js still has the old elements for the 12 mismatched characters until Claude changes them.
- **Ruri's live kit is a frost Warden** (Coronation of Frost), not a star sorceress. Her constellation motif is dropped from skills and ult.
- **Shizuku's design changed in batch 7** to an ice-crystal sword with water ribbons. Her stance and basics were reworked to match.
- **Kotone's look changed in batch 7** to jet-black twin tails. Her stance is unchanged.
- **HANDOFF still describes the old story** (Soren Hale, Vesper, Caldera). START-HERE says the new story replaces it. This doesn't affect moves.
