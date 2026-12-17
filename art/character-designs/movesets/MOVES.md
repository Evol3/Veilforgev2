# Veilforge move bible

Motion's design bible for how every playable character moves in battle: 44 characters (35 in art/character-designs/cast-revamp/ and 9 in art/character-designs/variety-sprites/). It is a design document only. No sheets yet. Frame size, frame counts, fps, file naming and manifests come from SPEC.md, which Gamer is writing. This file does not set any of those, and where a beat needs a SPEC decision it says so.

Core rule: no two characters move alike. Each entry gives a stance silhouette, idle personality, weapon handling, 2-3 basic attack styles, choreography for every real skill, and ult staging (cut-in, charge, release, finisher). The table at the end checks stance, signature move and ult hook across all 44.

## Sources and naming
- **Roster (19 units)**: element, role and the legacy skill come from src/game/data.ts. For the 5 kit units (nyxara, kael, seraphine, vorr, mira), the strike, skill and ult come from src/game/kits.ts, including its "motion" lines, which this doc follows. Ult names for the other roster units are their Veil Art names from docs/story/bible.md where one exists.
- **The 16 named banner women and the 9 variety designs are not in the game data.** Element and role come from docs/casting/roster-tracker.md, and personality from docs/casting/review.md. The ult names for Beniko, Emiri, Hotaru, Mao, Mio, Renka and Shirase are the skill_name of their existing Forge FX signature effects. **Every other name marked (proposed) is a working name for Raf to approve** before anyone puts it in data.ts.
- Names follow the current folders and data. The pending renames in docs/casting/review.md (Jin Amaya, Wataru Hosen for Kaien, Aoi Hibiki, Renka Sekiyo, Sora Ikazuchi, Hagane Ceniza for Gin) have not been applied here.
- Looks follow each character's design.png and the tables in the cast-revamp and variety-sprites READMEs.

## Anchor and framing compatibility (Stagehand)
- Current sheets: 298x201 cells, feet 4 px above the bottom edge, pivot from art/presentation/framing/framing.json (revamp.<id>.pivot_px). Characters face right, and enemies are mirrored around the pivot (issue #4).
- Every ground move keeps the feet pivot on the ground line. **Airborne beats** (marked AIR) keep the pivot fixed and move the body up inside the cell, or need a stage-level offset. SPEC decides which.
- **Wide-reach weapons** (marked REACH) such as chains, the anchor, the odachi and the whip-sword go past a 298 px cell at full extension. SPEC needs to choose wider cells, or the weapon tip can be drawn as a separate FX layer.
- Dashes across the platform (marked DASH) are a stage translation done by the engine (the existing rush/hop). The sprite plays in place.

## Forge FX sync notation (for Echo)
"fx-id @ beat (hits fN)": the beat is the character beat the effect starts on. fN are the hit frames from that effect's meta.json sync.hits in Evol3/Veilforge-Attacks (0-based), which is where Echo puts the SFX transients. **(gap)** means no Forge FX effect fits yet, and a new one is proposed, listed at the end.

Ult cut-in standard for every ult: a full-width diagonal band, a bust close-up of the character with a personal gesture (written per character), the ult name, and a 0.5-0.8 s hold. Then charge, release and finisher in battle view. charge-up (hits f6) plays under any charge unless a character-specific charge is listed.

---

## Roster (src/game/data.ts)

### nyxara: Nyxara Mikazuki (eclipse, void, Finisher). Crescent-moon sword
- **Stance and idle:** tall and almost motionless. The crescent sword is held reversed along her right forearm, so the blade curls behind her like a second moon. Weight is on the back foot and the chin is level. The idle is the stillest in the cast: only the floor-length hair and the slit skirt drift, and she blinks slowly once per loop. She never fidgets.
- **Weapon handling:** reverse grip at rest, and it flips to a forward grip only at the moment of the cut. The blade never swings wide. It is drawn in short lunar arcs close to the body.
- **Basics:** (A) **Crescent Step** (kit strike): one glide on the lead foot, the grip flips, one cut, and back to stillness. (B) Waning cut: a backhand reverse-grip slash without stepping, so the arc reads as a thin moon. (C) Eclipse thrust: the crescent tip hooks forward, and she pulls back through the target.
- **Skill: Veil Cross** (kit skill; DASH): she sinks, then crosses the platform as a violet afterimage and cuts on the way through. She ends behind the target with her back to it, and the cut shows one beat later.
- **Legacy data.ts skill: Moonfall** is the same move as her ult (see below).
- **Ult: Moonfall** (kit ult; bible Veil Art: Dead Moon). Cut-in: violet eye, the crescent hairpin catching light, and she says the target's name without moving her lips. Charge (AIR): she leaves the ground straight up, with no crouch and no effort. She hangs at the apex as a silhouette against a rising dead moon, the sword held above her head as the moon's edge. Release: she falls as one crescent arc onto the named target. Finisher: she lands on one knee, the arc closes behind her like an eyelid, and she rises with her back to the enemy.
- **FX:** moonhunt-eclipse-charge @ charge (no hits; SFX swell), moonfall @ release (hits f3, f4, f5), void-rift @ Veil Cross exit (hits f2, f3), critical-hit-flash @ Moonfall crit (hits f2), hit-spark @ Crescent Step contact (hits f1). Ambient: rift-mote in idle (eclipse aura).

### kael: Homura Infernum (eclipse, flame, Vanguard). Flame greatsword in the right hand, dragon left arm
- **Stance and idle:** wide showboat stance, chest out. The greatsword rests on his right shoulder, and the dragon arm hangs low with its claws flexing and smoking. The idle is loud: he rolls the shoulder, the sword bounces once on it, the ember cape snaps, and every second loop he grins and thumps his chest with the dragon fist.
- **Weapon handling:** the sword is mostly a prop for posing. The real weapon is the dragon arm. The sword swings only in big committed arcs.
- **Basics:** (A) **Cinder Hook** (kit strike): a short step and a dragon-arm hook with an ember spray from the knuckles. (B) Shoulder drop: the sword falls straight off his shoulder in a heavy chop. (C) Royal backhand: a dragon-claw rake out wide, then he poses.
- **Skill: Throne Arc** (kit skill; legacy data.ts skill **Ember Throne**): he plants his feet, drags the greatsword through a wide 270-degree lava arc from the floor over his head, and ends with the sword planted like a throne he leans on.
- **Ult: Dragonwake** (kit ult; bible Veil Art: Dragonheat Ascension). Cut-in: a roaring close-up, the crown flaring and the dragon eye opening on his arm. Charge (AIR): each Heat stack lights a ring on the arm (1-3), and a pillar of flame lifts him. Release: he slams the dragon arm down into the ground, and a dragon-head eruption bursts under the target. Finisher: he stands up out of the fire, sword back on his shoulder, and points at the enemy.
- **FX:** buff-power-up @ charge (no hits), dragonwake @ release (hits f2, f4), fire-burst @ Cinder Hook contact (hits f1), atk-up loop while buffed, burn loop for Heat stacks, heavy-impact-burst @ shoulder drop contact (hits f1). Ambient: ember-mote.

### seraphine: Seraphine Shion (eclipse, bloom, Warden). Giant golden quill-pen staff
- **Stance and idle:** upright scholar. The quill staff is held vertical like a pen, nib down. A floating ledger page hovers at her left hand. In the idle she writes small notes in the air with the nib (glyphs fade), and adjusts her round glasses with one finger every second loop.
- **Weapon handling:** the nib is the business end. Every attack is a writing stroke (jab, underline, cross-out), and there are no sweeping club swings.
- **Basics:** (A) **Ink Prick** (kit strike): a short needle jab that barely marks the stone. (B) Underline: a horizontal stroke that leaves a green ink line under the target, which then snaps. (C) Full stop: three quick dotting taps and a final firm dot.
- **Skill: Cross Out** (kit skill; legacy data.ts skill **Margin Note**; DASH): she steps through and writes a large X across the target's guard. The ink X lingers, then flakes away (the guard break). A margin-note glyph floats to her and mends her.
- **Ult: Unwritten End** (kit ult; bible Veil Art: Unwritten Deaths). Cut-in: her glasses glint, lips moving mid-citation. Charge: the ledger opens to full size, pages spiral around her, and she lifts the needle. Release: she writes the ending in the air in large calligraphy, the words drop onto the target, and the blow lands as written. Finisher: she closes the book with one finger, ink-tipped petals fall over every ally (the mend), and she bows slightly.
- **FX:** unwritten-end @ release (hits f3), ink-petal loop in idle and finisher, heal-sparkle @ the mend after the skill and the ult (hits f3), guard-break loop after Cross Out, hit-spark @ Ink Prick contact (hits f1), radiant-beam optional @ words landing (hits f2, f3, f4).

### vorr: Vorr (eclipse, storm, Bulwark). Iron chain flail with lightning
- **Stance and idle:** huge and hunched forward. Broken chain is wrapped round both forearms, and the flail head rests on the ground beside his foot. The idle is slow, deep breathing (the chest rises over a long count) while lightning crawls along the links. Once per loop he looks down gently, as if checking for something small.
- **Weapon handling:** he never twirls the flail for show. The chain moves only with purpose, in short snaps or his signature: **he travels along the chain to reach a target.**
- **Basics:** (A) **Chain Tap** (kit strike): one step, and a flat snap of the chain across (REACH). (B) Forearm hammer: a chain-wrapped forearm drops like a club. (C) Ground drag: he drags the flail head in an arc along the floor and sparks trail.
- **Skill: Bind the Name** (kit skill; DASH, REACH): he throws the flail, it wraps the target, and the chain pulls him into them (he slides with his feet planted). He finishes braced, shoulder into the enemy.
- **Legacy data.ts skill: Star Chain** is the same name as his ult.
- **Ult: Star Chain** (kit ult; bible Veil Art: Thunder Without a Name). Cut-in: the oni horns lit from below, storm in his eyes, saying nothing. Charge (AIR): he hurls the chain straight up into a storm cloud, it catches, and **the storm hauls him off the platform** by his own chain. Release: he comes down with the chain and the lightning together, like a falling link of sky. Finisher: he kneels braced, links clatter round him, and the lightning settles into his arms (Brace 2).
- **FX:** star-chain @ release (hits f3, f4), lightning-strike @ the chain catching the cloud (hits f2, f4), heavy-impact-burst @ forearm hammer (hits f1), hit-spark @ Chain Tap contact (hits f1), guard-break loop after Bind the Name. (gap) chain-wrap bind effect.

### mira: Mizuki (nova, tide, Duelist). Slim silver rapier with a coral guard
- **Stance and idle:** classical fencing line, side-on, rapier en garde, free hand raised behind her head, on the balls of her feet. The idle **rolls with a ship's deck**: a slow pitch of the upper body while the ankles stay planted, so the anchor holds. The blade tip makes small circles.
- **Weapon handling:** point work only, with no slashing arcs. Every hit is a thrust or a flick off the point, and she recovers to guard after each.
- **Basics:** (A) **Tide Feint** (kit strike): a half-step, a feint high, then a thrust low that leaves the riptide mark. (B) Balestra: a small hop forward, then a lunge. (C) Circle parry: the blade circles, binds and ripostes.
- **Skill: Black Lunge** (kit skill; DASH): a full fleche across the platform, sword arm extended, with a dark water trail behind her. She stops point-first.
- **Legacy data.ts skill: Coral Waltz**: three waltz steps in 3/4 rhythm around the target, then one riposte. No flourish.
- **Ult: Third Tide** (kit ult). Cut-in: a rapier salute to her face, the guard touching her lips. Charge: water rises round her ankles and three ghost wakes line up behind her. Release: three cuts in the space of one step, each from a different wake. Finisher: she lands on the back foot and turns away, and a wave breaks behind her over the target.
- **FX:** third-tide @ release (hits f1, f2, f3), riptide-mark loop on the target after Tide Feint and Black Lunge, hit-spark @ basics (hits f1). Ambient: rain fits her sunk-deck stages.

### rook: Shiden (nova, storm, Marksman). Very long antique rifle with a bayonet
- **Stance and idle:** standing tall, the rifle held vertical at his side like a pilgrim's staff, the raven mantle closed like folded wings, scarf up. In the idle the mantle feathers ruffle in the wind, and he tips his head to read the sky.
- **Weapon handling:** a deliberate musketeer. Every shot is a measured shoulder, and his melee uses the bayonet and the stock, never a hip fire spray.
- **Basics:** (A) Standing shot: the rifle snaps to his shoulder, fires, and the recoil rocks the mantle. (B) Bayonet lunge: a short thrust with the rifle held low. (C) Stock sweep: a butt-stroke turn.
- **Skill: Ash Line**: he drops to one knee and **the mantle spreads like wings** to steady him. There is a long, still aim hold, then one shot: a straight line of grey ash and lightning through cover.
- **Ult: Last Feather** (proposed): Cut-in: a yellow eye through the iron sights, the scarf pulled down. Charge: raven feathers whirl up and form a barrel-length corridor, and he holds his breath (everything holds). Release: one shot, and the recoil slides him back a full step. Finisher: a single black feather lands on the hot barrel, and he lowers the rifle and looks away.
- **FX:** ash-line @ shot (hits f2), lightning-strike @ ult impact (hits f2, f4), critical-hit-flash @ ult (hits f2), hit-spark @ bayonet and stock (hits f1). (gap) muzzle flash and raven feather burst.

### lunette: Kohaku (nova, bloom, Skirmisher). Two red ribbon war fans with blade edges
- **Stance and idle:** hip cocked. One fan is open and hides her lower face, the other closed and resting on her shoulder, and the nine tails fan out behind her. In the idle **the tails sway one after another** like a wave, her bells jingle, and she winks over the fan.
- **Weapon handling:** a dancer. The fans open and close on the beat, the edges cut when open, and the ribbons trail every movement.
- **Basics:** (A) Fan flick: snap open, cut, snap shut. (B) Turning pair: a spin with both fans open in a double arc. (C) Tail feint: the tails sweep one way and the fan comes from the other side.
- **Skill: Ribbon Theft**: ribbons lash out from the fans, snatch a glowing red mote from the target and reel it back. She tucks it into her sleeve and pats it (the heal).
- **Ult: Nine-Tail Encore** (bible Veil Art). Cut-in: a wink, the fan just lowering. Charge: a short stage dance, with each tail lighting on its own count from one to nine. Release: nine ribbon strikes, one for each tail, from a spinning fan dance. Finisher: a curtain-call bow, the fans closing in front of her like stage curtains.
- **FX:** ribbon-theft @ skill snatch (hits f3), heal-sparkle @ the sleeve pat (hits f3), nature-thorn-bloom @ ult release (hits f2), double-x-slash @ turning pair (hits f1, f2), hit-spark @ fan flick (hits f1). Ambient: ink-petal (petals) or festival-lantern-sparks on festival stages.

### jin: Jin Kurogane (nova, flame, Duelist). Two katanas, never sheathed
- **Stance and idle:** both katanas hang point-down at his sides, loose in his grip. The kasa brim is low and the rain veil hides his eyes. Rain drips off both blade tips. The idle has no motion except the drips and a slow tilt of the hat brim. **The blades are never sheathed, so there is no iaido.**
- **Weapon handling:** "draws" from the resting point-down position: the blades rise from the hang to the cut in one motion, then drop back to the hang.
- **Basics:** (A) Rising pair: both blades come up from the hang in a V. (B) Alternating cuts: right, left, right while walking in. (C) Turning cut: a spin with the blades held out like a waterwheel.
- **Skill: Rain Cut**: two draws. The second blade arrives before the first is seen: one smear frame shows both arcs, then he is back at the hang. The rain is cut in a line.
- **Ult: Gate in the Rain** (proposed): Cut-in: eyes visible for once beneath the lifted veil. Charge: the rain freezes in mid-air across the stage. Release: he walks through the frozen drops, cutting each one, and every cut drop becomes a red line on the target. Finisher: the rain starts again, he returns to the hang, and the target's guard splits a beat late.
- **FX:** rain-cut @ skill (hits f1, f2), sword-slash-arc @ basics (hits f2), double-x-slash @ rising pair (hits f1, f2), fire-burst @ the ult's last cut (hits f1). Ambient: rain (stage loop) in his idle zone, plus (gap) frozen rain drops.

### halden: Garan (nova, bloom, Warden). Stone fists and orbiting prayer beads
- **Stance and idle:** deep horse stance with palms pressed together, and the giant beads orbit him in a slow tilted ellipse. In the idle the green cracks glow as he breathes and the beads pass behind and in front of him (draw order changes per frame). He is the only character with an orbit system.
- **Weapon handling:** the beads move like planets. He directs them with open-palm gestures and hits with stone palms, never fists clenched in anger.
- **Basics:** (A) Palm strike: one step and a straight open palm, with stone dust. (B) Bead fling: a palm pushes one bead out of orbit into the target, and it boomerangs back into orbit. (C) Temple stomp: one foot lifts slowly and comes down in a ground shockwave.
- **Skill: Planet Bead**: he lifts one bead overhead, it swells into a small green world, and its light washes over the line (heal and steady). It shrinks back into the orbit.
- **Ult: Walking Shrine** (proposed): Cut-in: closed eyes, then the cracks across his face flare green. Charge: he sits into lotus and the beads widen into planetary rings around him (AIR: he floats a hand's width, pivot unchanged). Release: the rings tighten, and every bead strikes in turn like a rosary being counted. Finisher: he stands, bows, and the beads return to a calm orbit.
- **FX:** planet-bead @ skill (hits f3, f4), heal-sparkle @ heal (hits f3), heavy-impact-burst @ temple stomp (hits f1), holy-pillar @ ult release (hits f2), hit-spark @ palm (hits f1).

### brine: Kairi (blaze, tide, Vanguard). Giant iron ship anchor on a chain
- **Stance and idle:** wide sea legs, hip cocked, the anchor over one shoulder and the chain wrapped round her fist. In the idle the kraken tattoo's tentacles shift across her skin, she rolls her neck, and she bounces the anchor's weight off her shoulder.
- **Weapon handling:** a pendulum. The anchor always swings on its chain like a weight on a rope and lands in drops, not slashes. **Her signature: dropping anchor.**
- **Basics:** (A) Drop anchor: the anchor swings up off her shoulder and comes straight down (REACH, heavy). (B) Pendulum: a low swing of the anchor on the chain through the target and back. (C) Chain backhand: a whip of loose chain.
- **Skill: Kraken Wake**: a tentacle peels off her arm for one ugly second, smashes the target and snaps back into ink on her skin. She shakes her arm out.
- **Ult: Share's Due** (bible Veil Art). Cut-in: a crooked grin, the tattoo glowing teal across her chest and arm. Charge: an ink pool spreads under her feet and the kraken rises behind her with the anchor in its tentacles. Release: the kraken and Kairi bring the anchor down together on the target, sending up a water splash. Finisher: she plants a boot on the anchor, and the kraken sinks back into her tattoo.
- **FX:** heavy-impact-burst @ drop anchor contact (hits f1), verdant-tide recoloured teal-ink @ Kraken Wake (hits f2, f3) or (gap) ink tentacle, third-tide is not used (it belongs to Mizuki). (gap) anchor splash.

### ylva: Fuyuka (blaze, tide, Marksman). Living antler longbow, frost arrows
- **Stance and idle:** **hunter's crouch**, low with one knee bent. The ice-antler crown leans forward like a stag's, and the bow is canted almost horizontal across her body. In the idle her breath fogs, frost sparkles drift, and she sniffs the air without blinking.
- **Weapon handling:** canted, fast draws from the crouch. The antler-shaped limbs double as a hooking weapon up close.
- **Basics:** (A) Canted snap shot from the crouch. (B) Antler hook: the bow limbs swing in like antlers and catch the target. (C) Kneeling point-blank: a full kneel and a slow draw.
- **Skill: Antler Shot**: she rises to full height for the only time, frost crawls up the arrow as she draws, and the shaft finds the gap and shatters into frost.
- **Ult: Winter Remembers** (proposed): Cut-in: pale eyes, the antlers rimed in frost. Charge: a white stag spirit forms from her breath. Release: the stag charges through the target with her arrow riding inside its chest. Finisher: the stag breaks into snow, and she returns to the crouch.
- **FX:** spirit-arrow recoloured ice @ arrow flight (loop during flight), ice-shard-burst @ Antler Shot impact (hits f2), frozen loop on the target after the ult, snowflake ambient in idle.

### ivyne: Seiran (blaze, void, Warden). Long syringe lance with a glowing green serum barrel
- **Stance and idle:** clinical. The lance is held vertical, the barrel at eye height, the beak mask pushed up on her head. In the idle she flicks the glass barrel with a fingernail to clear a bubble, checks the dose against the light, and taps a vial on her belt.
- **Weapon handling:** a medical instrument. Every attack is measured: precise stabs, one dose at a time.
- **Basics:** (A) Injection: a precise lunge and a stab, then she presses the plunger (a pulse of green). (B) Barrel sweep: the lance swings flat and green droplets spray. (C) Vial toss: she throws a glass vial underhand and it pops.
- **Skill: Green Measure**: she sets the dose with one click of the plunger ring, makes a precise cut, and the target sways, unsteady.
- **Ult: The Last Dose** (proposed): Cut-in: **the beak mask snaps down over her face**, with green glass eyes. Charge: the barrel fills to bright green and bubbles. Release: she drives the lance into the ground, and the serum spreads as a green crack network under the enemies. Finisher: she pulls the lance free, lifts the mask and looks at the empty barrel.
- **FX:** nature-thorn-bloom recoloured toxic green @ the ult crack network (hits f2), debuff-curse @ Green Measure (no hits), hit-spark @ injection (hits f1), heal-sparkle on allies if healing applies. (gap) glass-shatter vial pop.

### puck: Tetsu (blaze, flame, Vanguard). Steam hammer that is also a wrench
- **Stance and idle:** he leans on the hammer, head down on the floor, both hands on the end of the handle, goggles up. In the idle he tightens a bolt on the hammer with a little wrench motion, a steam vent puffs, he wipes soot off his cheek, and he scowls.
- **Weapon handling:** steam-driven. Swings get a kick from the vent mid-arc, so there is a jolt of acceleration that no other hammer has. The wrench jaw hooks and twists.
- **Basics:** (A) Overhead with a mid-swing steam kick. (B) Wrench twist: the jaw grabs the target's guard and twists it. (C) Vent blast: he points the hammer and a steam jet shoves the target back.
- **Skill: Steam Hammer**: the piston fires. The hammer swing is propelled by a steam jet, which carries him forward a step on the momentum.
- **Ult: Workshop Saint** (proposed): Cut-in: goggles down, the pressure gauge needle hitting red. Charge: the hammer vents scream and he winds up a full body spin. Release: a steam-rocket spin, three revolutions, the last one smashing down. Finisher: he props the hammer, opens a valve, and the steam cloud clears to show him giving a thumbs-up, grudgingly.
- **FX:** heavy-impact-burst @ overhead (hits f1), fire-burst @ Steam Hammer contact (hits f1), buff-power-up @ ult charge. (gap) steam burst and vent puff.

### aoi: Aoi Ren (spark, flame, Duelist). Katana with a red academy tassel
- **Stance and idle:** textbook chudan-no-kamae: perfectly square, two-handed, the tip aimed at the enemy's throat. The idle is the giveaway: **a tiny nervous re-grip every loop, then he snaps back to a perfect form.** The tassel swings.
- **Weapon handling:** academy-precise. Every cut is a named kendo target, made from the textbook stance and returned to it.
- **Basics:** (A) Men: a straight overhead cut with a step. (B) Kote: a small fast wrist cut. (C) Do: a passing torso cut, ending in a formal zanshin pause.
- **Skill: Academy Form**: the first kata performed in full, every position held for a beat, as if being graded. It ends with a crisp return to kamae.
- **Ult: Form Zero** (bible Veil Art). Cut-in: his eyes widen with fear, then focus ("First form. First fear."). Charge: he breathes in, and for the first time **he lets the stance break.** His shoulders drop and the grip loosens. Release: one wild, un-textbook upward cut with flame trailing the tassel. Finisher: his hands shake, then he bows formally to the target.
- **FX:** sword-slash-arc @ basics (hits f2), heavy-crescent-slash recoloured red-flame @ Form Zero (hits f2), fire-burst @ Form Zero contact (hits f1), hit-spark @ kote (hits f1).

### pell: Tsubame (spark, storm, Skirmisher). Two wing-shaped boomerang blades, hawk Kaze
- **Stance and idle:** light on her toes, **arms out like wings** with a blade in each hand, and the scarf streaming. In the idle the hawk Kaze lands on her forearm, she glances at it, and it takes off again.
- **Weapon handling:** thrown. The blades leave her hands in arcs and come back, and she catches them without looking.
- **Basics:** (A) Single boomerang: a throw that curves and returns (REACH). (B) Wing spin: a spin with both blades held out. (C) Kaze strike: she points and the hawk pecks the target.
- **Skill: Hawk Dive**: she throws both blades up, Kaze stoops from off-screen above the target, the blades follow the hawk down, and she catches both.
- **Ult: Errand of the Wind** (proposed): Cut-in: Kaze's eye and hers in one panel. Charge: she sprints in a tight circle and the wind lifts her scarf into a spiral. Release: both blades and the hawk circle the target in three crossing loops. Finisher: she catches the blades and the hawk lands on her head.
- **FX:** spirit-arrow @ boomerang flight (loop), double-x-slash @ wing spin (hits f1, f2), lightning-strike @ Hawk Dive impact (hits f2, f4). (gap) wind boomerang trail.

### sable: Kuroha (eclipse, void, Finisher). Large black hook-sword, no chain
- **Stance and idle:** drooping and loose, head tilted, the hook-sword hanging hooked over one shoulder. The idle **sways to a lullaby rhythm**, slow and side to side. The stitched eye stays shut, and the torn cape barely moves.
- **Weapon handling:** the hook catches and pulls. Every attack hooks a limb or a guard and drags it. **There is never a chain, and the hook doesn't fly.**
- **Basics:** (A) Hook pull: a reach in, the hook catches, and she yanks the target off balance. (B) Silent draw: a slow cut whose smear frame shows no trail at all. (C) Shoulder drop: the sword rolls off her shoulder into a hooked chop.
- **Skill: Mute Hook**: sound rings visibly collapse inward toward the hook, the cut lands in a frame with no FX at all, then the impact shows one beat late.
- **Ult: Quiet Gate** (bible Veil Art). Cut-in: **a finger to her lips, "hush"**, the open eye half-closed. Charge: the stage desaturates to grey, and every other effect and particle freezes. Release: one hook cut through the silence. Finisher: colour and sound return all at once, and she has already turned away.
- **FX:** mute-hook @ skill (hits f3), void-rift @ ult release (hits f2, f3), critical-hit-flash @ ult (hits f2). Echo: the mute-hook skill and the Quiet Gate charge need a sound dropout, not an SFX hit.

### dren: Kaien (nova, tide, Vanguard). Chain-needle harpoon spear
- **Stance and idle:** sideways and cool. The harpoon is held reversed along his back, with a few loops of chain in the free hand. In the idle he coils and uncoils the chain round his wrist, and touches the academy mark on his neck once.
- **Weapon handling:** **he sews**. The needle goes through and the chain stitches, and **the target stays where he left it** (the opposite of Vorr, who pulls himself in).
- **Basics:** (A) Needle thrust: a short stab with the harpoon. (B) Throw and yank: the needle flies, catches and is yanked back (REACH). (C) Chain lash: a sideways whip of chain.
- **Skill: Chain Needle**: the needle goes through the guard and into the floor behind the target, and the chain pins them in place with a taut line.
- **Ult: Split Current** (bible Veil Art). Cut-in: the academy mark glowing on his neck, "Stay." Charge: the water current splits round him in two streams. Release: he stitches the target in a zigzag with the needle going back and forth (four passes). Finisher: he pulls the thread tight and the stitches close with a water snap.
- **FX:** hit-spark @ needle thrust (hits f1), guard-break loop after Chain Needle, ice-shard-burst recoloured sea-green @ Split Current close (hits f2). (gap) chain stitch line.

### toma: Toma Arata (spark, storm, Skirmisher). Compass knife and a glowing map page
- **Stance and idle:** **always reading**. The map page is held up in his left hand, the compass knife loose in his right, and his feet keep shuffling as if he is about to run. In the idle he turns the map, the compass needle spins, and he squints, then grins.
- **Weapon handling:** the map shows where to go and the knife marks the spot. The attacks are dash-bys that trace lines.
- **Basics:** (A) Dash-by: a running cut past the target. (B) Paper cut: a slap with the glowing page edge. (C) Compass flick: he throws the knife a short way and catches it on the bounce.
- **Skill: Margin Run** (DASH): he draws a line across the map with the knife tip, and the same line appears on the floor. He runs along it through the opening.
- **Ult: Ink Mile** (bible Veil Art). Cut-in: the map held up in front of his face, eyes over the top. Charge: **the map unfolds and unfolds until it is the size of the stage**, and a route draws itself. Release: he sprints the route, a full mile in one second, through the target. Finisher: he stamps an X on the spot with the knife, and the X explodes.
- **FX:** lightning-strike @ X explosion (hits f2, f4), hit-spark @ dash-by (hits f1), ink-petal accent on the map unfold. (gap) ink line trail.

### wynn: Akari (blaze, bloom, Warden). Tall staff with a big paper lantern
- **Stance and idle:** the lantern staff is planted, her other hand on her hip, and she is clearly about to scold someone. In the idle she taps her foot, trims the lantern wick, and the lantern light pulses warmly.
- **Weapon handling:** the lantern is always held up and out of harm's way. Attacks use the staff butt, and the lantern swings safely behind.
- **Basics:** (A) Bonk: a quick staff-butt tap to the head. (B) Hot flash: she opens the lantern shutter and a burst of hot light comes out. (C) Staff jab: two short jabs.
- **Skill: Mend Lamp**: she raises the lantern high, and warm light spreads and closes small tears in allies.
- **Ult: Lantern Till Morning** (bible Veil Art). Cut-in: a brisk look ("Did you eat?"), lantern raised. Charge: many small lanterns rise from her one by one. Release: the lanterns gather into a sunrise over the party (heal) and burst on the enemy line. Finisher: she lowers the staff, hand back on hip.
- **FX:** holy-pillar @ Mend Lamp (hits f2), heal-sparkle @ heals (hits f3), radiant-beam @ ult sunrise (hits f2, f3, f4), festival-lantern-sparks as the rising lanterns, hit-spark @ bonk (hits f1).

---

## Named banner women (cast-revamp, not in the game data)
Skill and ult names are (proposed) unless they come from a Forge FX signature effect, which is noted.

### beniko-ran: Beniko Ran (SSR, flame, Vanguard). Wavy flamberge
- **Stance and idle:** a **queen's guard pose**: the flamberge is planted point-down in front of her with both hands stacked on the pommel, and the long red cape billows. In the idle she lifts her chin, the cape rolls, and the wavy blade shimmers with heat.
- **Weapon handling:** ceremonial and heavy. She draws the blade out of its planted position, and the wavy edge rips (saws) rather than slices.
- **Basics:** (A) Rip cut: a pull-through draw cut, the wavy edge leaving a sawtooth flame trail. (B) Cape spin: a full turn with the cape wrapping round, ending in a horizontal cut. (C) Pommel strike: a short drive with the pommel, and she replants the sword.
- **Skill: Royal Pyre** (proposed): she plants the flamberge, and flames run along the wave pattern down into the floor and erupt under the target as a line of flame spikes.
- **Ult: Crimson Phoenix Ascension** (Forge FX name). Cut-in: the tiara gleams and she looks down past her nose. Charge (AIR): **the cape bursts into phoenix wings** and lifts her slightly. Release: one rising diagonal cut, and the phoenix flies up through the target. Finisher: feathers of flame drift down as she replants the sword in the guard pose.
- **FX:** crimson-phoenix-ascension @ release (hits f2, f4), fire-burst @ Royal Pyre (hits f1), sword-slash-arc recoloured crimson @ rip cut (hits f2), buff-power-up @ charge.

### emiri-hisui: Emiri Hisui (SSR, bloom, Duelist). Giant glowing jade crystal greatsword
- **Stance and idle:** casual and cocky. The greatsword lies flat across her shoulders behind her neck with both wrists draped over it, and her twin braids swing. In the idle she shifts her weight from hip to hip, bounces the sword once, and the jade glow pulses.
- **Weapon handling:** **a greatsword used like a fencing blade**. She is fast and precise, and the crystal **splinters into shards** that follow each cut and reform.
- **Basics:** (A) Shoulder roll: the sword rolls off her shoulders straight into a forward cut. (B) Crystal flick: a quick wrist flick, and three jade shards fly off the edge. (C) Pivot cleave: a half-spin on one foot.
- **Skill: Jade Splinter** (proposed): she taps the blade on the floor, it splits into a fan of floating crystal shards, she fences with the shard-blade (three thrusts), and it reassembles.
- **Ult: Jade Tempest Cleave** (Forge FX name). Cut-in: an orange braid whips across a green-lit grin. Charge: the shards orbit her in a tight tornado. Release: one huge cleave with the tornado wrapped round the blade. Finisher: the sword is back across her shoulders, and she shrugs.
- **FX:** jade-tempest-cleave @ release (hits f1, f3), nature-thorn-bloom @ Jade Splinter (hits f2), heavy-crescent-slash recoloured jade @ pivot cleave (hits f2).

### hinata-ori: Hinata Ori (R, bloom, Bulwark). Sunflower tower shield and short sword
- **Stance and idle:** **a fortress**. The tower shield is planted fully in front of her body and she peeks over the top rim, the short sword resting on the rim. In the idle her ponytail swings over the shield edge, she peeks left and right, and the sunflower crest gleams.
- **Weapon handling:** the shield never leaves the ground for long. The sword pokes out from behind it, and she moves the whole wall forward.
- **Basics:** (A) Shield shove: a step and a shield push. (B) Rim poke: a short sword thrust over the rim. (C) Shield slam: she lifts the shield and slams the edge down.
- **Skill: Sunward Wall** (proposed): she turns the shield's crest toward the sky, and the sunflower opens in light over the party (guard up).
- **Ult: Field of Noon** (proposed). Cut-in: she grins over the shield rim. Charge: she drives the shield into the ground and sunflowers grow in a ring round the party. Release: every flower turns to face the enemy and fires a beam of sunlight. Finisher: she pulls the shield back up and peeks over it again.
- **FX:** heavy-impact-burst @ shield slam (hits f1), holy-pillar recoloured sun-gold @ Sunward Wall (hits f2), radiant-beam @ ult release (hits f2, f3, f4). (gap) shield bash flash.

### hotaru-ame: Hotaru Ame (SSR, flame, Finisher). Glowing amber greatsword
- **Stance and idle:** **the greatsword is dragged behind her**, low, the tip resting on the ground. She stands slouched and cool in jeans and coat, one hand in a pocket. In the idle she shifts the tip on the stone and sparks come off it, and her ponytail's flame tips flicker.
- **Weapon handling:** drag, then a heave. Every attack starts from the trailing tip scraping forward, so sparks lead every swing.
- **Basics:** (A) Drag lift: the sword scrapes forward and up in a rising cut. (B) Over-the-top: a full overhead arc from behind. (C) Spark kick: she kicks the trailing blade up, and the spark shower hits.
- **Skill: Ember Drift** (proposed): she scrapes a full circle on the ground with the tip, and the line of sparks rises into fireflies that sting.
- **Ult: Firefly Rain** (Forge FX name, "Hotaru Ame: Firefly Rain"). Cut-in: amber eyes under the flaming ponytail. Charge: thousands of fireflies rise off the blade into the sky. Release: they come down as rain, and she cuts once through the falling light. Finisher: the blade back to dragging, hand in pocket again.
- **FX:** firefly-rain @ release (hits f3), fire-burst @ drag lift (hits f1), ember-mote ambient in idle.

### kotone-kin: Kotone Kin (SR, flame, Duelist). Golden broadsword and round gold buckler
- **Stance and idle:** **musical rhythm**. The buckler is held forward at chest height, the sword up and back like a hand about to pluck a string, and she bounces on a 4-count. In the idle she taps the buckler with the flat of the sword, and it chimes in rhythm.
- **Weapon handling:** the buckler is active: it parries, rings and is thrown. The sword attacks on the beat. (This is what separates her from Hinata's immovable wall.)
- **Basics:** (A) Parry-riposte: the buckler rings a parry, then a sword cut follows. (B) Strum: three quick cuts like a strummed chord. (C) Buckler punch: she punches with the round buckler.
- **Skill: Koto Chord** (proposed): she strikes the buckler with the sword, and golden sound rings stun the target, then the sword cuts on the last ring.
- **Ult: Thirteen Strings** (proposed; a koto has 13 strings). Cut-in: a gold ribbon flutters and her eyes close as if listening. Charge: thirteen golden strings stretch between her and the target. Release: she plucks through all of them in one sweeping run of cuts. Finisher: the buckler is thrown and spins back into her hand on the final note.
- **FX:** sword-slash-arc recoloured gold @ strum (hits f2), hit-spark @ parry (hits f1), critical-hit-flash @ ult finisher (hits f2). (gap) golden sound rings (shared design with Rin, but Kotone's are flat chord lines and Rin's are round ripples).

### mao-enka: Mao Enka (SSR, void per the roster tracker, Skirmisher). Huge serrated chainsaw-tooth cleaver
- **Stance and idle:** **a rocker on stage**. The cleaver is held across her body like a guitar, one foot up on an invisible monitor speaker. In the idle she headbangs on the beat, the teeth rev for one frame, and she sticks out her tongue.
- **Weapon handling:** rev and rip. The teeth spin up before every big hit, and swings are guitar-style windmills.
- **Basics:** (A) Windmill: a full overhead circle and down. (B) Rev rip: she holds the teeth against the target, and they spin and grind. (C) Stage kick: a boot to the target, then she swings the cleaver back to the guitar position.
- **Skill: Feedback Shred** (proposed): she revs the teeth to a scream and makes a three-cut combo with sparks spraying like stage pyro.
- **Ult: Enka Ranbu: Flame-Flower Wild Dance** (Forge FX name). Cut-in: a mid-headbang shot, magenta hair flying, the cleaver overhead. Charge: stage lights in magenta come down round her. Release: a wild dance of cuts, spinning like a guitar solo. Finisher: she slides on her knees with the cleaver held up like a guitar to the crowd.
- **FX:** enka-ranbu @ release (hits f1, f2, f3), double-x-slash recoloured magenta @ Feedback Shred (hits f1, f2), heavy-impact-burst @ windmill (hits f1). Note: the element is void in the roster tracker, but the design has flame decals, so the FX are magenta, not orange.

### mio-aoba: Mio Aoba (SSR, bloom, Skirmisher). Teal leaf-shaped greatsword
- **Stance and idle:** **a crouched spring**. The leaf greatsword is held reversed along her back like a folded leaf, and she squats low and ready. In the idle leaves drift past her, her mint hair lifts in the breeze, and she rocks on her heels.
- **Weapon handling:** **she rides her own blade like a leaf on the wind**, flipping over it and surfing on it. It is the only greatsword in the cast that she stands on.
- **Basics:** (A) Leaf flip: she vaults over her planted sword and cuts on the way down (AIR, short). (B) Back draw: the sword whips off her back in a reverse arc. (C) Spin hop: two small hops, cutting each time.
- **Skill: Leafwind Glide** (proposed; DASH): she throws the sword flat, jumps onto it and surfs it through the target on a gust of leaves, then hops off and catches it.
- **Ult: Verdant Tide Breaker** (Forge FX name). Cut-in: mint hair blown back with leaves crossing the frame. Charge: a wave of leaves rises behind her. Release: she surfs the leaf wave down onto the target on her blade, then breaks it with a cut. Finisher: she lands crouched with the sword back on her back.
- **FX:** verdant-tide @ release (hits f2, f3), nature-thorn-bloom @ Leafwind Glide impact (hits f2), ink-petal recoloured leaves ambient.

### renka-kuro: Renka Kuro (SSR+, flame, Finisher). Giant scissor blades that split into two swords
- **Stance and idle:** the scissors are closed and held vertically in front of her like shears, blades up, and her long hime-cut hair trails magenta wisps. In the idle **she snips the air slowly**, open and shut, with a small smile.
- **Weapon handling:** joined, the scissors cut by closing. Split, they work as two swords. **SNIP is her signature**: the scissors close on the target.
- **Basics:** (A) Snip: the scissors open, close on the target and snap. (B) Split pair: the blades separate and she cuts with both swords in an X. (C) Rejoin thrust: she rejoins them into a long closed point and thrusts.
- **Skill: Thread Cutter** (proposed): she splits the blades, they wrap round the target from both sides, and she rejoins them into a closing snip across the middle.
- **Ult: Ruby Lotus Severance** (Forge FX name). Cut-in: eyes over the open scissors, magenta flame wisps. Charge: the split blades spin round her like lotus petals opening. Release: a spinning dance with both blades, then one huge rejoined snip. Finisher: she shuts the scissors with a soft click and flames fall like petals.
- **FX:** ruby-lotus-severance @ release (hits f2, f3, f4), double-x-slash recoloured magenta-ruby @ split pair (hits f1, f2), fire-burst @ snip (hits f1). (gap) snip flash.

### shirase-kuren: Shirase Kuren (SSR+, void, Finisher). Extremely long crimson odachi
- **Stance and idle:** **the odachi is held high and horizontal over her head** with both hands, the blade running far past both shoulders, her head turned back over the open-back dress toward the enemy. In the idle the white streak in her hair drifts, and the blade tip barely trembles.
- **Weapon handling:** reach. Every cut uses the full length of the blade in long sweeps across the stage (REACH). She never makes a short cut.
- **Basics:** (A) Long reach: a horizontal sweep across the whole platform. (B) Descending line: an overhead drop straight down. (C) Turning draw: she spins on one heel and the blade follows a full circle.
- **Skill: Crimson Horizon** (proposed): one horizontal cut so long that it crosses the whole enemy line. The cut line hangs in the air for a beat, then lands.
- **Ult: Crimson Requiem** (Forge FX name). Cut-in: red eyes looking back over her bare shoulder. Charge: **she turns her back on the enemy and walks slowly away**. Release: behind her, a series of crimson cuts lands on the target, one per step. Finisher: she turns her head on the last step, and the odachi comes to rest over her shoulders.
- **FX:** crimson-requiem @ release (hits f1, f2, f3), heavy-crescent-slash recoloured crimson @ long reach (hits f2), void-rift @ Crimson Horizon (hits f2, f3).

### shizuku-rei: Shizuku Rei (SR, tide, Bulwark). Segmented water-whip sword
- **Stance and idle:** **the whip-sword coils round her** in a slow protective spiral of water and blade segments, from her feet to her shoulders. In the idle the coil rotates, the droplet ornaments in her hair sway, and water drips from the segments.
- **Weapon handling:** a whip that guards. The blade unspools from the coil to strike (REACH) and recoils back into the spiral.
- **Basics:** (A) Lash: the blade unspools straight out and snaps back. (B) Coil sweep: the spiral widens into a ring at ankle height. (C) Snap guard: the blade becomes rigid and she thrusts it like a sword.
- **Skill: Stillwater Coil** (proposed): the coil thickens into a water barrier dome round her (taunt and guard), then bursts outward in a ring.
- **Ult: Zero Droplet** (proposed). Cut-in: a single water droplet falls past her eye. Charge: the coil rises around her into a tall water spire. Release: the spire collapses into one long, lashing strike. Finisher: the blade coils back round her and one droplet hits the floor.
- **FX:** ice-shard-burst recoloured water @ ult release (hits f2), frozen used as water hold on the target after Stillwater Coil. (gap) water whip trail and water dome.

### sora-ao: Sora Ao (SR, storm, Duelist). Long double-edged lance-sword
- **Stance and idle:** **a sky-knight's high guard**. The lance-sword is held couched high above her shoulder pointing forward and down, her front knee raised slightly as if ready to jump. In the idle her short hair sparks, and she lifts onto her toes and settles.
- **Weapon handling:** a lance in her hands and a bolt in the air. **She is the lightning**, diving point-first.
- **Basics:** (A) Couched thrust: a straight drive from the high guard. (B) Edge sweep: she turns the lance-sword and uses the double edge to cut. (C) Hop thrust: a short jump and a downward thrust (AIR, short).
- **Skill: Skybolt Dive** (proposed; AIR): she jumps straight out of the top of the frame, and a beat later lands point-first on the target as a vertical bolt of lightning.
- **Ult: Cobalt Thunderfall** (proposed). Cut-in: silver hair lifting to show the cobalt underlayer, lightning-yellow streaks crackling. Charge: she plants the lance and lightning gathers to its point. Release: she rides the bolt up and drives back down three times in a zigzag. Finisher: she lands on one knee, the lance planted, crackling.
- **FX:** lightning-strike @ Skybolt Dive landing (hits f2, f4), sword-slash-arc recoloured cobalt @ edge sweep (hits f2), charge-up @ ult charge (hits f6).

### sumire-hai: Sumire Hai (R, tide, Warden). Curved scythe-sword
- **Stance and idle:** gentle and mournful. The scythe-sword rests behind her with the curve over her shoulder, and her long ash braid lies over her other shoulder. In the idle she touches the small violet flower in her hair, and ash drifts off the blade.
- **Weapon handling:** **a reaper who harvests hurt**. Toward enemies she cuts. Toward allies she makes a reversed reaping stroke that cuts grey ash (the wound) away from them.
- **Basics:** (A) Reaping draw: a slow, long pull cut toward herself. (B) Petal cut: a quick flick with violet petals. (C) Handle push: the shaft pushes the target back.
- **Skill: Ashen Harvest** (proposed): she turns toward the party and reaps the air over them in reverse, grey ash peels off their wounds onto her blade, and she flicks it away (heal).
- **Ult: Violet Remembrance** (proposed). Cut-in: a soft gaze and the violet hairpin in focus. Charge: ash rises from the whole party into a grey spiral round her blade. Release: one wide reap releases the ash as violet petals over the allies (big heal) while the edge cuts the enemy. Finisher: she plants the handle, head bowed.
- **FX:** heal-sparkle @ Ashen Harvest (hits f3), ink-petal recoloured violet @ ult release, sword-slash-arc recoloured grey-violet @ reaping draw (hits f2).

### suzume-kogane: Suzume Kogane (SR, storm, Vanguard). Two short heavy falchions
- **Stance and idle:** **a sparrow brawler**. The falchions are crossed in front of her chest, and she bounces on her toes in quick little hops. In the idle she hops twice, cocks her head like a bird, and the fur collar ruffles.
- **Weapon handling:** heavy chops from a tight guard. The falchions are swung like cleavers, short and powerful, never at full arm's length.
- **Basics:** (A) Hop chop: two hops in, then a heavy overhand chop. (B) Cross shear: the crossed blades open outward across the target. (C) Pommel jab: a quick jab with the butt of one falchion.
- **Skill: Sparrow Flurry** (proposed): three quick hops, a chop on each landing, and the last a double chop with sparks.
- **Ult: Gold Sparrow Storm** (proposed). Cut-in: the sparrow feather clip and a cheeky grin. Charge: storm wind pulls golden feathers round her. Release: she darts back and forth through the target in a flock of feather afterimages, chopping. Finisher: she lands crossed-guard and hops once.
- **FX:** heavy-impact-burst @ hop chop (hits f1), double-x-slash @ cross shear (hits f1, f2), lightning-strike @ ult finisher (hits f2, f4). (gap) gold feather burst.

### yoru-shiro: Yoru Shiro (SR, storm, Vanguard). Black bastard sword with a silver moon engraving
- **Stance and idle:** cool. The bastard sword is held in one hand, pointing down and slightly out, the other hand in her coat pocket, and the midnight coat flaring. In the idle she flicks her long fringe out of her eyes, and the silver moon on the blade gleams. There is no crescent motif in the motion (that belongs to Nyxara).
- **Weapon handling:** **half-swording**. She grips the blade itself with her gloved free hand for thrusts and binds, and flips the sword to strike with the crossguard (a murder-stroke).
- **Basics:** (A) One-hand cut from the pocket stance. (B) Half-sword thrust: a hand on the blade and a short armoured thrust. (C) Murder-stroke: she flips the sword and hammers with the crossguard.
- **Skill: Midnight Bind** (proposed): she binds the enemy guard with a half-sword, twists it open, and lightning runs from the blade into the gap.
- **Ult: Thunder at Midnight** (proposed). Cut-in: the fringe lifting off a cold eye, silver buckles gleaming. Charge: the stage goes black. Release: lightning flashes show her in three different places in three frames, cutting each time. Finisher: light returns, and she is back with her hand in her pocket.
- **FX:** lightning-strike @ Midnight Bind and each ult flash (hits f2, f4), heavy-impact-burst @ murder-stroke (hits f1), sword-slash-arc @ one-hand cut (hits f2).

### himari-rosa: Himari Rosa (SR, bloom, Bulwark). White winged greatsword
- **Stance and idle:** the greatsword is held vertical in front of her, both hands on the hilt at chin height, and the **wings on the blade spread like a shield**. Her pink braids hang down. In the idle the blade wings flex slowly like breathing, and rose petals drift. (Gamer's audit notes the sword floats beside her in the current idle. In this motion the sword is always held.)
- **Weapon handling:** the blade is a shield first. The wings open to guard and fold to cut.
- **Basics:** (A) Wing guard bash: the wings open and she shoves. (B) Folding cut: the wings fold and she cuts downward. (C) Kneeling thrust: she drops to one knee and thrusts.
- **Skill: Rose Aegis** (proposed): the blade wings open wide, light-wings unfold behind her, and they shelter the party (guard up).
- **Ult: Paladin's Bloom** (proposed). Cut-in: the rose emblem on her chest glowing, eyes determined. Charge: the blade wings grow into huge angel wings of rose light behind her. Release: she brings the sword down and a pillar of rose light falls on the target. Finisher: petals fall, and the wings fold back into the blade.
- **FX:** holy-pillar @ ult release (hits f2), heal-sparkle @ Rose Aegis (hits f3), radiant-beam optional @ wing flash (hits f2, f3, f4), heavy-crescent-slash recoloured white-pink @ folding cut (hits f2).

### gin-nekomata: Gin Nekomata (SR, void, Bulwark). Claw gauntlets and a big rough cleaver
- **Stance and idle:** **a lazy, heavy cat**. She crouches low on bent knees, the cleaver resting across her thighs, claws out in front, and her two tails curled. In the idle she yawns, stretches an arm, and the tails twitch. **The cleaver is always visible** (Gamer's audit notes the current idle frames lose it).
- **Weapon handling:** a butcher. The cleaver chops in short, heavy drops, and the claws swipe. When provoked, her fur puffs.
- **Basics:** (A) Butcher chop: a downward cleaver drop. (B) Claw swat: a lazy swipe. (C) Pounce: a short hop onto the target and a chop.
- **Skill: Hiss of Two Tails** (proposed): **her fur puffs up and the two tails light with ghost-fire** in a hiss that taunts the enemy (draw aggro, guard up).
- **Ult: Nine Lives Butcher** (proposed). Cut-in: her one visible eye slits, fangs bared. Charge: two ghost-fire cats peel off her tails. Release: she and both ghost cats pounce on the target together, cleaver first. Finisher: she licks a claw and sits back down.
- **FX:** double-x-slash @ claw swat (hits f1, f2), heavy-impact-burst @ butcher chop (hits f1), void-rift recoloured ghost-violet @ ult release (hits f2, f3), debuff-curse @ Hiss taunt (no hits).

---

## Variety sprites (variety-sprites, not in the game data)

### ruri-caelestis: Ruri Caelestis (SSR+, tide, Finisher AoE). Star-sapphire crystal staff
- **Stance and idle:** **floating a hand's width above the ground** (AIR: the pivot stays on the ground line, so the hover is drawn inside the cell, with a fixed shadow under her). The staff is held diagonally, and her eyes are closed. In the idle blue star sigils orbit slowly, and her hair and fur stole drift as if underwater.
- **Weapon handling:** **she joins stars into constellations**. The staff tip touches points in the air, and lines of light connect them. She never swings it.
- **Basics:** (A) Star touch: she taps one star, and it falls on the target. (B) Line draw: she connects two stars and the line strikes. (C) Sapphire pulse: a ring from the staff head.
- **Skill: Constellation Draw** (proposed): she touches five points in the air, they connect into a constellation over the enemies, and it lights and hits all of them.
- **Ult: Heavenfall Chart** (proposed). Cut-in: her eyes open, with a star reflected in each. Charge: the whole sky fills with a star chart as she raises the staff. Release: a starfall sweep across all enemies. Finisher: she lowers the staff, closes her eyes and drifts back to a hover.
- **FX:** charge-up @ ult charge (hits f6), lightning-strike recoloured sapphire @ star impacts (hits f2, f4), radiant-beam recoloured blue @ release (hits f2, f3, f4). (gap) constellation lines and starfall (also flagged in the roster tracker as missing from her sprite).

### hiiro-favilla: Hiiro Favilla (SSR, flame, Marksman burn). Burning grimoire and fire orbs
- **Stance and idle:** the book is open in her left hand and **she reads while she fights**. Fire orbs orbit her right hand. In the idle she flips a page, embers rise, and she glances over the book at the enemy, unimpressed.
- **Weapon handling:** she annotates, then fires. The right hand flicks orbs like a teacher marking papers, and the book snaps shut for a burst.
- **Basics:** (A) Orb flick: a flick of the wrist sends one orb. (B) Margin mark: she flicks three orbs in a tick-mark pattern. (C) Snap shut: she claps the book shut, and a burst of flame hits in front of her.
- **Skill: Red Ink Correction** (proposed): she points at the target, the orbs circle it, and the book snaps shut, setting off the burn.
- **Ult: Ember Folio** (proposed). Cut-in: she lowers the book to show a smug look. Charge: pages tear out of the book and hang in a firing line in the air. Release: every page ignites and fires as a fire bolt in sequence. Finisher: the pages fly back into the book and she snaps it shut.
- **FX:** fire-burst @ snap shut (hits f1), burn loop on the target, ember-mote in idle. (gap) fire orb projectile. Note: the casting rule is no purple and no Seraphine-style ink, so her pages burn orange-gold.

### tsubaki-catenata: Tsubaki Catenata (SSR+, void, debuffer/bleed). Knife on a long gold chain and a second knife
- **Stance and idle:** **a tea-ceremony posture**: upright, knees together, the chain draped across her body like a sash, the second knife held between two fingers like a teacup. In the idle she **spins the chain-knife in a slow, graceful figure-eight**, and her wine-red ponytail sways.
- **Weapon handling:** she ties people up. The chain wraps, binds and knots, the hand knife finishes, and she bows politely after each hit. (This is unlike Vorr, who pulls himself in, and Kaien, who pins.)
- **Basics:** (A) Chain arc: a wide sweep of the chain-knife (REACH). (B) Wrap and cut: the chain wraps the target's arm, she pulls them in, and the hand knife cuts. (C) Courtesy cut: a small cut, and a bow.
- **Skill: Three Knots** (proposed): the chain ties the target three different ways in three quick wraps, the knots pull tight and they bleed.
- **Ult: Camellia Tea Ceremony** (proposed). Cut-in: a polite smile over the knife held like a cup. Charge: the chain lays itself in a golden circle round the target like a tea mat. Release: the circle pulls tight, binding them, and she makes one knife cut as a camellia falls. Finisher: she bows deeply and the chain returns to her sash.
- **FX:** debuff-curse @ Three Knots (no hits), void-rift @ ult release (hits f2, f3), hit-spark @ courtesy cut (hits f1). (gap) golden chain arc. This is also the sprite review's fix: the chain is big and readable, and the slash is not a red crescent.

### tamao-zarpa: Tamao Zarpa (SR, flame, Skirmisher). Twin daggers
- **Stance and idle:** **crouched on her toes like a cat on a fence**. The daggers are held in reverse grip, and her tail is high and curling. In the idle she twirls one dagger, her tail flicks, and she eyes something shiny off-screen.
- **Weapon handling:** a thief. She dashes in and out with acrobatic back-flips, steals on contact, and leaves a paw-print spark.
- **Basics:** (A) Double dash-slash, then a back-flip out. (B) Pickpocket: a quick dagger poke that grabs something. (C) Pounce: a jump forward with a two-dagger landing.
- **Skill: Paw Swipe Heist** (proposed): she dashes behind the target, a paw-print spark goes off, and she flips back holding the stolen loot over her head.
- **Ult: Snack, Heart, Wallet** (proposed; from her casting line). Cut-in: a wink and a fang, holding a stolen fish. Charge: a crouch with the tail lashing and the eyes flaring cat-gold. Release: three dashes, stealing three things one after another. Finisher: she juggles the three stolen things and pockets them.
- **FX:** double-x-slash @ dash-slash (hits f1, f2), fire-burst small @ ult finisher (hits f1). (gap) paw-print hit spark (Raf's approved tweak).

### rin-campana: Rin Campana (SSR, storm, Warden buffs). Golden bell staff
- **Stance and idle:** the bell staff is held upright, her eyes are closed and her black cat ears twitch. In the idle **the bell sways and gives a faint golden ring**, and her ears turn toward each sound.
- **Weapon handling:** she rings rather than strikes. The staff butt hits the ground or the bell swings, and round golden sound rings ripple outward. Magic is gold, never violet.
- **Basics:** (A) Ground tap: the staff butt strikes the ground, and a ring ripples to the target. (B) Bell swing: the bell swings into the target. (C) Double chime: two rapid rings.
- **Skill: Golden Toll** (proposed): she lifts the staff and rings the bell three times, and golden rings ripple out across all allies (the buff).
- **Ult: Thousand-Bell Shrine** (proposed). Cut-in: her eyes open, gold. Charge: phantom shrine bells appear in a ring above the party. Release: every bell tolls at once, and ripples buff the party and hit the enemy line. Finisher: the bells fade, and she closes her eyes again.
- **FX:** buff-power-up @ Golden Toll (no hits), radiant-beam recoloured gold @ ult release (hits f2, f3, f4), lightning-strike recoloured gold @ bell swing (hits f2, f4). (gap) round golden sound rings.

### inaho-dorada: Inaho Dorada (SR, flame, Vanguard). One-handed arming sword
- **Stance and idle:** **leaning forward, eager**. The sword is held up beside her face, her tail wagging hard and her ears perked. In the idle her tail wags at full speed, she bounces on the spot, and she looks back at the party for approval.
- **Weapon handling:** **fetch**. Charging runs and wide swings, and she comes back proudly after each attack.
- **Basics:** (A) Charge swing: a running wide horizontal swing. (B) Pounce slash: a jump with an overhead cut. (C) Spin: a full turn with her tail following.
- **Skill: Golden Fetch** (proposed; DASH): zoomies. She charges round the target in a circle, cutting, and trots back to her spot, tail wagging.
- **Ult: Harvest Sun Rush** (proposed). Cut-in: an open-mouthed happy grin with ears up. Charge: golden rice-ear light gathers round her sword. Release: one full-speed charge with a wide flaming swing. Finisher: she skids back and stands proudly, tail wagging.
- **FX:** fire-burst @ ult release (hits f1), sword-slash-arc recoloured gold-flame @ charge swing (hits f2), hit-spark @ pounce slash (hits f1).

### wakaba-espina: Wakaba Espina (SSR, bloom, Marksman). Glowing living-vine longbow
- **Stance and idle:** **proud and upright**, nose up, the bow held fully vertical, her pale-gold hair long and loose. (This is unlike Fuyuka's hunter crouch.) In the idle vines curl along the bow, leaves drift, and she pats the bow like a pet.
- **Weapon handling:** a classical full draw to the cheek. **Her arrows split into thorns** in flight.
- **Basics:** (A) Full draw: one arrow. (B) Splitting thorn: the arrow splits into three. (C) Bow-limb whip: a vine lashes from the bow tip.
- **Skill: Thorn Volley** (proposed): she draws, and the arrow splits mid-flight into a fan of thorns that rain on the target.
- **Ult: Living Grove** (proposed). Cut-in: a cool, sidelong look over the string. Charge: she shoots one arrow into the ground in front of the enemy. Release: a thorn tree erupts from it and its branches spear the enemy line. Finisher: she lowers the bow and nods at the tree.
- **FX:** spirit-arrow recoloured green @ arrow flight (loop), nature-thorn-bloom @ ult release (hits f2), ink-petal recoloured leaves in idle. (gap) splitting thorn arrow (flagged in the roster tracker).

### raika-de-ventisca: Raika de Ventisca (SR, storm, Duelist spellblade). Lightning staff-spear
- **Stance and idle:** **rooted**: perfectly still, feet planted, the spear held vertical beside her, and her platinum hair with cyan tips lifting with static. In the idle small sparks jump along the shaft, and nothing else moves. (This is unlike Sora, who jumps.)
- **Weapon handling:** a conductor. **She never leaves her spot.** The spear thrusts and the lightning travels the rest of the way.
- **Basics:** (A) Conduit thrust: a spear thrust, and lightning runs down the shaft into the target. (B) Spin parry: the spear spins and sparks fly. (C) Butt strike: she taps the ground and a spark leaps out.
- **Skill: Thunderflower Thrust** (proposed): one thrust, and the lightning blooms like a flower on the target.
- **Ult: Blizzard of Thunder** (proposed; from de ventisca). Cut-in: she speaks, and the weather changes. Charge: she raises the spear and a yellow-white storm gathers overhead (not ice). Release: lightning comes down through the spear and out across the enemy line. Finisher: she lowers the spear and is still again.
- **FX:** lightning-strike @ conduit thrust and ult (hits f2, f4), charge-up @ ult charge (hits f6), hit-spark @ butt strike (hits f1).

### saeka-de-colmillo: Saeka de Colmillo (SSR, tide, Vanguard brawler). Aurora-teal claw gauntlets
- **Stance and idle:** **an upright boxer's stance**, claws up in a high guard, grinning, her tail swishing. In the idle she bounces, flexes her claws, and laughs. (This is unlike Gin's lazy cat crouch.)
- **Weapon handling:** a brawler. She throws claw punches in combos, and aurora trails follow every swipe.
- **Basics:** (A) Triple swipe: left, right, left with aurora trails. (B) Uppercut claw. (C) Shoulder check.
- **Skill: Aurora Fang** (proposed): a lunging triple claw swipe that ends in an uppercut, the aurora trails crossing.
- **Ult: Northern Howl** (proposed). Cut-in: a howl at the sky, the silver hair streak blowing. Charge: an aurora ripples across the sky. Release: she runs in for a claw combo while a wolf made of aurora light bites the target. Finisher: she wipes her nose with a thumb and grins ("Pup").
- **FX:** double-x-slash recoloured aurora-teal @ triple swipe (hits f1, f2), heavy-impact-burst @ uppercut (hits f1). (gap) aurora claw trail (Raf's approved tweak).

---

## Distinctness check
One row per character. I checked every pair for a shared stance silhouette, signature move or ult hook. No two rows match.

| Id | Stance silhouette | Signature move | Ult staging hook |
|---|---|---|---|
| nyxara | still, sword reversed along the forearm, blade curling behind | Crescent Step glide-cut | hangs motionless against a dead moon, falls as one crescent |
| kael | wide chest-out, greatsword on shoulder, dragon arm low | Cinder Hook dragon-arm hook | flame pillar lift, dragon-arm ground slam |
| seraphine | upright, quill staff vertical like a pen, floating page | writing strokes (Cross Out X) | writes the ending in the air in calligraphy |
| vorr | huge hunch, chain round forearms, flail on the ground | pulls himself to the target along the chain | the storm hauls him up by his own chain |
| mira | side-on fencing line, deck roll | Tide Feint point work | three wakes, three cuts, back-foot finish and wave |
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
| toma | always reading the map, shuffling feet | Margin Run line dash | map unfolds to stage size, X marks the spot |
| wynn | lantern planted, hand on hip, foot tap | staff-butt bonk, lantern held safe | lanterns rise into a sunrise |
| beniko-ran | queen's guard, flamberge planted, hands on pommel | sawtooth rip cut | cape becomes phoenix wings, rising cut |
| emiri-hisui | greatsword across shoulders, wrists draped | crystal-shard fencing | shard tornado wrapped round one cleave |
| hinata-ori | tower shield wall, peeking over the rim | rim poke from behind the wall | sunflower ring fires sunbeams |
| hotaru-ame | slouched, greatsword dragged behind, hand in pocket | sparks-first drag lift | fireflies rise and fall as rain |
| kotone-kin | buckler forward, sword back like plucking, 4-count bounce | buckler chime parry-riposte | thirteen strings plucked in one run |
| mao-enka | cleaver held like a guitar, headbang | rev-and-rip teeth | guitar-solo dance, knee slide |
| mio-aoba | crouched spring, leaf sword reversed on her back | surfs her own blade | rides a leaf wave down |
| renka-kuro | closed scissors held vertically, slow snips | SNIP close on the target | lotus blade spin, giant rejoined snip |
| shirase-kuren | odachi horizontal over her head, looking back | full-stage reach sweep | walks away while cuts land behind her |
| shizuku-rei | whip-sword coiled round her in a spiral | coil unspools and lashes | water spire collapses into one lash |
| sora-ao | sky-knight high couch, knee raised | Skybolt vertical lance dive | triple zigzag bolt ride |
| sumire-hai | mournful, scythe over shoulder, braid forward | reverse reap that harvests hurt from allies | party ash becomes violet petals |
| suzume-kogane | crossed falchions, bird hops | hop-hop-chop | feather-flock afterimage darts |
| yoru-shiro | one-hand sword pointing down, hand in pocket | half-sword murder-stroke | blackout, three lightning-flash positions |
| himari-rosa | sword vertical, blade wings spread as a shield | wing-guard bash | rose angel wings, pillar from above |
| gin-nekomata | lazy cat crouch, cleaver on thighs | fur-puff two-tail hiss taunt | ghost-fire cats pounce with her |
| ruri-caelestis | floating, staff diagonal, eyes closed | touches stars into constellations | sky-wide star chart starfall |
| hiiro-favilla | reads the open book, orbs at her fingertips | annotate then snap the book shut | torn pages line up and fire |
| tsubaki-catenata | tea-ceremony posture, chain as a sash | figure-eight chain tie and bow | chain tea mat binds, camellia cut |
| tamao-zarpa | toe crouch on a fence, tail high, reverse daggers | dash, steal, back-flip, paw spark | three-item heist and juggle |
| rin-campana | bell staff upright, eyes closed, ears twitch | round golden sound rings | ring of shrine bells tolls at once |
| inaho-dorada | eager forward lean, tail wagging | zoomies circle charge | full-speed fetch charge and proud skid |
| wakaba-espina | proud upright, vertical bow, nose up | splitting thorn arrow | arrow grows a thorn tree |
| raika-de-ventisca | rooted, spear vertical, static hair | stays put while lightning travels the shaft | storm drawn down through the spear |
| saeka-de-colmillo | upright boxer, claws high, grin | aurora triple swipe | howl, aurora wolf bite |

### Clashes found and fixed while writing
- **Chains (Vorr, Kaien, Kairi, Tsubaki, plus Kuroha's hook).** Each now uses its chain in a different way: Vorr pulls himself to the target, Kaien pins the target in place with a stitch, Kairi swings an anchor like a pendulum, and Tsubaki ties knots and bows. Kuroha's hook-sword never flies and has no chain.
- **Leaving the ground (Nyxara, Homura, Vorr, Sora).** All four had a "rise and slam" ult. Now Nyxara hangs still against a moon and falls as a crescent arc, Homura is lifted by a flame pillar and slams his arm into the ground, Vorr is dragged up by the storm on his own chain, and Sora dives point-first as a lightning bolt. Sora's dive is a skill and her ult is a zigzag. Everyone else stays on the ground.
- **Shields (Hinata, Kotone).** These match the open look clash in the AUDIT. Hinata is a planted wall that moves as one block. Kotone dances with a buckler she parries with, rings and throws. Their sound shapes differ too: Kotone makes flat chord lines and Rin makes round ripples.
- **Claws and cats (Gin, Tamao, Saeka).** Gin is a lazy, heavy butcher. Tamao is an acrobatic thief. Saeka is an upright boxer.
- **Bows (Fuyuka, Wakaba).** Fuyuka shoots from a crouch with the bow canted and also hooks with its antler limbs. Wakaba stands proud with a vertical full draw and splitting arrows.
- **Katanas (Aoi, Jin, Shirase).** Aoi is a textbook student whose form breaks in the ult. Jin holds his blades point-down, and because his lore says he never sheathes, he does no iaido. Shirase holds a long odachi overhead and cuts across the whole stage.
- **Spears and lances (Sora, Raika, Seiran, Kaien).** Sora jumps, Raika stays rooted and lets lightning travel, Seiran injects, and Kaien stitches.
- **Seven greatswords.** Each sits in a different place at rest: Homura's on his shoulder, Beniko's planted in front of her, Emiri's across her shoulders, Hotaru's dragged behind, Mio's reversed on her back (she rides it), Himari's held vertical with its wings spread, and Shirase's held overhead.
- **Moon motif.** Yoru's moves avoid crescent shapes, which belong to Nyxara.
- **Wing ults (Beniko, Himari).** These are close in theme but read apart. Beniko's cape turns into flame phoenix wings and she cuts upward. Himari grows rose-light wings and a pillar falls from above. **I flagged this pair for review** but didn't change it.
- **Stage effects.** Kuroha turns the stage grey and silent, Jin freezes the rain in place, and Yoru blacks the stage out with lightning flashes. Each changes the stage in a different way.

## Forge FX gaps (proposed new effects for Veilforge-Attacks)
chain-wrap bind (Vorr), chain stitch line (Kaien), golden chain arc (Tsubaki), anchor splash and ink tentacle (Kairi), steam burst and vent puff (Tetsu), wind boomerang trail (Tsubame), muzzle flash and raven feather burst (Shiden), frozen rain drops (Jin), ink line trail (Toma), glass vial pop (Seiran), shield bash flash (Hinata), golden sound rings, both a round version (Rin) and a flat chord version (Kotone), snip flash (Renka), water whip trail and water dome (Shizuku), gold feather burst (Suzume), constellation lines and starfall (Ruri), fire orb projectile (Hiiro), paw-print hit spark (Tamao), splitting thorn arrow (Wakaba), aurora claw trail (Saeka).

## Judgement calls and open items
- **No game data for the 25 non-roster characters.** Their skill and ult names are proposed working names, apart from the 7 that come from Forge FX signatures. Raf needs to approve them before they go into data.ts or kits.ts.
- **Ult names for the non-kit roster units.** For these I used the Veil Art names from bible.md. Seven units have no ult name anywhere (Shiden, Jin, Garan, Fuyuka, Seiran, Tetsu, Tsubame), so I proposed names for them.
- **Nyxara's names don't line up.** kits.ts calls her ult Moonfall, while the data.ts skill is also Moonfall and the bible's Veil Art is Dead Moon. I treated it as a single ult called Moonfall, with Dead Moon as the aria shown on the cut-in.
- **Legacy data.ts skills on kit units.** Homura's Ember Throne, Seraphine's Margin Note and Vorr's Star Chain are mapped onto their kit moves rather than animated as separate moves. Mizuki's Coral Waltz is different from all her kit moves, so it gets its own animation.
- **Mao Enka's element.** The roster tracker says void, but her design has flame decals, so her FX are magenta.
- **Mismatches with the bible's supporting-cast text.** The bible describes Mizuki with black hair and a teal jacket, and Shiden with black hair. The revamp designs have Mizuki with azure hair and Shiden with ash-grey hair. I followed the designs.
- **Waiting on SPEC.md.** Frame counts, fps, cell width for REACH weapons, and how AIR beats are offset all depend on Gamer's SPEC.md. This file can be updated to match once SPEC.md lands.
