# VEILFORGE: Story Bible

> Status: **v2, decisions final (17 Dec 2026)**, by Saga. It replaces the retired placeholder war story (Soren Hale, the Vesper/Caldera war). Raf's decisions are in §0 and are canon. Chapter scripts are being written in `chapters/` (see README.md for status). Unit IDs from `src/game/data.ts` are unchanged; display names are used throughout.

## 0. Raf's decisions (final, 17 Dec 2026)
1. **Itsuki Hayase replaces Soren Hale** as the protagonist, and **players can rename him**. Every script uses the swappable tokens in §9 (`{binder}`, `{binderFamily}`, `{binderFull}`), with speaker ID `binder`.
2. **All three deaths stay:** Headmaster Amakura (ch4), **Garan** (ch7, permanent) and **Kaien** (ch10, permanent).
3. **Kohaku's betrayal (ch7) and redemption (ch8–10) stay.**
4. **The Itsuki × Nyxara romance is open**, built across all ten chapters (track in §10).
5. **The old world and cast are retired**: Soren, the Vesper/Caldera war and the Sundering, Juniper, Cassian, Lette, Odessa, Maris, Orla, Rhea, Isolde and the clerk/echo foes. Because "Vesper" belonged to the old war, **the native free city is renamed Tomoshibi** (灯火, "lamplight"), the capital of the **Heartland** (Kasting's zone name for native characters).
6. **Cameos** go to the extra art-folder designs, using the names Kasting assigns in `docs/casting/roster-tracker.md`. A design without a name gets a marked `TODO(Kasting)`, never an invented final name (§11). Naming rule: Japanese by default; beasts and other-zone characters may use a Japanese-plus-exotic mix ("Haruma Infernum" style); never real franchise names or terms.
7. **Nyxara's hair is silver-white.**
8. **Claude owns all `src/` code.** Saga writes docs only; the handoff is GitHub issue + notes in CLAUDE.md, AGENTS.md and `docs/story/README.md`.

## 1. Logline and hook
**A burned-out night-shift gacha tester hits his 40th pull at 3:12 AM and is pulled through the screen, into a patchwork world where summoning heroes is real, the last man who could do it became a tyrant, and every soldier marching for that tyrant is a person whose name was burned away.**

**Hook line (chapter 1 status screen):**
```
╔═ VEIL WINDOW ═════════════════════════════╗
  BINDING RESULT: ★★★★ ECLIPSE (GUARANTEED)
  Name: Itsuki Hayase      Class: ??? → BINDER
  Home: — (no signal)
  Congratulations. You are the pull.
╚═══════════════════════════════════════════╝
```

**Premise in four sentences.** Itsuki Hayase, 24, spends his nights testing a mobile gacha in Tokyo and avoiding his mother's calls. On his 40th pull the screen pulls back, and he wakes in Ash Academy as the first **Binder** in 300 years: someone who can summon heroes from dead worlds through the Veil. The last Binder, another summoned Japanese boy, is now the **Ashen Sovereign**, whose faceless legions are people with their names burned away. He is building a rite that would send Itsuki home and end all summoning forever, at the cost of every friend Itsuki has bound. Itsuki must decide whether anything summoned can be real, and he answers by giving every hero the choice to leave.

## 2. Themes
- **Core question:** *Is a bond real if it began as a summons?* (Gacha meta made sincere.)
- **Answer the story earns:** a bond is real when it is *chosen*, and choosing means letting someone go. Forced binding makes chains, and chains feed the thing that eats worlds. Free oaths are stronger than any chain.
- **Names and identity:** names are power and memory. Losing one makes you faceless. Giving one back is the greatest gift in the setting.
- **Home vs. belonging:** you can honour where you came from without abandoning where you are.
- **Consent and mercy:** saving someone without asking (Seiran, Seraphine) mirrors summoning someone without asking (binding).

## 3. Tone
- **Anime isekai, sincere, loud and warm,** with real costs. Imagine Mushoku Tensei's earned growth, Re:Zero's price for power, KonoSuba's party bickering and FGO Babylonia's apocalyptic finale, all in one playthrough.
- **The ratio:** in each chapter, one big over-the-top set piece (a full chant, an ult, an impact frame), one real emotional cost, two or more comedy beats and one quiet campfire scene.
- **Rules:** status screens carry facts and irony, never feelings. Nobody undercuts a climax with "nobody cheered". When something is awesome, the story lets it be awesome, and then shows the bill.
- **Rating feel:** teen. Deaths happen offscreen or with dignity. Fan-service follows the art (the outfits are what they are) and is never the joke at a character's expense.

## 4. The world

### 4.1 Veilforge, the Seamlands
Veilforge is a world **stitched from pieces of dead worlds**. Above it hangs the **Veil**, a sky-wide aurora curtain. When another world ends, the Veil sometimes catches a fragment of it (a city, a forest, a frozen kingdom) and sews it into Veilforge's land. These patches are the **Seamlands**. The seams between them are where **tears** open.

- **Tomoshibi** (灯火): the native free city of the **Heartland** on the Veil's southern edge, all canals, lanterns and festival bunting. Home of **Ash Academy**.
- **The Moonwell**: a still lake north of Tomoshibi whose water reflects a moon that is not in the sky: Nyxara's dead moon. Beside it stands the **Unnamed Gate**, the ruined gate of **Raikō**, a storm-city fragment that fell in eleven years ago.
- **The Drowned Reach**: a grey sea full of ships that sank in other worlds and surfaced here, still crewed by the stubborn.
- **Shirofuyu and the Rime Throne**: a frozen northern kingdom fragment (Fuyuka's home). Under its throne sits the **Homeward Gate**.
- **Cinderhold**: capital of the **Ashen Crown**, a black-stone city around the **Ash Forge**, ruled by the Ashen Sovereign.
- **The Thornwild**: a hungry forest fragment ruled by **Ōhiru, the Sleeve God**, from whose sleeve Kohaku stole her ninth tail.
- **The Hollow Moon**: a violet citadel built from the void left by Nyxara's moon. The Voidsworn are forged there.
- **The Loom**: the hidden heart behind the Veil (revealed in chapter 6). It is what catches dying worlds, and it is hungry.

### 4.2 Binding (summoning), the gacha made diegetic
- A **Binder** speaks an Oath at a Veil altar, and the Veil answers with a **soul whose world has ended or is ending**. Bound heroes are anchored to the Binder. If the anchor breaks, they begin to unravel.
- **Veil Rank** reads a soul's weight: **Spark ★ / Blaze ★★ / Nova ★★★ / Eclipse ★★★★** (the game's rarities). Ash Academy also appraises native students on the same scale.
- **The Forty Bells** (hard pity): *"Thirty-nine may go unanswered; the fortieth always rings."* After the **Thirtieth Hour** (soft pity) the Veil "leans closer". Itsuki arrived on a 40th pull.
- **Festival Coin** (50/50): during a festival the Veil hunts *with* one featured soul (Nyxara at the Moonhunt, Homura at the Dragonheat Step). If it misses, "the Veil owes you".
- **Oath Stars** (1–5 stars from duplicates): binding a hero's echo again deepens their oath. **Veil Medals** are tokens the altar leaves behind, which the Academy trades for promised summons.
- **Forced vs. free oaths.** The Academy's rite *takes*: "I name you, I take you, I keep you." That makes a **grey chain** on the Veil Window. A hero who *chooses* the Binder makes a **gold oath**, which is stronger, and which the Loom cannot feed on. Nobody alive knows the difference until chapter 3.

### 4.3 Veil Windows (status screens)
Anyone with a Veil-sense can open a Veil Window, but only a Binder sees others' windows in full (Itsuki's [Binder's Ledger]). Standard fields:
```
╔═ VEIL WINDOW ═══════════════════════════════════╗
  Name: Nyxara Mikazuki          Title: The Moon That Hunts
  Rank: ★★★★ ECLIPSE   Element: VOID   Class: FINISHER   Lv 26
  HP 1240  ATK 210  DEF 90  SPD 118
  Skill: [Moonfall] (falling crescent; ignores a third of defense)
  Veil Art: [Dead Moon] (full aria required)
  Oath: — UNBOUND (binding rejected)
  Home: ☾ LOST
  Name Integrity: 100%
╚═════════════════════════════════════════════════╝
```
- Dramatic fields: **Oath** (Unbound / Bound: chain / Bound: gold), **Home** (LOST / SINKING / BURNED / — ), **Name Integrity %**, and fields shown as `???`, `SEALED BY CONTRACT` or `———`.
- Stats and skills match the game's data, so the story and the UI agree.

### 4.4 Veil Arts (chanted spells) and their costs
- **Skills** are named techniques shouted or performed (the `skill` in `data.ts`).
- **Veil Arts** are ults. They need an **aria**, a personal chant that sets the caster's mind (as in Fate, the chant is self-suggestion, so every aria is a life in verse). A **chant-cut** (only the last line) is fast and weaker. A **full aria** is the over-the-top moment.
- **Silent Aria** (discovered in chapter 4): a chant *written* in light or ink works where sound is stolen.
- **Cost: Name Burn.** Overcasting burns letters off your name, which the Veil Window shows as falling Name Integrity. At 0% you become a **Hollow**: faceless, obedient and unable to remember who you were. Burned letters come back slowly with rest and with people calling you by name.
- **Name Shards** are glittering fragments of stolen names. Kohaku trades in them. When a Hollow is beaten, a shard sometimes breaks free (a gameplay hook: "names rescued").

### 4.5 Timeline
- **~300 years ago:** Kanata Shiraishi, 17, is summoned from Japan (in his time, 1999). He becomes the First Binder and binds 999 heroes. In the **First Unmaking** they die holding back the Loom. Kanata survives and learns the Loom eats.
- **~280 years ago:** Kanata's surviving native companions found **Ash Academy** in Tomoshibi to train Menders and to guard the **Ledger of the First** (his journal) in a sealed vault. Kanata founds the Ashen Crown in Cinderhold.
- **~200 years ago:** the Sovereign binds Kuroha, his last summons. He stops binding and begins hollowing instead.
- **11 years ago:** Raikō falls into the Seamlands beside the Moonwell. Vorr gives his name to its storm. The Sovereign takes the gate, and the Onikage Host is forged.
- **3 years ago:** the **Seawall Tear**. Headmaster Amakura orders the Academy to "step back" and seal a tear with Kaien's squad still inside. Akari closes the lantern. Kaien crawls out alone and defects.
- **Year 0, Day 1:** Itsuki's 40th pull.

## 5. Factions
| Faction | Who | Look (from art) | Leader | Chapters |
|---|---|---|---|---|
| **Ash Academy** | Menders, trainees, the company's home | academy whites and greys, lanterns | Headmaster Gensai Amakura (NPC, dies ch4), then Akari | 1–4, 10 |
| **Ashen Legion** | Cinderhold's own citizens, hollowed in the famine tithe. The Sovereign's line army. | gunmetal plate, crimson tabards, bone masks, **skull-and-crown sigil** | Tide Marshal Kaien (to ch8) | 1, 3, 4, 6, 8, 10 |
| **Rimeguard** | the frozen dead of Shirofuyu, raised by the Winter Regent to guard the Homeward Gate | white and ice-blue scale, wolf furs, antlered sergeants | the Winter Regent (story-cast boss) | 2 (scouts), 5 |
| **Onikage Host** | Raikō's oni samurai and retainers, names eaten by the storm and leashed by the Sovereign | black lacquer and gold, red-eyed oni menpo | the Storm-Taishō (story-cast elite) | 2, 9 |
| **Thornwild** | hunters of the Sleeve God Ōhiru, who sell names to Cinderhold for forest | moss, bark, bone, beast-skull masks | Ōhiru (boss), the Stag Chieftain (elite) | 7 |
| **Voidsworn** | the Sovereign's elite, forged in the Hollow Moon from moon-void | black and violet angular plate, crystal visors | General Kuroha | 3, 4, 9, 10 |

**Why every grunt is faceless:** the grunts are Hollows. All 40 grunt designs show no faces because the Sovereign's Ash Forge takes names, and a face without a name has nothing to show. The reveal lands in chapter 6, and it turns every earlier fight into something heavier. After it, the company fights to *break masks*, not to kill. Name Shards spill from beaten grunts.

**Grunt roles** (eight per faction in the art: footsoldier, pikeman, bulwark, crossbowman/archer, acolyte/shaman, skulker, brute, sergeant) are written into each chapter's battle levels. The sergeant of each faction is the chapter's mini-boss.

## 6. Cast

Format: **ghost → lie → want → need → truth**, flaw, arc by chapter, voice card, signature skill, Veil Art aria, and sample lines. Rarities, elements and roles are from `data.ts`. The unit id is in brackets.

### 6.1 Itsuki Hayase, the Binder (protagonist; story-only, not a gacha unit)
- **Who:** 24. A night-shift QA tester on a mobile gacha in Tokyo, Tester #4071. Tired eyes, convenience-store hoodie (keeps it for the whole story, increasingly patched by Akari), cracked phone with 3% battery that never dies (a Veil anchor; payoff ch10).
- **Look (art, Kasting S01, `art/character-designs/concepts/s01-itsuki-hayase/`):** dark-brown hair, slightly oversized slate blue-grey hoodie (hood down, loose drawstrings), white tee, indigo jeans, tired eyes with soft eye bags, the cracked phone glowing in one hand. Akari's grey elbow patch from ch2; by ch10 the hoodie is half patched Veilforge cloth.
- **Ghost:** after his father left, he and his mother fought about him dropping out. He moved out and has let her calls go to voicemail for 14 months. He believes he is replaceable: "If I quit, they hire Tester #4072."
- **Lie:** *"I'm a background NPC. Bonds are transactions: you pull, you get, you use."*
- **Want:** go home and fix it with his mother before it's too late.
- **Need:** to believe a chosen bond is real, which means giving others the same choice he never had.
- **Truth:** *"I don't take. I ask. And I stay because I want to."*
- **Flaw:** conflict-avoidant. He hides behind jokes and game logic, and he treats people as kits ("she's a tank, she's support") until it hurts someone.
- **Skills:** [Binder's Ledger] (Unique, passive: reads full Veil Windows) · [Oath of Binding] (the Academy rite; makes chains) · [Seam Sight] (debug vision: sees the "seams", weak points in armour, spells and tears) · ch3 [Free Oath] · ch4 [Patch Note] (rewrites one field of a Veil Window for ten heartbeats at a Name Burn cost) · ch8 reveals [Forty Bells] (hidden counter) · ch10 Veil Art **[Oath Eclipse]**.
- **Arc:** ch1 binds Kairi by accident and is told "You didn't ask" · ch2 learns every hero's Home reads LOST and starts asking first (Vorr) · ch3 Homura chooses him and the first gold oath appears; Nyxara refuses all binding · ch4 the Headmaster dies; he finds the First's message in Japanese, "There's a way back." · ch5 **midpoint**: the Homeward Gate is real and he sees his mother's apartment, but the price is every bond · ch6 learns grunts are people and the Loom eats worlds; secretly agrees to meet the Sovereign · ch7 his secret makes him a hypocrite when Kohaku betrays them, and he is captured · ch8 **dark night**: offered home, his name burning, he is pulled back by friends who stayed with no anchor; Nyxara gives him his name back · ch9 leads the war his way, breaking masks, not killing · ch10 releases every oath, everyone stays, the fortieth bell rings, and he leaves his mother a voicemail through the gate instead of walking through.
- **Voice card:** modern and casual. He narrates his own panic ("okay, okay, okay"). He reaches for QA and gamer words (bug, patch, pity, drop rate, "that's not a feature") and goes plain when it matters. Polite to elders, sarcastic under stress. **Never says:** grand speeches until chapter 10, where he earns one. Calls Nyxara "Nyxara" (never a nickname) and the Sovereign "senpai", bitterly, then sincerely.
- **Binding rite (forced, ch1):** *"By the Veil and the Forge, by the forty bells — I name you. I take you. I keep you. Be bound."*
- **Veil Art [Oath Eclipse] (ch10 aria):**
  > *I didn't take you. I asked.*
  > *You didn't come. You chose.*
  > *Forty bells for forty yeses —*
  > *one sky, two moons, all of us —* ***OATH ECLIPSE!***
  - It follows **[Unbind All]** (ch10, new): *"Every name I hold, I hand back whole. / Every door I shut, I open. / I was only passing through — / not any more. Not as your keeper. / UNBIND ALL."* (The earlier draft lines "I don't take… I'm asking" and "open my hand" now live in these two chants.)
- **Sample lines:**
  - "I test gacha for a living. I know exactly how this works. You pull, you scream, you pull again. …Why is the sky doing that?"
  - "Your status says 'Home: LOST.' Mine says 'no signal.' I don't know which is worse."
  - "That's not a bug. That's a person."
  - (ch10) "You were never my pulls. You were my people. Go if you want. I'll still say your names."

### 6.2 Nyxara Mikazuki, The Moon That Hunts [nyxara] · Eclipse · Void · Finisher · featured banner: Moonhunt Festival
- **Look (art):** long silver-white hair, a crescent ornament, violet eyes, black and violet armour-dress, the sword Moonfall. *(The old story's "black hair, silver at the tips" is retired to match the art.)*
- **Ghost:** her moon was a living world. The Loom ate it, and the Sovereign carved the Hollow Moon from what was left. She "walked out" of the corpse alone.
- **Lie:** *"Anything I love, the dark eats. So I will love nothing and hunt instead."*
- **Want:** kill the Sovereign and break the Hollow Moon.
- **Need:** to let herself be someone's, and to protect a future instead of avenging a past.
- **Truth:** *"A moon is only dead if no one looks up."*
- **Flaw:** refuses all bonds and all help. Vengeance makes her reckless with her own Name Integrity.
- **Arc:** ch1 a reflection in the well, watching · ch2 steps out of the Moonwell with "Binder. I came to kill you." (Moonfall at his throat; she doesn't) · ch3 tests him in the Moonhunt boss fight; his Oath of Binding bounces off her (*Oath: binding rejected*); fights beside him against the Voidsworn by choice · ch4–5 travels "until the moon is avenged", deadpan foil to Homura; first laugh at the campfire · ch5 sees him tempted by home and pulls away · ch6–7 hunts ahead alone; arrives too late in ch7 · ch8 **the unbindable one binds herself**: she speaks a free oath, the first gold oath anyone has *offered* a Binder, and gives him back his burning name · ch9 faces Kuroha (both void, both moon-orphans) · ch10 breaks the Hollow Moon with the full Dead Moon aria, chooses to stay, and gets the final image beside him.
- **Voice card:** quiet, formal, slightly archaic. Short declaratives, lunar and tidal metaphors. Deadpan humour that takes a beat to land. **Never says:** "please", "sorry" or "I'm afraid" (until ch8, when she says all three). Calls Itsuki "Binder" until ch8, then "Itsuki".
- **Skill:** [Moonfall]. **Veil Art: [Dead Moon]**
  > *Moon of my birth, you are a grave I carry.*
  > *Every tide that fled you — I call them home.*
  > *I am what walked out when the light went under.*
  > *Fall, and remember being full —*
  > ***Dead Moon!***
- **Sample lines:**
  - "Binder. I came to kill you. …You are much less than I expected. I will wait."
  - "Homura. You are very loud. The moon has noticed."
  - "Do not bind me. Ask me. Then be prepared for the answer."
  - (ch8) "I am sorry. I am afraid. Please — take my name until you remember yours."

### 6.3 Homura Infernum, Heir of the Ember Throne [kael] · Eclipse · Flame · Vanguard · featured banner: Dragonheat Step
- **Look:** black hair, red eyes, red and black coat in flames. His left arm is the dragon.
- **Ghost:** his father took a dragon pact (brokered by a "kind traveller in ash", the Sovereign) to win a war. The dragon burned the kingdom and its crown. Homura survived because the dragon chose to live in his arm.
- **Lie:** *"A prince is his throne. Without a crown I'm nothing but a fire."*
- **Want:** rebuild the Ember Throne and restore his house's name.
- **Need:** to lead as service. His throne is the people behind him.
- **Truth:** *"No throne beneath me — only the ones behind me."*
- **Flaw:** pride, temper and showboating. He shouts to drown out guilt.
- **Arc:** ch3 summoned at the festival's grand rite by the Lantern Council (Tomoshibi's noble houses) who want a weapon (his ch3 aria sings the lie, "no throne beneath me — *and no one behind me*"; ch10 sings the truth), goes berserk (Dragonheat boss); Itsuki refuses to bind him by force and talks him down, and Homura **chooses** him, the first gold oath · ch4 rival-bickering with Nyxara and Aoi, the big brother of the company · ch6 learns the Sovereign brokered his father's pact and wants to burn Cinderhold; Itsuki stops him because the Hollows are people · ch7 holds the line while Garan falls · ch8 leads the company when Itsuki is taken ("a prince is the one who stays") · ch10 Ember Throne full aria with the new line, a fire-crown of the company's names.
- **Voice card:** loud, ALL-CAPS energy, royal "I", grand declarations and fire metaphors. A secret softie who brings food. **Never says:** "I can't". Calls Itsuki "my Binder" (which Itsuki hates), Nyxara "Moon-woman" and Aoi "little flame".
- **Skill:** [Ember Throne]. **Veil Art: [Dragonheat Ascension]**
  > *Crown of my father — I burned you myself!*
  > *Dragon in my arm — you never learned to die!*
  > *No throne beneath me — only the ones behind me!*
  > *Rise, Dragonheat — **EMBER THRONE!***
- **Sample lines:**
  - "WHO summoned me into a PARADE? Answer, before I make you confetti!"
  - "You didn't chain me. Why? …Then I choose you. Don't make me regret it, my Binder."
  - "Kneel? I don't kneel. I stand IN FRONT."

### 6.4 Seraphine Shion, Archivist of Unwritten Deaths [seraphine] · Eclipse · Bloom · Warden
- **Look:** long dark hair, lavender and white robes, floating pages and a quill.
- **Ghost:** she keeps the **Archive of Unwritten Deaths**, a book of endings that have not happened yet. Long ago she crossed out her own death, and now she cannot die. Everyone she knew is gone.
- **Lie:** *"If I edit carefully enough, no one I love has to fall."*
- **Want:** prevent every death in her book.
- **Need:** to let people choose their own endings, and to accept loss as part of love.
- **Truth:** *"A life is theirs to finish."*
- **Flaw:** control. She edits fate without consent, which mirrors forced binding.
- **Arc:** ch3 (Ink Cathedral) fights the company to stop Itsuki attending the festival, because her book says he dies there; she crossed out his name, and that is why he survives the stage · ch4 joins, and her ink makes the **Silent Aria** possible against Kuroha · ch5–6 Itsuki learns his ch10 death is still in her book and asks her *not* to cross it out · ch7 cannot save Garan (he asks her not to) · ch9 reveals the Archive holds the last words of the Sovereign's 999 · ch10 she does not edit Itsuki's death on page 402; she *reads it to him*. The death is real but symbolic: Tester #4071 and his road home die, and Itsuki chooses it.
- **Voice card:** soft, precise, scholarly. Speaks in footnotes and citations ("Margin note:"). Long elegant sentences, then one blunt line. **Never says:** contractions when upset. Calls Itsuki "Mr. Hayase", then "Itsuki" in ch10.
- **Skill:** [Margin Note]. **Veil Art: [Unwritten Deaths]**
  > *Page without a date. Ink without a hand.*
  > *I find the line where you fall —*
  > *and I draw it through.*
  > *Forgive the edit. Live past the margin.*
  > ***Unwritten Deaths.***
- **Sample lines:**
  - "Margin note: you die at the festival, Mr. Hayase. Page four hundred and two. I would prefer you did not."
  - "I have read ten thousand endings. Not one of them asked my permission. I never asked theirs."
  - "Then I will not cross it out. I will only stay and read with you."

### 6.5 Vorr, The Unnamed [vorr] · Eclipse · Storm · Bulwark
- **Look:** white hair, horns, golden eyes, chained bare chest, storm-lightning.
- **Ghost:** an oni of Raikō who gave his name to the storm so it would stop eating his city. The storm stopped eating and never stopped raining. The Sovereign then took the gate and leashed the storm, so the chains he wears are what is left of the bargain.
- **Lie:** *"I am only the wall. Walls do not need names."*
- **Want:** guard the Unnamed Gate until the storm returns his name.
- **Need:** to accept a name freely given. Belonging is not earned by suffering.
- **Truth:** *"A name is what the people you protect call you."*
- **Flaw:** self-erasure. He speaks of himself in the third person ("this one") and will not ask for anything.
- **Arc:** ch2 boss at the Unnamed Gate; Itsuki's Ledger shows *Name: SEALED BY CONTRACT (STORM)*; Itsuki *asks* instead of binding, and Vorr joins on one condition, "when the rain stops, let this one go home" · ch3–8 the gentle giant: carries Toma, lets children climb him, holds doors · ch9 at Stormgate he faces his own Onikage Host and Jin's grief; the company and the Raikō refugees **name him** (the children's name sticks, see the outline) · ch9 the new Star Chain aria uses "I" · ch10 the rain stops; he says his name to the clear sky and keeps the old promise his own way: "The rain stopped. I am home." **Story name from ch9: Raigo** (data name stays `Vorr` unless Raf approves a rename).
- **Voice card:** few words, slow and low. Third person ("this one"). Storm and stone imagery, gentle with small things. **Never says:** "I". Saying "I" is his arc's final word in ch9.
- **Skill:** [Star Chain]. **Veil Art: [Thunder Without a Name]** (renamed after ch9)
  > *This one gave its name to the storm so the city could sleep.*
  > *Storm — this one does not want it back tonight.*
  > *Only remember whose sky this is.*
  > ***Star Chain!***
- **Sample lines:**
  - "This one is a wall. Walls do not answer questions. …Ask again. Slower."
  - "The little cartographer is tired. This one will carry him. Do not tell him."
  - (ch9) "…I. I am called Raigo. They decided. I accept."

### 6.6 Kohaku, Nine-Ribbon Thief [lunette] · Nova · Bloom · Skirmisher
- **Look:** blonde fox-girl with fox ears and tail, pink and white outfit, ribbon blades, cherry blossoms. *(Restored to her roster lore and art. No longer the old story's stern archivist. Kasting/Gamer are revamping her look (orange fox, red and white kimono, per docs/casting); scripts describe her by fox ears, tail and ribbon blades so either look works.)*
- **Ghost:** she was the Sleeve God Ōhiru's pet for three hundred years, and stole her ninth tail (her freedom) from the god's sleeve. Every pact she has made since has ended with someone owning her, so she steals the ending first.
- **Lie:** *"Everyone sells you eventually. Sell first."*
- **Want:** never be owned again, and buy her tail free of Ōhiru's claim for good.
- **Need:** to trust, and stay for an ending she didn't steal.
- **Truth:** *"Some endings are worth staying for."*
- **Flaw:** betrayal as reflex. Charming lies.
- **Arc:** ch2 (Lantern Market) sells stolen Name Shards and steals *Itsuki's* name for fun (his Ledger shows *Name: ———*), a comedy chase; she returns it for "a story" and joins "for the plot" · ch3–6 genki comic relief, fixer and liar; quietly guards the younger kids · ch6 Ōhiru's hunters find her, and her Ledger shows *Oath: chain → Ōhiru (claim)* · ch7 **betrayal**: she leads the company into the Thornwild and trades Itsuki's name to Ōhiru (who sells it on to the Sovereign) for her tail · ch8 sees what she did and *steals the ending back*: she breaks into the Ashen Throne's vault and returns his name-shard · ch9 earns back trust the hard way, and Toma is the last to forgive her · ch10 "steals the ending" of the Sovereign's rite at the key moment, then stays.
- **Voice card:** bubbly, teasing and fast, with sing-song phrasing, "nya~"-free (she's a fox, she will tell you), "Binder-kun", and merchant talk (price, deal, receipt). Drops to cold, short sentences when cornered. **Never says:** "I trust you" until ch10.
- **Skill:** [Ribbon Theft]. **Veil Art: [Nine-Tail Encore]**
  > *One for the god, two for the road, three for a lie I liked —*
  > *four, five, six for the ones who sold me —*
  > *seven, eight — for the ones who didn't —*
  > *and nine for the ending I'm stealing! **Ribbon Theft — Encore!***
- **Sample lines:**
  - "Your name? Oh, this cute thing? Found it. Finders keepers, Binder-kun~"
  - "Everyone's got a price. Mine's just… higher. And earlier."
  - (ch8) "I sold you. I know. So I'm stealing you back. Don't thank me — that's how I'll know you're still mad."

### 6.7 Akari, Mend of the Gate [wynn] · Blaze · Bloom · Warden
- **Look:** dark curly hair, gold and white Mender robes, a lantern.
- **Ghost:** three years ago, at the Seawall Tear, she closed the lantern on Kaien's squad on the Headmaster's order. Kaien was her student.
- **Lie:** *"Miracles get people killed. Only procedure saves them."*
- **Want:** keep the Academy's children alive, by the rules.
- **Need:** to forgive herself, and to trust what can't be measured, the heroes and the boy who calls them.
- **Truth:** *"Mending isn't winning. It's staying."*
- **Flaw:** cynicism and rigid caution. She mothers by scolding.
- **Arc:** ch1 the Mender who patches Itsuki's hoodie and scolds him for binding · ch4 Kaien kills the Headmaster in front of her; she becomes acting head and has to step back again, and this time she chooses to step *forward* · ch8 faces Kaien and confesses (she closed the lantern on his hand); her lantern, held high, lights the breakout · ch10 "Mend Lamp" holds the last tear long enough for Kaien's choice.
- **Voice card:** brisk, practical, older-sister register. Questions as orders ("Did you eat?"), medical shorthand. **Never says:** "miracle" without scorn (until ch10). Calls Itsuki "Hoodie".
- **Skill:** [Mend Lamp]. **Veil Art: [Lantern Till Morning]**
  > *Small light. Small door. Small hand to hold it shut.*
  > *I don't need a miracle —*
  > *I need till morning.*
  > ***Mend Lamp.***
- **Sample lines:** "Sit. Bleed quietly. I'll be with you in a minute." · "You *bound* her? Without asking? Hoodie, that's how wars start." · "I stepped back once. I'm not doing it twice."

### 6.8 Toma Arata, Ink Mile [toma] · Spark · Storm · Skirmisher
- **Look:** black hair, dark coat, compass-knife, ink-stained fingers.
- **Ghost:** a Spark-rank scholarship boy, ranked last at Appraisal, invisible next to Aoi.
- **Lie:** *"Sparks are background. The story's about Eclipses."*
- **Want:** be recognised by the Academy and by Aoi, and matter.
- **Need:** to see that ordinary courage counts, because the map is what gets everyone home.
- **Truth:** *"The map is wherever I'm running."*
- **Flaw:** self-deprecation, and jealousy he jokes away.
- **Arc:** ch1 Itsuki's first friend ("you're a background character too? Nice"), a mirror of Itsuki's own lie · ch4 writes the Silent Aria on his maps and saves the Academy's retreat · ch5 maps the Drowned Reach from memory · ch7 refuses to forgive Kohaku and keeps the **roll of names** (the company's name-book) · ch8 maps the way into the Ashen Throne for the rescue · ch10 his "Margin Run" draws the route through the Loom, and the epilogue roll begins "Toma Arata, cartographer".
- **Voice card:** fast, nervous, funny. Run-on sentences when excited, sudden silence when hurt. Map metaphors. **Never says:** "I'm important." Calls Itsuki "Itsuki" from minute one.
- **Skill:** [Margin Run]. **Veil Art: [Ink Mile]**
  > *North is a guess. South is a rumour.*
  > *The edge of the page is just where I stopped being scared.*
  > *The map is wherever I'm running —* ***Margin Run!***
- **Sample lines:** "Okay so — left is lava, right is Legion, and straight ahead is 'here be oh no'." · "Spark rank. Bottom tier. Still here." · "I'm writing your name down. Everyone's. If anyone forgets, it's in the book."

### 6.9 Aoi Ren, First Form [aoi] · Spark · Flame · Duelist
- **Look:** magenta hair, white and red academy coat, katana.
- **Ghost:** the Academy's top student, who idolised Kaien. Roster lore: "the rift has not frightened him yet. Give him a year. Or a single Eclipse."
- **Lie:** *"Talent is enough. Fear is for lesser students."*
- **Want:** prove he is the best by beating the Binder, and later Kaien.
- **Need:** to be afraid and act anyway, and to fight *with* people.
- **Truth:** *"First form isn't the first kata. It's the first step taken scared."*
- **Flaw:** arrogance hiding brittle fear.
- **Arc:** ch1 duels Itsuki at Gate Drill and Tetsu's Alley · ch3 sees Homura and Nyxara (an Eclipse) and breaks · ch4 freezes in front of Kaien; the Headmaster dies covering him · ch4 end, joins the company out of guilt · ch8 duels Kaien again, scared, and wins by protecting Toma instead of attacking; Kaien spares him and defects · ch10 holds a door with Toma, a Spark pair.
- **Voice card:** clipped, formal kendo-club arrogance, then cracking. **Never says:** "help" until ch8. Calls Itsuki "Outsider", then "Itsuki".
- **Skill:** [Academy Form]. **Veil Art: [Form Zero]** — *"First form. First fear. First real step. Academy Form — Zero!"*
- **Sample lines:** "An outsider with a phone. And they call *you* Eclipse." · "My hands are shaking. Good. Then this time it counts."

### 6.10 Kairi, Kraken Oath [brine] · Blaze · Tide · Vanguard
- **Look:** dark-skinned pirate captain, tricorn, hook, kraken tattoo that moves.
- **Ghost:** she tattooed a kraken so it would stop sinking her crew. It kept its word and takes "a share of every fight". She is pulled through mid-storm with her ship *Saltwife* and crew.
- **Lie:** *"Every bond's a contract. Read the fine print or drown."*
- **Want:** get her crew home.
- **Need:** home is the crew, wherever *Saltwife* floats.
- **Truth:** *"A ship's not where it's from. It's who's aboard."*
- **Flaw:** mercenary distrust, a tsundere about loyalty.
- **Arc:** ch1 her ship bursts out of the Academy lake (Captain on the Dock); Itsuki binds her by accident, a grey chain, and she is furious ("You didn't ask.") · ch2–4 the reluctant sailor-for-hire · ch5 sails the Drowned Reach and meets Mizuki, her old first mate · ch6 asks Itsuki to *unbind* her, and he tries and can't (forced chains don't open from the Binder's side; seeds ch10) · ch10 when he releases every oath, she is the first to re-swear: "Fine print's mine this time."
- **Voice card:** salty, sardonic and loud, with nautical slang. Contracts and shares. Calls Itsuki "Landlubber" and "Binder", then once, in ch10, "Captain". **Never says:** "thank you" straight (she says "noted").
- **Skill:** [Kraken Wake]. **Veil Art: [Share's Due]** — *"Share's due, you greedy old thing. Take the fight — leave the crew. Up from the ink — **Kraken Wake!**"*
- **Sample lines:** "You yanked my whole ship through a puddle, and you're asking if I'm *okay*?" · "Noted." · "Fine print's mine this time, Captain."

### 6.11 Kuroha, The Quiet Gate [sable] · Eclipse · Void · Finisher (villain → ally, ch9; future banner)
- **Look:** long black hair, violet eyes (one stitched shut), black and purple dress-armour, the Mute Hook.
- **Ghost:** the Sovereign's last summons, 200 years ago. Her world was swallowed by the Loom. She stitched one eye shut so the rift would speak only to her, and now she hears every swallowed world screaming.
- **Lie:** *"Silence is mercy. End the Veil and the screaming stops."*
- **Want:** complete the Last Rite.
- **Need:** to listen, because the voices ask to be *remembered*, not silenced.
- **Truth:** *"Hush is not the same as peace."*
- **Flaw:** fatalism and quiet cruelty.
- **Arc:** ch3 appears at the festival; Mute Hook drinks the chants · ch4 the Quiet Gate boss: a silence that stops all arias, beaten by the Silent Aria · ch6–8 the Sovereign's patient blade · ch9 Itsuki's Ledger reads her Home field as *"LOST — 4,112,906 voices"*; Seraphine and Itsuki name the first voices aloud, and she hears them *quiet* when named; she turns · ch10 opens the Quiet Gate *for* the company.
- **Voice card:** whisper-soft, lullaby cadence, ellipses, "hush". Sound and silence metaphors. Calls Itsuki "little bell". **Never says:** anything loud. Her one shout, in ch9, is a name.
- **Skill:** [Mute Hook]. **Veil Art: [Quiet Gate]** — *"Hush, little world. I hear you. No one else needs to… **Quiet Gate.**"*
- **Sample lines:** "Shh… little bell. You ring so loudly." · "Every stitch you lay is a door. I am only closing them." · (ch9) "…They stopped. When you said her name — she stopped screaming."

### 6.12 Kaien, Split Current [dren] · Nova · Tide · Vanguard (villain → ally, ch9; dies ch10)
- **Look:** dark hair, green tide-coat over an old academy mark, chain-needle.
- **Ghost:** the Seawall Tear, three years ago. The Academy stepped back and sealed him in with his squad. He crawled out alone.
- **Lie:** *"Anyone who steps back leaves someone behind. So nobody steps back."* (That is why he stitches people to tears.)
- **Want:** make the Academy pay, and serve the Sovereign's rite so nobody is ever abandoned to a tear again.
- **Need:** to forgive, and to let *others* step back.
- **Truth:** *"Someone has to stay so everyone else can go — and it should be someone who chooses."*
- **Flaw:** bitterness and cruelty dressed as fairness.
- **Arc:** ch1 leads the night raid for the Binder · ch4 kills Headmaster Amakura and breaks Aoi · ch8 duels Aoi, sees Aoi protect Toma the way no one protected his squad, spares him and defects; Akari's confession · ch9 joins · ch10 **pins himself** to the closing Loom-tear with his own chain-needle so everyone else can step back. His motif reverses.
- **Voice card:** dry, sardonic, sea and current metaphors. Calls Itsuki "Binder", then "kid". **Never says:** "sorry", until his last line.
- **Skill:** [Chain Needle]. **Veil Art: [Split Current]** — *"Stay. Don't step back. Not this time… **Chain Needle.**"* (In ch10 he chants it to himself.)
- **Sample lines:** "The Academy taught me one thing: when it's bad, they step back." · "Go on, kid. Step back. That's an order from your senior." (ch10, last line: "…Sorry, Akari. Close it.")

### 6.13 The Ashen Sovereign, Kanata Shiraishi (antagonist; story-only)
- **Look:** a youthful face with 300-year-old eyes, an ash-grey coat, a skull-and-crown circlet. He wears a 1999 digital watch that stopped at 4:44.
- **Ghost:** summoned at 17. He bound 999 heroes, the "Thousand-less-One", who died in the First Unmaking holding back the Loom. He never heard their last words.
- **Lie:** *"Every bond made through the Veil is a chain. The only kindness is to burn it."*
- **Want:** perform the **Last Rite**: burn the Veil and starve the Loom forever, and go home. The cost is every bound soul and every Seamland fragment, about half the world.
- **Need:** to accept that his companions *chose* him, and to grieve instead of erasing.
- **Truth (reached in ch10):** *"They stayed because they wanted to."*
- **Why he's partly right:** the Loom *does* eat worlds, forced binding *does* feed it, and summoning *is* abduction. Itsuki agrees with all of this in ch6.
- **Methods:** the Ash Forge hollows the willing and the unwilling into faceless soldiers ("they feel nothing now; I gave them that"). He is courteous, gives tea, and never lies.
- **Voice card:** gentle, tired, kind. Calls Itsuki "kouhai". Uses 90s references (a dead Tamagotchi, a payphone, "my mother's curry"). **Never says:** "evil", "conquer" or any villain cliché.
- **Veil Art: [Ashen Coronation]**
  > *Nine hundred ninety-nine names upon my crown —*
  > *nine hundred ninety-nine graves I never visited.*
  > *Ash, be my crown. Crown, be my grave.*
  > *Let no one ever be called again —* ***Ashen Coronation.***
- **Sample lines:** "Sit, kouhai. The tea is from home — well. It tastes like home, if you don't remember home very well." · "You think I'm the villain. I think I'm the only one who did the math." · (ch10) "…They wrote to me? All of them?"

### 6.14 Supporting company
**Tsubame, The Hawk's Errand [pell] · Spark · Storm · Skirmisher.** Brown hair, hawk named **Kaze**. *Want:* finish every errand. *Need:* to rest, since she is not the hawk. *Flaw:* martyr-scout. *Arc:* ch1 Gate Drill sparring partner · scouts every chapter · ch7 Kaze is wounded scouting the Thornwild · ch9 her hawk-line catches Kuroha's wavering. *Voice:* curt field reports, then a warm aside. "Two Legion, one brute, a cat. The cat's neutral." *Aria [Hawk Dive]:* "Eyes ahead. Wings behind. Errand's not over — **Dive!**"

**Fuyuka, Antler Mile [ylva] · Blaze · Tide · Marksman.** White hair, antlers, ice bow grown from winter wood. *Ghost:* the only survivor of Shirofuyu, whose frozen dead became the Rimeguard. *Lie:* "I should have frozen with them." *Want:* put her people to rest. *Need:* to forgive herself for surviving. *Arc:* ch2 met hunting Rimeguard scouts on the Frost Mile (she thinks the company are slavers) · ch5 joins; shoots the Winter Regent, her own queen, and names every winter · ch10 her arrows carry the Rimeguard's returned names. *Voice:* sparse, ritual and cold, then rare dry humour. Counts winters. *Aria [Antler Shot]:* "River-stand. Chapel-herd. Rot-string. This one. I name every winter — stay frozen. **Antler Shot.**"

**Seiran, The Last Dose [ivyne] · Blaze · Void · Warden.** Green hair, glass lance of serum. *Ghost:* she saved a city with a serum no one consented to, and the city hated her. *Lie:* "Survival justifies everything." *Want:* cure the **Hollowing** in Cinderhold. *Need:* consent, to ask first. *Arc:* ch3 met at the Ink Cathedral as Seraphine's opposite (cure vs. edit) · ch6 joins in Cinderhold; her serum can restore names but she learns to ask · ch9 restores the first Onikage soldier who *asks*. *Voice:* clinical, dosage-precise and dry. "Dose: exact. Consent: — ah. Recorded." *Aria [Green Measure]:* "Dose: exact. Consent: given. Mercy, measured in glass — **Green Measure.**"

**Tetsu, Workshop Saint [puck] · Blaze · Flame · Vanguard.** Orange hair, goggles, a hammer that is also a wrench (mostly a hammer). *Want:* keep Tomoshibi's dead workshop district breathing out of spite. *Need:* to build for people, not against loss. *Arc:* ch1 Tetsu's Alley, fixing a tear with a hammer and losing · ch4 joins; builds the "Bell Engine" lantern-amp · ch10 the Bell Engine lets the fortieth bell be heard across the battlefield. *Voice:* loud, cheerful, technical nonsense. "Is it broken? Excellent. Now it's MINE." *Aria [Steam Hammer]:* "Pressure up! Valves screaming! Blessed be the spare part — **STEAM HAMMER!**"

**Jin Kurogane, Rain Sword [jin] · Nova · Flame · Duelist.** Black hair, red coat, two swords. *Ghost:* retainer of Raikō's lord. The gate fell eleven years ago, and the rain has not stopped since. He has not sheathed his blades. *Lie:* "Vorr's bargain failed us. Nothing given to the storm comes back." *Want:* free his lord's retainers (the Onikage Host). *Need:* to stop blaming Vorr and grieve. *Arc:* ch3 the Lantern Council (Tomoshibi's noble houses)' hired blade at the Dragonheat stage, beside Homura · leaves the nobles in ch3 and swears to return when the rain calls him · ch9 rejoins at Stormgate and frees the Onikage with Vorr · ch10 the rain stops and he sheathes for the first time. *Voice:* terse, formal samurai cadence, rain imagery. "The rain has not stopped. So neither have I." *Aria [Rain Cut]:* "Rain on my lord's gate — eleven years unsheathed. Two draws. One answer. **Rain Cut.**"

**Mizuki, Duelist of the Black Tide [mira] · Nova · Tide · Duelist.** Azure hair in a side ponytail, white-and-navy naval coat with gold epaulettes, rapier. Fences on the decks of sunk ships. "The sea keeps score, and she is ahead." *Ghost:* Kairi's former first mate, left behind when *Saltwife* fled a kraken in their home world, and pulled into the Drowned Reach. *Want:* to beat Kairi's score. *Need:* forgiveness, given and received. *Arc:* ch5 duels Kairi on a sunk deck in the Drowned Reach, then joins · ch10 holds Kairi's flank. *Voice:* playful, theatrical, keeps score aloud. "That's seventeen to me, Captain." *Aria [Coral Waltz]:* "Three steps for the drowned, one riposte for the living — no apology. **Coral Waltz.**"

**Shiden, The Feathered Barrel [rook] · Nova · Storm · Marksman.** Shaggy ash-grey hair, gunmetal long coat under a mantle of raven feathers, rifle older than the city. "Only takes shots he can live with. That list is short." *Ghost:* he was a Cinderhold Legion marksman before the Hollowing, and his squad was hollowed. *Want:* shoot the Sovereign. *Need:* the shot he can live with is the one that saves, not the one that kills. *Arc:* ch6 the rooftop saint of the Cinderhold resistance, joins · ch8 covers the rescue · ch10 his "Ash Line" shatters the Sovereign's crown, not his head. *Voice:* weary, minimal and dark-funny. "One shot. One I can live with. Rare, these days." *Aria [Ash Line]:* "The list is short. You're not on it. **Ash Line.**"

**Garan, The Walking Shrine [halden] · Nova · Bloom · Warden.** Stone-skinned monk. The beads at his throat are small worlds he promised to carry until they heal. *Want:* to keep his promise to the beads. *Need:* to let someone else carry them. *Arc:* ch2 the Moonwell's shrine-keeper, joins · ch3–6 the company's calm centre, its tea and its grandfather · ch7 holds the collapsing Thornwild gate and turns fully to stone; he gives his beads to Itsuki ("carry them a while"), **a permanent loss** (confirmed by Raf) · ch10 one bead holds a world small enough to heal, and Itsuki lets it go into the sky. *Voice:* slow, warm, proverbs and tea. "A mountain is just a stone that decided to stay." *Aria [Planet Bead]:* "Small worlds at my throat — heal a little longer. I will carry you. **Planet Bead.**"

### 6.15 NPCs and story-only cast
- **Headmaster Gensai Amakura** (look: Kasting S02, `art/character-designs/concepts/s02-gensai-amakura/`: tall and upright, long white hair in a low ponytail and a long white beard, academy whites and greys with a charcoal stole, a tall cane with a seal-key head, a ring of vault keys, an amber lantern charm at the hip, scarred right hand): Ash Academy's head, a descendant of the First's companions, and keeper of the vault. Gruff and ruthless for the greater good. He made the Seawall call. Dies covering Aoi in ch4. *Line:* "A school is a promise to the future. Sometimes the future costs a class."
- **Lord Shirobara** (look: Kasting S03, `art/character-designs/concepts/s03-lord-shirobara/`: swept-back silver hair, clean-shaven, navy-black outer robe over a white inner robe with gold trim, white-rose crest and boutonnière, a folding fan with a white rose outlined in silver): head of House Shirobara on the Lantern Council, Urara's father; runs the Dragonheat rite in ch3. Pleasant smile, cold eyes.
- **The Winter Regent**: Shirofuyu's frozen queen, bound to the Homeward Gate. Boss of ch5. Fuyuka's aunt.
- **Ōhiru, the Sleeve God**: a vast antlered presence of sleeves and branches. Boss of ch7. It wants Kohaku back and buys names.
- **The Storm-Taishō**: commander of the Onikage Host. Jin's former lord, hollowed. Elite boss of ch9.
- **Itsuki's mother, Hayase Michiko**: heard only in voicemails (the phone at 3%). Her 14 months of messages are the emotional spine of the "home" want.

## 7. Relationship map (key dynamics)
- **Itsuki ↔ Nyxara**: the one who binds and the one who can't be bound. Their bond grows by choice alone, so it is the thesis of the story. **The romance is open** (Raf, 17 Dec): slow-burn from enemies to partners, confessed in ch8, with full beats in §10.
- **Nyxara ↔ Homura**: moon and fire, deadpan and shouting. Comic rivals who become each other's guard.
- **Seraphine ↔ Seiran**: edit vs. cure; both learn consent.
- **Akari ↔ Kaien**: teacher and abandoned student, a wound that closes in ch8–10.
- **Aoi ↔ Toma**: prodigy and nobody; the Spark pair at the end.
- **Kairi ↔ Mizuki**: captain and the mate she left.
- **Vorr ↔ Jin**: the bargain and the grudge, healed when the rain stops.
- **Kohaku ↔ Toma**: the betrayal he can't forgive until he does.
- **Itsuki ↔ the Sovereign**: two summoned boys, the road not taken. "Senpai" and "kouhai".
- **Kuroha ↔ Nyxara**: two moon-orphans who chose silence and hunting.

## 8. Recurring motifs and devices
- **The phone at 3%**: it never dies until it's no longer needed: 3% (ch1–5), 2% (from the end of ch5 through ch8), 1% (ch9). His mother's voicemails, 14 months unanswered (61 at the start of ch1, 62 by its end). Ch10: through the gate's last opening it plays her first voicemail in full; he calls back, gets her voicemail, leaves his own message, and the phone dies at 0%.
- **The Forty Bells**: a hidden counter in {binder}'s Ledger, revealed in ch8. A bell rings when someone chooses a bond freely, for him or in his sight; chains never ring. (Bell 17, Kohaku stealing his name back in the vault, is chosen *for* him.) **Slow reveal (series rule, after Red Pen c01 S10 / c02 S2):** ch1–2 show only an unreadable gold flicker with each bell; ch3's gold oath flares the first readable numeral (5) for everyone; ch4–7 show the numeral without explanation; ch8 names it and adds the "/40". Ledger: 1–15 by ch6, 16–18 ch7–8, 19–21 ch9, 22–39 the re-sworn company and 40 {binder} staying (ch10). Reward offered at 39: a safe Homeward Gate, declined; the Veil answers with Oath Eclipse.
- **Self-sworn oaths (ch10)**: after Unbind All the company swear as themselves, not through the Veil ("Through the Veil: NO · Unravel: — · Release: either side"). The Loom can't eat them.
- **Grey chain vs. gold oath** on Veil Windows: the visual thesis.
- **Name Integrity %**: the cost made visible.
- **Toma's roll of names**: the company's book. Every chapter adds names, and the epilogue reads them.
- **Campfire level**: each chapter has one quiet meal scene.
- **The hoodie**: Akari keeps patching it. By ch10 it is half Veilforge cloth.

## 9. Player name: swappable tokens (for Claude and every writer)
The protagonist is renamable. Scripts and Chronicle bodies **never hard-code "Itsuki" or "Hayase"** in lines or narration. They use:
| Token | Default | Used for |
|---|---|---|
| `{binder}` | Itsuki | given name: what friends, his mother and narration call him |
| `{binderFamily}` | Hayase | family name: Seraphine's "Mr. {binderFamily}", formal address, appraisal records |
| `{binderFull}` | Itsuki Hayase | status screens (`Name: {binderFull}`), the Ledger, formal introductions |
- **Speaker ID** in scripts: `binder` (display label "{binder}"). Inner monologue uses the same speaker in *italics*.
- Nicknames are not tokens and never change: "Hoodie" (Akari), "Binder"/"Binder-kun", "Outsider" (Aoi), "Landlubber" (Kairi), "my Binder" (Homura), "kouhai" (the Sovereign), "little bell" (Kuroha), "Tester #4071".
- Lines written so that **any name works**: no puns on "Itsuki", no kanji jokes. The ch2 stolen-name gag reads the token back as `———` and is funnier with a custom name.
- Code note: Claude should add a fill helper (e.g. `fillBinder(text, profile)`) used by the Chronicle reader, defaulting to Itsuki / Hayase when no name is saved.

## 10. Open romance track: {binder} × Nyxara (Raf, 17 Dec)
Slow burn, enemies to partners. The rule of the story applies to love too: **it only counts if it is chosen**. Nothing is forced, nothing is fan-service at her expense, and her deadpan stays intact even when she is in love.
| Ch | Beat |
|---|---|
| 1 | A reflection in the lake, watching him. He sees her once and can't stop thinking about it ("That wasn't a reflection. That was a look."). |
| 2 | Sword at his throat: "Binder. I came to kill you." He says the stupidest true thing ("…you're really pretty for a death threat") and regrets it instantly. |
| 3 | She shadows him, eats festival skewers beside him in silence. His binding bounces off her, then she fights beside him by choice; back-to-back in the eclipse. "You are less than I expected. …You are also more." |
| 4 | The first laugh, **silent**: under Kuroha's dome, at Homura and Kohaku's mime-fight; only {binder} sees it, and makes it his quest to hear it out loud. She sits beside him on watch, unasked: "A name is not so long that you can spare letters." |
| 5 | Her first laugh **out loud** (at Homura's snow-crown, campfire). Midpoint: she sees him reach for the Homeward Gate and his mother's apartment. She says, plainly, "I do not want you to go," and walks away before he can answer. |
| 6 | A rooftop in Cinderhold; she asks what his mother is like (she doesn't yet talk about her own moon). An almost-kiss, interrupted by Shiden's rifle shot. |
| 7 | She hunts ahead alone; arrives too late as he is taken. The only time she screams. |
| 8 | The unbindable one offers herself: the first offered gold oath, and her name to anchor his. Confession in her register ("I am sorry. I am afraid. Please"), and his, plainly. **First kiss.** He calls her Nyxara. He notices she has used his name before: "Twice. You were not listening properly." (once in ch5, once in ch6; otherwise "Binder" until ch8). |
| 9 | Partners in battle; she faces Kuroha "for a future, not a grave", and wins because she is not alone. |
| 10 | Dead Moon breaks the Hollow Moon and frees two survivors of her world. She re-swears last of the company (bell 39): "Wherever you are standing. That is where I will be." The voicemail mentions "someone I want you to meet" while she pretends not to listen. Final image: dawn, the full moon setting, her hand in his; she finally describes her moon; "I will keep saying it. Are you listening properly?" |

## 11. Cameos from the art folder (names from Kasting's docs/casting/roster-tracker.md)
Cameos are short, in-character appearances that hook future banners. **Names are Kasting's** and may still change while designs are revamped; if a tracker entry changes, update the scripts by find-and-replace. Designs with no tracker name are marked `TODO(Kasting): name` in the scripts.
| Ch | Cameo (tracker ID, name) | Role in the story |
|---|---|---|
| 1 | N13 Tsumugi Haguruma | Ash Academy second-year with drones; films the duel; helps Tetsu in the alley |
| 1 | W02 Hinata Ori, W09 Shizuku Rei | Academy drill-line students (shield wall in the night raid) |
| 2 | V05 Otoha Sagiri, N05 Sachi Usami | Lantern Market: Otoha runs the knife stall Kohaku robs; Sachi runs the dice table |
| 2 | V03 Amane Kiyomiya | Moonwell temple healer, Garan's shrine apprentice |
| 2 | V14 Raika de Ventisca | glimpsed on the Frost Mile, a Rimeguard North spellblade tracking the same scouts (seeds ch5) |
| 3 | V08 Urara Shirobara | daughter of the Lantern Council house that runs the Dragonheat rite; turns on her father |
| 3 | N11 Neiro Utashiro | the festival's singer; her song is what Kuroha's Mute Hook drinks first |
| 3 | V02 Hiiro Favilla | an Ember Throne exile in the festival crowd who recognises Homura ("…my prince?"); seeds a side story |
| 4 | W01 Suzume Kogane (+ Tsumugi, Hinata, Shizuku) | Academy students in the exile; Suzume guards first-years |
| 5 | N08 Hazuki Tamaru; V14 Raika de Ventisca, V15 Saeka de Colmillo | Hazuki runs the Reach salvage harbour; Raika and Saeka hunt with Fuyuka |
| 6 | N07 Tachikawa Mineko | Earthborn resistance quartermaster in Cinderhold ("Per my last spell…") |
| 7 | V13 Wakaba Espina, N09 Chikage Hacha | Thornwild allies who guard the back trail |
| 8 | V08 Urara (embassy plans), W01 Suzume, W02 Hinata, N13 Tsumugi, N07 Mineko | the breakout crew |
| 9 | N01 Yaeko Kitō, N02 Ageha Sumizome, N12 Akira Desertrix | Onikage Islanders who never took the mask; a Voidsworn defector |
| 10 | V01 Ruri Caelestis, V04 Miya Veneficia, N17 Mayumi Ceiba, N10 Hisame de Invierno (+ every earlier cameo in the allied host) | Dead Moon survivors freed from the Hollow Moon; Thornwild and Rimeguard North contingents |

## 12. Name flags (open for Raf; not changed in the scripts)
- Kasting's review (docs/casting/review.md) flags **Kaien** (a famous character name from another franchise) and **Jin Kurogane** (an exact full-name match) and proposes **Wataru Hōsen** and **Jin Amaya**. Scripts use the current `data.ts` names so `joins` stays valid. If Raf approves the renames, it is a find-and-replace across `docs/story` plus Claude's `data.ts` change.
