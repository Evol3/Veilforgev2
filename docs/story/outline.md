# VEILFORGE: 10-Chapter Outline

> Status: **v2, decisions final (17 Dec 2026)**, revised after self-critique (see the end). By Saga. Scripts land in `chapters/cNN.md` (status in README.md). Maps to the existing chapter IDs `"1"`…`"10"`. Each chapter keeps **15 levels** (`N-1`…`N-15`) so the `StoryChapter` shape and the Chronicle reader stay valid. Level numbers below (L1–L15) are story levels. "Stage X-Y" means a **battle stage** in `data.ts` STAGES.

## Saga shape
| Act | Chapters | Beat (Save the Cat / kishōtenketsu) |
|---|---|---|
| I (ki) | 1–3 | Opening image (3:12 AM pull), catalyst (summoned), debate (bind or ask?), break into two (Academy falls, ch4) |
| IIa (shō) | 4–5 | Fun and games, B story (Nyxara), **midpoint ch5**: false victory (the way home is real) and false defeat (it costs every bond) |
| IIb (ten) | 6–7 | Reframe (the grunts are people, the Loom eats worlds), bad guys close in, **all is lost (end of ch7)** |
| III (ketsu) | 8–10 | **Dark night (ch8)**, break into three (he chooses), finale (ch10), final image mirrors the opening |

**Spine:** Itsuki's want (go home) vs. need (choose and let choose). The Sovereign is the "want" fulfilled and gone rotten. Nyxara is the "need" embodied: she can only be had by choice.

**The Forty Bells ledger** (a hidden counter, revealed in ch8; slow reveal per bible §8: unreadable flicker ch1–2, first readable numeral 5 in public at ch3, named with "/40" in ch8): a bell rings each time someone freely chooses a bond. Ch1 1 · ch2 4 · ch3 6 · ch4 10 · ch5 12 · ch6 15 · ch7 16 · ch8 18 · ch9 20 · ch10 21 → 39 → **40** (exact list in §Ledgers).

---

## Chapter 1: "The Fortieth Pull" · id `"1"` · region: *Ash Academy, Tomoshibi*
- **Purpose:** the hook. Establish Itsuki's lie, the Veil, binding, Veil Windows, the Academy cast and the Ashen Legion. Plant the cost of forced binding.
- **Enemy faction:** Ashen Legion (footsoldier, pikeman, crossbowman, skulker; the sergeant is the elite).
- **Battle stages:** Stage 1-1 *Gate Drill* (pell, aoi) · Stage 1-2 *Tetsu's Alley* (puck, aoi) · Stage 1-3 *Captain on the Dock* (brine boss, pell).
- **Featuring:** Itsuki, Toma, Tsubame, Aoi, Akari, Headmaster Amakura, Tetsu, Kairi, Kaien (cameo), Nyxara (reflection).
- **Key beats:**
  - L1 *Cold open, Tokyo 3:12 AM.* Ticket #4071 and 39 pulls without an Eclipse. His mother calls, and he declines. Pull 40: the screen whites out. **BINDER FOUND.**
  - L2 He falls into Ash Academy's courtyard mid-drill. A Veil Window opens over his head for everyone to read: *ECLIPSE (GUARANTEED) · Class: BINDER.* Silence. A whisper: "…like the Sovereign."
  - L3 **[Stage 1-1]** Aoi demands a duel to test the "Eclipse", with Tsubame as his second. Itsuki cannot fight, but [Seam Sight] lets him dodge by reading seams. Comedy, Toma cheering.
  - L4 Appraisal with Headmaster Amakura and Akari. The Headmaster wants him bound to the Academy. Akari wants him far away. Exposition through argument.
  - L5 Toma: "You're a background character too? Nice. We stick together." (bell 1, a faint chime only Itsuki hears). The Veil sky at night. The phone at 3%. He won't play the voicemails.
  - L6–L7 **[Stage 1-2]** A tear opens in Tetsu's workshop district. Aoi charges in to prove himself, and Tetsu thinks they're thieves: a three-way brawl. Itsuki calls the seam and Tetsu hammers it shut. "Is it broken? Excellent."
  - L8 Midnight. The Academy lake boils and a ship rises: *Saltwife*, pulled through by the echo of Itsuki's arrival.
  - L9 Kairi thinks the Academy kidnapped her crew. Hostages on the dock. Her kraken's grip forces Tsubame to fight for her.
  - L10 **[Stage 1-3]** Kairi boss. The company is losing.
  - L11 **Over-the-top moment:** the Headmaster shouts the rite and Itsuki, panicking, speaks the **Oath of Binding**. The kraken erupts full-size from the lake, then freezes in grey chains of light (CG).
  - L12 **Emotional turn:** Kairi, shaking: **"You didn't ask."** Her Veil Window: *Oath: BOUND (chain) · Home: SINKING.*
  - L13 The Ashen Legion night raid to seize the Binder, led by Kaien. Akari's lantern closes their tear. Kairi's kraken fights ("its share") though she hates him.
  - L14 Kaien and Akari: "Teacher." "…Kaien." He retreats: "The Sovereign sends regards. He says: *welcome home, kouhai.*"
  - L15 **Cliffhanger:** the lake reflects a moon that isn't in the sky, and a silver-haired woman inside it is watching. Ledger: *Target sighted: ??? · ECLIPSE · Oath: —.*
- **Joins:** Toma Arata, Tsubame, Akari, Kairi.
- **Comedy beats:** the duel he "wins" by tripping; Tetsu's hammer; Toma's "background character" pact.
- **Storyboard candidates:** ★ L1–L2 *the pull and the fall* (hero shot: the Veil Window over his head in the courtyard) · ★ L11 *the kraken binding* · L15 *the moon in the lake*.

## Chapter 2: "The Moonwell and the Nameless" · id `"2"` · region: *The Moonwell*
- **Purpose:** open up the Seamlands. "Home: LOST" for every summoned soul. Itsuki learns to **ask**. Introduce Kohaku, Vorr and Garan. Seed the Rimeguard (ch5) and the Onikage (ch9). Nyxara arrives.
- **Enemy factions:** Rimeguard scouts (footsoldier, crossbowman, acolyte) and the Onikage Host (ashigaru, yari, archer, brute).
- **Battle stages:** Stage 2-1 *Frost Mile* (ylva, pell) · Stage 2-2 *Lantern Market* (lunette, brine) · Stage 2-3 *The Unnamed Gate* (vorr boss).
- **Featuring:** Itsuki, Kairi, Toma, Tsubame, Akari, Fuyuka, Kohaku, Garan, Vorr, Nyxara.
- **Key beats:**
  - L1 *Cold open, Nyxara's POV* inside the dead moon, hunting: "Something rang."
  - L2 The Headmaster sends Itsuki to the Moonwell shrine to be "registered" at the oldest Veil altar (really to test whether he can open the moon gate). On the road, the Frost Mile freezes into antlers, and Rimeguard scouts ambush refugees.
  - L3 **[Stage 2-1]** Fuyuka is hunting the Rimeguard and mistakes the company, with a chained Kairi, for slavers. A Rimeguard acolyte's frost-echo of Tsubame fights beside her.
  - L4 Fuyuka reads Kairi's chain in Itsuki's shame: "Come north when you're done owning people." She leaves. (Seeds ch5.)
  - L5 Lantern Market. Kohaku is selling Name Shards, and she pickpockets **Itsuki's name**. Ledger: *Name: ———*. Nobody can remember what to call him. Akari: "Hoodie." It sticks. (Chibi gag.)
  - L6 **[Stage 2-2]** The chase. Kohaku hires Kairi with a shard "that might be your drowned bosun's". The chain tugs as Kairi fights her own Binder for a price.
  - L7 Kohaku gives the name back for "a story". Itsuki tells her about his mother, the first time he has said it aloud. She joins "for the plot" (bell 2). Ledger: *Oath: — (claim: Ōhiru)* (seed).
  - L8 Garan's shrine, tea. The old altar shows every summoned soul's Home field: **LOST, LOST, LOST.** Kairi: SINKING. Itsuki: "—". "So nobody gets to go back."
  - L9 Campfire. Itsuki asks Kairi if he can unbind her, and doesn't know how. Garan: "A mountain is just a stone that decided to stay." Garan joins (bell 3).
  - L10 A storm from Raikō. The Onikage Host pours out of the Unnamed Gate toward the village.
  - L11 Vorr holds the gate alone against the Onikage *and* the company (he thinks they serve the Sovereign).
  - L12 **[Stage 2-3]** Vorr boss. Ledger: *Name: SEALED BY CONTRACT (STORM).* Itsuki stops Kairi's finishing blow. **He doesn't bind. He asks.** Vorr's condition: "When the rain stops, let this one go home." (bell 4).
  - L13 **Over-the-top moment:** Vorr's full aria **Star Chain** chains the storm-sky with lightning and drops an Onikage brute.
  - L14 Vorr, Garan and Kohaku march with the company. Kairi, quietly: "…You asked him." "Yeah." "Noted."
  - L15 **Cliffhanger:** the Moonwell stills, the reflected moon cracks, and **Nyxara rises out of the water**, Moonfall at his throat: "Binder. I came to kill you."
- **Joins:** Kohaku, Vorr, Garan.
- **Emotional turn:** every Home reads LOST, so binding is taking someone with nowhere to return to. He starts asking.
- **Comedy beats:** the nameless chase; Vorr letting village kids climb him; Kohaku's receipts.
- **Storyboard candidates:** L5 *the stolen name* (chibi) · ★ L12–L13 *asking Vorr / Star Chain* · ★ L15 *Nyxara rises*.

## Chapter 3: "Eclipse Festival" · id `"3"` · region: *Tomoshibi, the Eclipse Festival*
- **Purpose:** the first **gold oath**. Nyxara as rival. Seraphine's book. Introduce the Voidsworn and Kuroha. Banner sync for Homura (Dragonheat Step) and Nyxara (Moonhunt). The festival set piece.
- **Enemy factions:** Voidsworn (footsoldier, skulker, acolyte) and the Ashen Legion.
- **Battle stages:** Stage 3-1 *Ink Cathedral* (seraphine, ivyne) · Stage 3-2 *Dragonheat* (kael boss, jin) · Stage 3-3 *Moonhunt* (nyxara boss).
- **Featuring:** Itsuki, Nyxara, Seraphine, Seiran, Homura, Jin, Kuroha, the full company.
- **Key beats:**
  - L1 Nyxara doesn't kill him: "You are much less than I expected. I will wait." She shadows the company in silence (running gag).
  - L2 Tomoshibi's Lantern Council plan the **Dragonheat Step**, a grand binding at the eclipse to forge a weapon against the Ashen Crown, with Itsuki as their Binder on stage. Akari is furious. Itsuki says no and is told it isn't a question.
  - L3 Ink blooms on his palm: *"Margin note: you die at the festival. — S."*
  - L4 The Ink Cathedral. Seraphine is "editing the battle before it starts". Seiran, the Cathedral's plague-warden, argues cure vs. edit with her.
  - L5 **[Stage 3-1]** Seraphine traps him "for his own good", and Seiran defends the Cathedral. He breaks out with [Seam Sight] on her ink. Unseen, she crosses out a line on page 402.
  - L6 *Fun and games:* festival stalls, Homura-banner posters, Kohaku running scams, Vorr carrying kids, Nyxara eating festival skewers with deadly seriousness. Toma and Itsuki on a bridge.
  - L7 The eclipse. The nobles force the rite through a Binder-stone tuned to Itsuki's resonance, and **Homura is summoned mid-air in a pillar of fire**, berserk: "WHO summoned me into a PARADE?"
  - L8 **[Stage 3-2]** Homura boss. Jin, the nobles' hired blade, is ordered to cut down anyone blocking the rite, which means the company.
  - L9 Itsuki walks into the fire with no rite: "I'm not chaining you. I'm asking you to stop." Homura chooses. **The first GOLD oath appears** (bell 5). Ledger: *Oath: BOUND (gold) · ???*. Jin drops his contract and swears to return when the rain calls him (bell 6).
  - L10 The eclipse tears the Veil. The Voidsworn and the Legion pour in, and Kuroha floats down. **Mute Hook drinks the festival's sound**, and chants fail.
  - L11 **[Stage 3-3]** Nyxara turns on Itsuki: "If the Sovereign takes you, I kill you now." He tries the Oath of Binding to stop her, and it **bounces off**: *Oath: binding rejected.*
  - L12 Mid-fight he shields a child from a Voidsworn skulker. She sees it, turns and fights beside him **by choice**. (No bell. She is unbound, and the ledger is honest.)
  - L13 **Over-the-top moment:** the silence. Nyxara mouths the Dead Moon aria and Homura **shouts his aria louder than silence**, and moon and fire cross under a black sun. Kuroha withdraws, amused: "There you are… both of you."
  - L14 The festival is in ruins. The nobles blame the Binder. Seraphine finds a *new* line written under the crossed-out one on page 402.
  - L15 **Cliffhanger:** the Academy's alarm bells. Ashen banners on the hills, students pinned to tears by green chain-needles, and the vault door, *the Unsealed*, open from the inside.
- **Joins:** Homura Infernum. *(Jin is met and swears to return. He joins in ch9, see revisions.)*
- **Emotional turn:** a hero chooses him, so chosen bonds are real and stronger. Nyxara can't be taken at all.
- **Comedy beats:** Nyxara's silent stalking; Homura vs. a festival banner of himself; Kohaku's "festival-limited" shards.
- **Storyboard candidates:** ★ L7 *Homura's summoning* (CG) · ★ L9 *the gold oath* · ★ L13 *the eclipse combined ult* · L11 *the oath bounces*.

## Chapter 4: "The Unsealed" · id `"4"` · region: *Ash Academy, under siege*
- **Purpose:** the fall of the Academy (break into Act II). Kaien's ghost. The Headmaster's death. Training under silence. **"There's a way back."**
- **Enemy factions:** Ashen Legion (brute, bulwark, acolyte, sergeant) and Voidsworn (bulwark, crossbowman).
- **Battle stage:** Stage 4-1 *The Quiet Gate* (dren, sable boss), plus non-stage battle levels.
- **Featuring:** Itsuki, Akari, Aoi, Kaien, Kuroha, Headmaster, Seraphine, Toma, Tetsu, Homura, Nyxara.
- **Key beats:**
  - L1 *Cold open, flashback to the Seawall Tear, three years ago* (new information): Akari closes the lantern on the Headmaster's order, and a hand reaches through the seam. Kaien's.
  - L2 The siege. Kaien's chain-needles pin students to tears so no one can step back.
  - L3 The Headmaster orders the vault defended *over the students*. Akari refuses. Itsuki chooses the students.
  - L4 **Kuroha's Quiet Gate**, a dome of silence over the Academy. No chant can be spoken. *Try-fail:* Homura screams soundlessly, and Nyxara's Moonfall fizzles.
  - L5 *Training under silence:* Seraphine shows a chant can be **written**. Toma inks arias onto map paper, and Tetsu rigs his lantern-amp to project written light (Tetsu joins, bell 7). The first attempt fails.
  - L6 Aoi faces Kaien and freezes. **The Headmaster dies shielding him.** Akari's scream makes no sound (held shot).
  - L7 In the vault, Itsuki unlocks **[Patch Note]** and rewrites his own field *Silenced → —* for ten heartbeats. *Name Integrity 92%.* The cost is visible.
  - L8 **[Stage 4-1]** Kaien and Kuroha.
  - L9 **Over-the-top moment: the Silent Aria.** Seraphine's ink, Toma's maps and Tetsu's lanterns write Homura's and Nyxara's arias across the sky in fire and moonlight letters, and the silence shatters like glass.
  - L10 Kuroha withdraws: "Little bell… you'll ring yourself hoarse." Kaien takes the Headmaster's seal-key. Itsuki holds the **Ledger of the First**.
  - L11 The Academy is lost. Akari, now acting head, orders the retreat, and the students choose to follow her and the Binder (bell 8: the students' choice).
  - L12 Aboard *Saltwife*, the Headmaster's sea-funeral. Aoi asks to join, eyes down (bell 9). Seraphine joins: "I would like to read the rest of you" (bell 10).
  - L13 The Ledger is written in **Japanese**. Only Itsuki can read it.
  - L14 *"If you're reading this, you're from home too. I'm sorry. There's a way back — north, under the Rime Throne. — Shiraishi Kanata, 1999."*
  - L15 **Cliffhanger:** the First Binder *is* the Sovereign. The phone at 3% buzzes, and for the first time he plays a voicemail: "Itsuki… it's Mum. You haven't—" Static. He turns the ship north. Nyxara watches him decide.
- **Joins:** Seraphine Shion, Aoi Ren, Tetsu.
- **Emotional turn:** loss (the Headmaster), Akari steps forward instead of back, and a door home appears.
- **Comedy beats:** the silent-training mime-off between Homura and Kohaku; Tetsu "improving" Akari's lantern.
- **Storyboard candidates:** ★ L6 *the Headmaster's death* (silent held shot) · ★ L9 *the Silent Aria* · L14–L15 *the Japanese letter and the voicemail*.

## Chapter 5: "Homeward, Frozen" · id `"5"` · region: *The Drowned Reach and the Rime Throne*
- **Purpose:** the **midpoint**. A false victory (the gate home is real and only three days have passed in Tokyo) and a false defeat (it costs every bond). The Sovereign's first appearance and his offer.
- **Enemy faction:** Rimeguard (pikeman, bulwark, brute, sergeant, acolyte). Boss: the Winter Regent (story-cast).
- **Proposed stages (new, for Claude):** 5-1 *Drowned Deck* (mira) · 5-2 *Rime March* (Rimeguard grunts) · 5-3 *The Winter Regent* (boss).
- **Featuring:** Itsuki, Kairi, Mizuki, Fuyuka, Toma, Nyxara, Homura, Tetsu, the Sovereign (projection).
- **Key beats:**
  - L1 *Saltwife* enters the Drowned Reach, a sea of ghost ships. Tetsu wants to salvage all of them.
  - L2 On a sunk deck, Mizuki is fencing alone: "Sixteen to sixteen, Captain." Kairi left her behind in their home world.
  - L3 **[Battle]** Mizuki duels Kairi among the Reach's hazards. Kairi apologises for the first time in her life. Mizuki joins (bell 11). Kairi to Itsuki: "If there's a way home, you take my crew too."
  - L4 The compasses die. Toma maps the Reach from memory, hands shaking. Vorr holds him steady.
  - L5 Shirofuyu. Fuyuka is waiting on the ice: "For my people. Not for you."
  - L6 The Rimeguard march. Fuyuka cannot shoot her own frozen dead. Ledger over each grunt: *Name: ——— (frozen).* (Plants ch6.)
  - L7 **[Stage 5-2]** The Rime March.
  - L8 Campfire. Fuyuka names her winters. **Nyxara laughs for the first time** (at Homura's snow-crown). Itsuki tells Nyxara about his mother, and she listens.
  - L9 The Rime Throne. The Winter Regent, Fuyuka's aunt, is frozen to the Homeward Gate she guards.
  - L10 **[Stage 5-3] Over-the-top moment:** Fuyuka's full **Antler Shot** aria takes down her own queen. The Rimeguard collapse into snow, and their names drift up like sparks. Fuyuka joins (bell 12).
  - L11 **The Homeward Gate opens:** Tokyo. His apartment, his mother's kitchen, a wall calendar. **Three days** have passed there. False victory.
  - L12 He touches it. Ledger warning: *HOMEWARD GATE · Fuel: THE VEIL · On passage: all oaths of this Binder dissolve · Bound souls: unravel.* Kairi's tattoo begins to fade. He pulls his hand back.
  - L13 **The Sovereign appears in ash**, courteous, pouring tea from nothing. He built this gate, and it needs the Last Rite to work "for everyone": "Come with me, kouhai. We both go home. Nobody is ever summoned again."
  - L14 Itsuki doesn't say no. Nyxara hears him not saying no, and walks into the snow.
  - L15 **Cliffhanger:** "Come to Cinderhold. See what I've done, then tell me I'm wrong." The gate seals. **The phone drops to 2%** for the first time.
- **Joins:** Fuyuka, Mizuki.
- **Emotional turn:** home is real, and the price is everyone. His want and his need collide head-on.
- **Comedy beats:** Tetsu's salvage; Mizuki's running score; Homura's snow-crown.
- **Storyboard candidates:** ★ L10 *Fuyuka vs. the Regent* · ★ L11–L12 *Tokyo through the ice gate* (hero shot) · ★ L13 *the Sovereign's first appearance*.

## Chapter 6: "Cinderhold Has No Faces" · id `"6"` · region: *Cinderhold, the Ashen capital*
- **Purpose:** the *ten*, a recontextualisation. **The grunts are people.** The Loom eats worlds. The villain is partly right. Itsuki makes a secret, wrong choice.
- **Enemy faction:** Ashen Legion (all eight roles), revealed as hollowed citizens.
- **Proposed stages:** 6-1 *Rooftop Saint* (rook, as a misunderstanding) · 6-2 *Ash Tithe Line* · 6-3 *Mask Break* (sergeant elite). (Renumbered in the ch6 script so stage order follows the story.)
- **Featuring:** Itsuki, Shiden, Seiran, Seraphine, Homura, Kairi, Kohaku, Nyxara, the Sovereign.
- **Key beats:**
  - L1 Infiltration in Kohaku's disguises. Cinderhold is silent, and citizens queue for the **Ash Tithe**.
  - L2 **[Stage 6-1]** A rooftop sniper pins them down: Shiden, of the resistance, who thinks they're Legion spies. After the fight: "Shot I could live with. You're welcome."
  - L3 The **Hollowing**: people losing the letters of their names. Seiran's clinic in the slums.
  - L4 Seiran injects a screaming patient who said no. Itsuki stops her. Seraphine sees herself in Seiran.
  - L5 **[Stage 6-2]** In a street fight a Legion footsoldier's mask breaks, revealing **a face**: a frightened baker who asks what his name is. Held shot. Horror.
  - L6 Homura wants to burn the Ash Forge and the city with it. Itsuki stands in front of the fire: "They're people." The company now fights to **break masks**. Name Shards spill.
  - L7 Homura finds the record: the Sovereign brokered his father's dragon pact. Rage, held back by friendship.
  - L8 Campfire in the resistance cellar. Shiden's hollowed squad. Shiden joins (bell 13). A girl refuses the Tithe (bell 14).
  - L9 Kairi asks Itsuki to unbind her. He tries, and **forced chains don't open from the Binder's side.** She is hurt and he is ashamed. (Seeds ch10.)
  - L10 Seiran *asks* before dosing the baker. He says yes, and a few letters return. Seiran joins (bell 15).
  - L11 Thornwild hunters in the alleys. Kohaku's Ledger reads *claim: Ōhiru*. She lies: "It's nothing~"
  - L12 Itsuki goes **alone** to the Sovereign's tea. Through a window, **the Loom**: a vast weaving thing eating a world. Forced binds feed it. His 999 died fighting it.
  - L13 "Every Binder feeds it. Every pull. You've fed it, kouhai." Itsuki thinks of Kairi's chain, and has no answer.
  - L14 He agrees to "think about it": a private meeting at the Thornwild border, where the Sovereign will open the gate home for him alone. "Bring no one."
  - L15 **Cliffhanger:** Nyxara waits in the dark cellar: "Where were you, Binder?" He lies. She knows. She leaves to hunt the Sovereign alone.
- **Joins:** Shiden, Seiran.
- **Over-the-top moment:** Shiden's **Ash Line** threads a shot across the whole city to break a sergeant's mask, not his skull, and his choice of target is the point.
- **Emotional turn:** the faceless enemy was us. The villain makes sense. The hero lies.
- **Comedy beats:** Kohaku's disguises (Vorr as "a very tall lamp"); Seiran's bedside manner.
- **Storyboard candidates:** ★ L5 *the mask breaks* · ★ L12 *the Loom window* · L15 *Nyxara in the dark*.

## Chapter 7: "Where the Thornwild Hungers" · id `"7"` · region: *The Thornwild*
- **Purpose:** **All is lost.** Kohaku's betrayal, Garan's sacrifice and Itsuki's capture, with his own secret exposed in the same moment.
- **Enemy faction:** Thornwild (archer, skulker, shaman, bulwark, brute; the Stag Chieftain is the elite). Boss: Ōhiru, the Sleeve God.
- **Proposed stages:** 7-1 *Path-Eater* · 7-2 *Stag Chieftain* · 7-3 *Ōhiru*.
- **Featuring:** Itsuki, Kohaku, Garan, Toma, Tsubame, Seraphine, Homura, Nyxara (late), Kuroha (cameo).
- **Key beats:**
  - L1 Kohaku pushes a "shortcut" through the Thornwild after Nyxara. Itsuki agrees because it's near his secret meeting. Two liars in agreement.
  - L2 The forest eats paths. Tsubame's hawk Kaze is wounded scouting.
  - L3 **[Stage 7-1/7-2]** A Thornwild ambush with the stag-skull chieftain.
  - L4 Campfire. The one honest talk between Toma and Kohaku. She almost tells him.
  - L5 Garan: "This forest is a mouth."
  - L6 Kohaku leads Itsuki away "to see something": Ōhiru's grove.
  - L7 **Betrayal:** Kohaku trades Itsuki's name to Ōhiru to free her ninth tail. Ledger: *Name: ——— (traded) · Name Integrity 48%.* Back at camp, the company forgets his name mid-sentence.
  - L8 **Twist:** Ōhiru sells the name on, because an ash envoy of the Sovereign is waiting. And the envoy says, in front of the arriving company, "As agreed, Binder. You came alone." Everyone's lie surfaces at once.
  - L9 **[Stage 7-3]** Ōhiru. The grove's gate begins to collapse and swallow the company.
  - L10 Garan holds the gate. He is turning to stone. Seraphine raises her quill to cross out his death, and he asks her not to: "Let me finish this one." She lowers it. He gives Itsuki his beads: "Carry them a while." (bell 16)
  - L11 **Over-the-top moment:** Garan's full **Planet Bead** aria. Every bead blazes like a small sun, the forest holds, and the Walking Shrine stops walking.
  - L12 Nameless, Itsuki tries to go back for Garan and is taken by the envoy and Kuroha.
  - L13 Nyxara arrives too late and finds Garan's statue. Toma screams at Kohaku. Kohaku runs.
  - L14 Homura takes command: "A prince is the one who stays."
  - L15 **Cliffhanger:** Itsuki wakes in Cinderhold's throne room. *Name Integrity 31%.* The Sovereign pours tea: "You were coming anyway, kouhai. I only saved you the walk."
- **Joins:** none (Kohaku leaves; Garan is lost).
- **Emotional turn:** the lowest point, and it is earned by Itsuki's own lie as much as Kohaku's.
- **Comedy beats (early, before the fall):** Kohaku and Homura's "who's more charming" contest; Tetsu befriending a carnivorous bush.
- **Storyboard candidates:** ★ L7 *the betrayal* (Dutch angles) · ★ L10–L11 *Garan's last stand* · L15 *tea on the throne*.

## Chapter 8: "A Name Given Back" · id `"8"` · region: *Cinderhold, the Ashen Throne*
- **Purpose:** the **dark night of the soul** and the break into three. The bonds hold without an anchor. Kaien turns. Kohaku steals the ending back. **Nyxara's free oath.**
- **Enemy faction:** Ashen Legion elite (sergeants, brutes, bulwarks of the throne guard).
- **Proposed stages:** 8-1 *Throne Gate* · 8-2 *Inner Stair* (dren boss) · 8-3 *Breakout*.
- **Featuring:** Itsuki, the Sovereign, Nyxara, Kohaku, Kaien, Aoi, Akari, Toma, Homura, Shiden, Kuroha (end).
- **Key beats:**
  - L1 The Sovereign's history, as a flashback with new information: at the First Unmaking **he stepped back**. He fled the last battle and never heard his 999's last words.
  - L2 The offer: the Last Rite at the Hollow Moon in three days. "Say yes and you go home first. Your friends unravel painlessly. Say no and they die fighting."
  - L3 With no Binder, the chains should unravel. Kairi's grey chain frays, but the gold oaths hold, and to everyone's shock **no one fades**. Homura: "We don't need an anchor. We need *him*."
  - L4 The rescue plan: Toma maps the way in, Akari plans, Shiden scouts.
  - L5 **[Stage 8-1]** The throne gate.
  - L6 Kaien guards the inner stair. Aoi steps forward, shaking.
  - L7 **[Stage 8-2]** Aoi vs. Kaien. Aoi doesn't attack. He covers Toma, the way nobody covered Kaien's squad. Kaien lowers the chain.
  - L8 Akari: "I closed the lantern. I have regretted it every night since." Kaien: "…I know. I heard you crying through the seam." He lets them pass.
  - L9 Alone, Itsuki is burning down to 9%. His Ledger shows the letters going: *I_s_k_*. He can't remember his mother's face.
  - L10 Kohaku breaks into the Sovereign's vault and **steals his name-shard back** (bell 17), running straight into Nyxara, who is hunting inside.
  - L11 Nyxara reaches the throne. The Sovereign lets her. She kneels by a boy who doesn't know her name.
  - L12 **The unbindable one binds herself.** "I am sorry. I am afraid. Please — take my name until you remember yours." A **gold oath** (bell 18). Hidden skill revealed: ***[FORTY BELLS: 18/40]***. Kohaku presses the shard home. *Name: Itsuki Hayase · given back by: Nyxara Mikazuki, Kohaku.*
  - L13 **Over-the-top moment, the breakout:** Itsuki [Patch Note]s the throne room's own Veil Window, Homura's Ember Throne breaches the wall, and Shiden covers. The Sovereign doesn't pursue: "Three days, kouhai."
  - L14 Dawn on a rooftop. Itsuki tells everyone about the secret meeting and apologises without jokes. Toma: "Your name's in the book. It stays." Kohaku comes back. Toma doesn't forgive her yet.
  - L15 **Cliffhanger and break into three:** "I'm not going home. Not his way." On a spire, Kuroha's stitched eye bleeds. She heard him.
- **Joins:** Nyxara Mikazuki. *(Banner sync: run a Moonhunt Festival rerun with this chapter.)*
- **Emotional turn:** from losing his name to choosing his life. His lie breaks.
- **Comedy beats:** small but needed: Kohaku's vault "inventory"; Homura introducing himself to every throne guard.
- **Storyboard candidates:** ★ L9 *the burning letters* · ★★ L12 *Nyxara's oath* (the story's hero shot) · L13 *the breakout*.

## Chapter 9: "The Quiet War" · id `"9"` · region: *Stormgate and the Hollow Moon's shadow*
- **Purpose:** gather the army. Vorr's name, Jin's grief, Kaien joins, **Kuroha turns**. Set up the finale.
- **Enemy factions:** Onikage Host (all roles; the Storm-Taishō is the elite boss) and Voidsworn (with Kuroha).
- **Proposed stages:** 9-1 *Stormgate* · 9-2 *The Storm-Taishō* (jin returns as an ally) · 9-3 *The Quiet* (sable boss).
- **Featuring:** Itsuki, Vorr, Jin, Kaien, Kuroha, Seraphine, Seiran, Toma, Kohaku, Nyxara, Tsubame.
- **Key beats:**
  - L1 War council. Itsuki's plan: don't burn the Loom, *starve* it by freeing every chain and breaking masks, not people. Kaien joins formally (bell 19). Aoi and Toma bristle.
  - L2 Stormgate (Raikō). The Sovereign's leash on the storm powers the Hollow Moon's approach. **Jin is there**, as he swore at the festival.
  - L3 The Onikage Host attacks.
  - L4 **[Stage 9-1]** Seiran restores the first soldier who **asks**. Jin rejoins (bell 20).
  - L5 Jin vs. the Storm-Taishō, his hollowed lord. He blames Vorr, and Vorr accepts it in silence.
  - L6 **[Stage 9-2]** The lord's mask breaks. He thanks Jin and asks him to stop blaming the oni.
  - L7 **Over-the-top moment:** Vorr breaks the storm-leash with a full **Star Chain**. The Raikō refugee children name him **Raigo** ("thunder-guardian"). His first word as himself: "**I.**"
  - L8 Campfire with everyone. Kohaku and Toma reconcile (halfway). Seraphine reveals the Archive holds **the last words of the Sovereign's 999**.
  - L9 Kuroha comes alone under a flag of silence, to kill Itsuki or to listen. She doesn't know which.
  - L10 **[Stage 9-3]** Kuroha with Voidsworn elites. Ledger: *Home: LOST · 4,112,906 voices.*
  - L11 Itsuki and Seraphine read the first voices' names aloud from the Archive, and the screaming **quiets** when named.
  - L12 Kuroha turns (bell 21). Her one shout in the whole story is a name.
  - L13 Kuroha: the Last Rite begins at tomorrow's moonrise, from the Loom's heart above the Hollow Moon.
  - L14 The last night on the battlements. Nyxara and Itsuki. Phone at 1%. "Will you call her?" "…If I get one call."
  - L15 **Cliffhanger:** the sky catches fire as the Veil starts burning from the north. Every bound Veil Window: ***Unravel: 23:59:59.***
- **Joins:** Kuroha, Kaien, Jin Kurogane. *(Banner sync: Kuroha's future banner.)*
- **Emotional turn:** names given, not taken. Even the quiet can be heard.
- **Comedy beats:** Raigo meeting a mirror; Kaien and Aoi forced to share a tent.
- **Storyboard candidates:** ★ L7 *Vorr is named* · ★ L11–L12 *Kuroha hears* · L15 *the burning sky*.

## Chapter 10: "Forty Bells" · id `"10"` · region: *The Hollow Moon and the Loom*
- **Purpose:** the finale. The thesis declared in action, and a final image that mirrors the opening.
- **Enemy factions:** all five (Ashen Legion, Rimeguard remnants under ash, Onikage loyalists, Thornwild, Voidsworn).
- **Proposed stages:** 10-1 *The Hollow Moon* · 10-2 *Ashen Coronation* (Sovereign phase 1) · 10-3 *Forty Bells* (final).
- **Featuring:** everyone.
- **Key beats:**
  - L1 *Cold open, the Sovereign alone at the Loom.* His watch at 4:44. A memory of his mother's curry.
  - L2 The assault. Each pair gets a moment: Kairi and Mizuki, Fuyuka's arrows carrying the Rimeguard's names, Jin and Raigo.
  - L3 **[Stage 10-1]** Kuroha opens the Quiet Gate *for* the company.
  - L4 Shiden and Seiran break Ashen masks in waves, and Name Shards rain like snow.
  - L5 **Over-the-top moment I:** Nyxara's full **Dead Moon** aria breaks the Hollow Moon.
  - L6 **[Stage 10-2]** The Loom heart. The Sovereign's **Ashen Coronation**. The company falls one by one, and the unravel timer drops.
  - L7 Seraphine opens page 402: *"Itsuki Hayase dies at the Loom."* She doesn't edit it. She reads it to him, and he understands what must die: Tester #4071, his road home.
  - L8 **"Unbind All."** He releases every oath, and every chain breaks. Kairi is free for one heartbeat, and she re-swears first: "Fine print's mine this time, *Captain*." Then the cascade: **bells 22–39**, made audible across the field by Tetsu's Bell Engine.
  - L9 The Ledger offers: *Homeward Gate available. Go home? [Y/N]*. He chooses to stay. **Bell 40.**
  - L10 **Over-the-top moment II:** the full **Oath Eclipse** aria. The company's gold oaths become a second moon in the sky. The Loom chokes on gold it cannot eat. Shiden's Ash Line shatters the Sovereign's crown, not his head.
  - L11 Seraphine gives the Sovereign the Archive: the 999's last words. Every one of them chose him. "…They stayed because they wanted to."
  - L12 The Loom collapses into a tear that will swallow the field. Kaien pins **himself** to it with his chain-needle so everyone else can step back: "Go on, kid. Step back." To Akari: "Sorry, Akari. Close it." This time she closes the lantern with his consent.
  - L13 The rain stops, and Jin sheathes. Raigo says his name to the sky. Itsuki lets Garan's healed bead rise as a new star.
  - L14 The Homeward Gate's last opening. The Sovereign is offered home and refuses: "Not yet. I have names to give back." Itsuki uses the gate's one call. Phone at 1%. *"Mum. It's me. I'm okay. I'm… staying somewhere. I've got people. I'll call again."* The gate closes. *Home: HERE.*
  - L15 **Final image:** dawn on the Academy steps, where Toma reads the roll of names. Nyxara stands beside Itsuki under the new moon. *Sequel hook:* the Ledger pings: *New Binder signal · Earth · 3:12 AM.*
- **Joins:** none.
- **Emotional turn:** let go, and they stay.
- **Storyboard candidates:** ★ L8–L10 *Unbind All → Forty Bells → Oath Eclipse* (the final hero shot) · ★ L12 *Kaien's choice* · ★ L14 *the voicemail* · L15 *the final image*.

---

## Ledgers

### Forty Bells (free choices)
1 Toma's pact (ch1) · 2 Kohaku "for the plot" · 3 Garan · 4 Vorr, asked (ch2) · 5 Homura's gold oath · 6 Jin's vow (ch3) · 7 Tetsu · 8 the students follow · 9 Aoi · 10 Seraphine (ch4) · 11 Mizuki · 12 Fuyuka (ch5) · 13 Shiden · 14 the girl who refuses the Tithe · 15 Seiran asks (ch6) · 16 Garan's beads (ch7) · 17 Kohaku steals him back · 18 Nyxara's oath (ch8) · 19 Kaien · 20 Jin returns · 21 Kuroha (ch9) · 22–39 the eighteen living companions re-swear after "Unbind All" (ch10) · **40 Itsuki chooses to stay.**
*(The hidden counter shows 18/40 when revealed in ch8 L12. Kairi's ch1 forced bond never rings, and her ch10 re-swearing does.)*

### Setups → payoffs
| Setup | Payoff |
|---|---|
| The 40th pull summons him (ch1 L1) | The 40th bell is his own choice (ch10 L9) |
| "You didn't ask." (ch1 L12) | Kairi re-swears first: "Captain." (ch10 L8) |
| Chains can't be opened by the Binder (ch6 L9) | So he must release *all* oaths, at a risk (ch10 L8) |
| Phone at 3%, unplayed voicemails (ch1) → 2% (ch5) → 1% (ch9) | The one call home (ch10 L14) |
| Nyxara's oath bounces (ch3 L11) | She offers it herself (ch8 L12) |
| Seraphine's page 402 (ch3) | Read, not edited (ch10 L7) |
| Vorr's sealed name and "this one" (ch2) | "I. I am called Raigo." (ch9 L7) |
| Jin's endless rain (ch3) | The rain stops and he sheathes (ch10 L13) |
| Kaien's chain-needle stops people stepping back (ch1, ch4) | He pins himself so others can step back (ch10 L12) |
| Akari closed the lantern without consent (ch4 L1) | Closes it with consent (ch10 L12) |
| Kohaku "steals the ending" (lore) and steals his name (ch2) | Betrays (ch7), steals it back (ch8), steals the Rite's ending (ch10) |
| Garan's beads are "small worlds" (ch2) | One healed world becomes a star (ch10 L13) |
| Grunts are faceless (every chapter) | They're Hollows, and masks break (ch6 →) |
| "Home: LOST" on every window (ch2) | *Home: HERE* (ch10 L14) |
| The Sovereign "stepped back" (ch8 L1) | Reads the 999's last words; stays to give names back (ch10) |
| The Sovereign brokered Homura's father's pact (ch6) | Homura's aria line "only the ones behind me", and he spares him |

### Joins by chapter (data: `joins`, exact `UNITS[].name` spelling)
| Ch | joins |
|---|---|
| 1 | Toma Arata, Tsubame, Akari, Kairi |
| 2 | Kohaku, Vorr, Garan |
| 3 | Homura Infernum |
| 4 | Seraphine Shion, Aoi Ren, Tetsu |
| 5 | Fuyuka, Mizuki |
| 6 | Shiden, Seiran |
| 7 | — |
| 8 | Nyxara Mikazuki |
| 9 | Kuroha, Kaien, Jin Kurogane |
| 10 | — |
All 19 units appear; every unit has at least one spotlight chapter.

### Faction by chapter
Ashen Legion 1, 3, 4, 6, 8, 10 · Rimeguard 2, 5, 10 · Onikage Host 2, 9, 10 · Thornwild 7, 10 · Voidsworn 3, 4, 9, 10.

### Code follow-ups for Claude (not done by Saga)
1. Replace `src/game/story/c01–c10.ts` content once the chapters are written (same shape and IDs).
2. Update the `chronicle.tsx` header copy (it currently names Soren and the old structure).
3. Retire or replace the old story cast in `casting/story.ts` (soren, juniper, lette, odessa, cassian, maris, orla, rhea, isolde) and rewrite `CHAPTER_USE` (titles, grunt ids for the five factions, bosses: the Winter Regent, Ōhiru, the Storm-Taishō, the Ashen Sovereign).
4. Optionally swap ally-as-enemy slots once the grunts are wired: Stage 1-3 `pell` → Ashen grunts; 2-1 `pell` → Rimeguard; 2-2 `brine` → Thornwild/market thugs. The story justifies the current slots, but the fit is thin.
5. Add stages for chapters 5–10 (proposed above).
6. Retire unused `src/game/chronicle.ts` `CHRONICLE`/`CHAPTERS`, or point them at the new story.

---

## Self-critique and revisions

I checked the v0 bible and outline against `study/craft-notes.md`, `isekai-tropes.md` and `gacha-narrative.md`, then revised. **Revised** means the change is already in the text above. **Open** means a known weakness that the chapter scripts must handle.

### Structure (Sanderson, Save the Cat, kishōtenketsu)
- ✅ **Promises in chapter 1:** the 40th pull, binding costs ("You didn't ask"), faceless grunts, the moon, the phone and the Sovereign's "welcome home, kouhai" are all planted in ch1 and paid off in ch10.
- ✅ **Midpoint at 50%** (end of ch5) is a true false-victory/false-defeat pair. **All is lost at 75%** (end of ch7) and the **dark night** (ch8) are placed on the beat.
- ✅ **Try-fail cycles:** binding (fails morally, ch1) → asking (works, ch2) → refusing (works, ch3) → silence (fails, then the Silent Aria, ch4) → home (fails, ch5) → secret deal (fails catastrophically, ch7) → choosing (ch8–10).
- ✅ **Signposts:** each chapter ends on a visible status change (Ledger field, phone %, bell count).
- **Revised:** v0 had Itsuki *agree* to the Sovereign in ch6, which made him too passive and too dumb. He now only "thinks about it" and goes to listen, so the ch7 exposure hurts without destroying sympathy.
- **Open:** ch10 carries a lot (five factions, the Sovereign, Unbind All, Kaien's death, the gate call). In the script, keep L2–L4 brisk (pairs, not a full parade) and give L8–L14 room. Consider splitting Kaien's death or the gate call into a ch10 epilogue level if the levels run long.

### Character (Weiland, foils, voice)
- ✅ Every main character has ghost → lie → want → need → truth, and a chapter where the lie breaks.
- ✅ **The antagonist is partly right.** The Loom eats worlds and binding is abduction, and Itsuki agrees with him in ch6. His fate is **revised** from "goes home" (rewards a mass-hollower) to "stays to give names back" (atonement).
- **Revised:** v0 front-loaded 13 of 19 joins by ch4. Jin now *swears* in ch3 and *joins* in ch9 (his arc chapter), so ch3 belongs to Homura (banner sync) and ch9 gets a third join.
- **Revised:** v0 left Nyxara offscreen through ch7, repeating the placeholder's biggest mistake. She now arrives at Garan's statue (ch7 L13), which motivates her ch8 oath.
- **Revised:** v0 had Seraphine's page 402 "death" resolved by vague magic. Now the death is real but symbolic: the death of Tester #4071 and his road home. She reads it instead of editing it, which completes her consent arc.
- **Revised:** the bell ledger order is now consistent within each chapter, and Nyxara's oath is bell 18, so the ch8 reveal lands on her.
- ✅ **Voice:** each card has register, tics, metaphor domain, "never says" and a form of address. The cover-the-tag test passes on the sample lines. The weakest pair is Akari and Seiran (both brisk healers). The script must keep Akari warm and scolding and Seiran clinical and dosage-precise.
- **Open:** 19 units plus 4 story bosses is a large cast. Rule for the scripts: at most 5 speaking characters per scene, and one spotlight pair per chapter (listed in "Featuring").

### Isekai and anime (Raf's taste)
- ✅ Named skills (all 19 from `data.ts`), Veil Windows with dramatic fields, full arias for every unit, chant-cut vs. full aria, and the Silent Aria. Every chapter has an over-the-top set piece, and most have two.
- ✅ **Power has costs:** Name Burn is visible as Name Integrity %, and forced binding feeds the Loom.
- ✅ **Comedy:** each chapter lists at least two gag beats, and none undercuts a climax.
- **Open:** the gacha-tester meta ("you are the pull") is fun but could get smug. Keep meta jokes to Itsuki's inner voice and the status screens, and let the world play it straight.

### Gacha and VN
- ✅ Banner sync: Homura in ch3, Nyxara in ch3 (fight) and ch8 (oath, with a rerun suggested), Kuroha in ch9 (a future banner).
- ✅ Every battle has a stated reason. The existing stages 1-1 to 4-1 fit chapters 1–4 with the same enemies.
- **Open:** three existing stage slots put allies on the enemy side (pell at 1-3 and 2-1, brine at 2-2). The story justifies them (kraken grip, frost-echo, a bribe), but the justifications are thin. Recommendation for Claude: swap in faction grunts once issue #1 lands.
- **Open:** the playable-unit deaths (Garan in ch7, Kaien in ch10) are powerful but risky for a gacha audience. They need Raf's sign-off. Fallbacks: Garan becomes a shrine that "still listens" (a side-story return is possible), and Kaien survives badly wounded.
- **Open:** the Chronicle reader shows 15 prose levels per chapter. The VN scripts in `docs/story/chapters/` will be richer, and each level will also get a 50–80-word prose body for the current reader.

### Placeholder lessons applied
- No refusal of payoff, no voice homogeneity, no non-playable "joins", no absent co-lead, and every faction and every unit is used.
- Kept from the placeholder: names as power, stitching vs. stepping back (Kaien), polite villains, and one hard moral choice per chapter.

### Raf's decisions (final, 17 Dec 2026)
1. **Protagonist:** Itsuki Hayase replaces Soren Hale; **renamable** via the tokens `{binder}` / `{binderFamily}` / `{binderFull}` (bible §9).
2. **Deaths kept:** Headmaster (ch4), Garan (ch7, permanent), Kaien (ch10, permanent). No fallbacks.
3. **Kohaku's betrayal and redemption kept.**
4. **Romance is open:** Itsuki × Nyxara, beats per chapter below and in bible §10.
5. **Old world and cast retired** (Soren, Vesper/Caldera, the Sundering, Juniper, Cassian, Lette, Odessa, Maris, Orla, Rhea, Isolde). The free city is renamed **Tomoshibi**. Claude cleans up `casting/`, `foes.ts`, the Chronicle header and the home row (see README.md and the GitHub issue).
6. **Cameos** for the art-folder designs, names from Kasting's roster tracker (bible §11); unnamed designs get `TODO(Kasting)`.
7. **Claude** replaces the `src/game/story` files from the finished scripts; Saga never edits `src/`.
8. **Nyxara's hair is silver-white.**

### Romance track by chapter (open)
ch1 the look in the lake · ch2 sword at his throat, his "you're really pretty for a death threat" · ch3 skewers in silence, binding bounces, back-to-back under the eclipse · ch4 her first laugh; she keeps watch beside him unasked · ch5 "I do not want you to go." · ch6 rooftop, his mother and her full moon, almost-kiss · ch7 too late; she screams · ch8 offered gold oath, confession, first kiss, first "{binder}" · ch9 fights Kuroha for a future · ch10 stays; hand in hand under a full moon.

### Cameos by chapter (bible §11)
ch1 Tsumugi Haguruma, Hinata Ori, Shizuku Rei · ch2 Otoha Sagiri, Sachi Usami, Amane Kiyomiya, Raika de Ventisca · ch3 Urara Shirobara, Neiro Utashiro, Hiiro Favilla · ch4–10 proposed in bible §11.
