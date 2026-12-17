# Chapter 1 review · The Fortieth Pull (c01.md v1.1)

Reviewer: **Red Pen** (independent critic). Read cold against \`bible.md\` v2 and \`outline.md\` v2. Script not edited.
Scope: \`docs/story/chapters/c01.md\`, all 15 levels plus the continuity log. Line numbers refer to c01.md at commit 401dbef.

---

## Verdict

**Short version:** a strong isekai opener with a real emotional turn, one broken clock, and a handful of lines that explain what the scene already showed.

**What an anime fan would roll their eyes at:**
- The clock. The tear happens "before dawn" (1-6), then it's "midnight" (1-8), the raid is "an hour later" (1-13), and at pre-dawn he calls it "Day one" (1-15). Time runs backwards in the middle of the chapter.
- The narration insisting the *Saltwife* "Sunk in her own world" (1-8) when Kairi says two lines later she was "in a storm off Gullhallow" (1-9), and the bible agrees with Kairi.
- The two places where he spells out the chapter's point right after the scene made it: "Bonds are transactions. You pull, you get, you use." (1-12) and "That's what a Mender *is*." (1-13).
- Small AI tells: pet "which is worse" tags, "not cruel, which is worse", and a recap list that reads like a log entry.

**What an anime fan would screenshot:**
- The Veil Window over his head in the courtyard: "Congratulations. You are the pull." (1-2, l.109).
- Tsubame: "Tear, one. Small. Aoi, one, inside the cordon. Idiot, one. Same as Aoi." (1-6, l.301).
- The kraken binding CG, the chant "I name you. / I take you. / I keep you. / *Be bound.*", and the flat, cracked bell (1-11).
- Kairi: "I'd have pulled it. I'd have pulled it, if you'd asked." … "**You didn't ask.**" (1-12, l.537–540).
- Kaien: "You held it longer for them than you did for us." and *"Welcome home, kouhai."* (1-14).
- The moon in the lake CG and "…Hi?" (1-15).

---

## Must fix

### M1. The chapter's clock runs backwards (1-6 → 1-8 → 1-13 → 1-15)
- **1-5** heading/body, l.250: "That night Toma Arata… finds {binder} on the infirmary roof."
- **1-6**, l.294 and l.296: "Before dawn a tear opens in Tomoshibi's old workshop district…" / "[BG: Tetsu's Alley, pre-dawn. …]"
- **1-7**, l.328, Tetsu: "I've had it on a leash since midnight!"
- **1-8**, l.381 and l.383: "**Chronicle body:** Midnight. The Academy lake…" / "[BG: Academy lake, midnight. …]"
- **1-8**, l.402, Toma: "He fell out of the sky this morning!"
- **1-13**, l.567: "The real attack comes an hour later."
- **1-15**, l.665: "Dawn is still an hour away." And l.671: "*Day one. Fell out of the sky. …*"

**Why it fails:** after the first night on the roof, "before dawn" can only mean the morning of day two, and "midnight" after that is day two's midnight, so "this morning" and "Day one" can't both be true. As written, the reader has to guess whether the tear happened on day one or day two.
**Fix:** keep it all on day one, which the outline, Toma's "this morning" and "Day one" all assume. Change 1-6 to the evening of day one, before midnight:
- l.294: "Before dawn a tear opens…" → "After dark a tear opens…"
- l.296: "[BG: Tetsu's Alley, pre-dawn. …]" → "[BG: Tetsu's Alley, night. …]"
- l.328: Tetsu's "since midnight!" → "since sundown!" (or "since dusk!")
- Update the continuity log to add one line: "Timeline: everything from 1-2 to 1-15 happens on day one (arrival morning → roof night → alley evening → lake midnight → raid ~1 AM → lake pre-dawn)."

### M2. The *Saltwife* is "sunk" in narration but mid-storm in dialogue and the bible (1-8)
- l.381, Chronicle body: "…the Saltwife, dripping, barnacled, flying a flag from a sea that ended."
- l.398: "> The Saltwife. Sunk in her own world. Surfaced in this one."
- l.414, Kairi: "Two minutes ago I was in a storm off Gullhallow with my bosun overboard."
- Bible §6.10: "She is pulled through mid-storm with her ship *Saltwife* and crew."

**Why it fails:** the narration says the ship sank and surfaced, but Kairi says she was sailing a storm two minutes ago, so the player gets two different origins for the same ship in one scene.
**Fix:** match Kairi and the bible.
- l.398: "> The Saltwife. Torn out of her own storm. Dropped into this one."
- l.381: "dripping, barnacled" → "dripping, trailing storm-wrack". Barnacles read as a wreck that sat on the seabed.

### M3. He states his lie out loud right after Kairi's accusation (1-12, l.560)
> **{binder}** (inner): *Bonds are transactions. You pull, you get, you use. That's how it works. That's how it* works*.*

**Why it fails:** the scene has just shown him treating a person as a pull, and this line names the theme for anyone who missed it. Repeating "That's how it works" also sounds like the writer underlining it.
**Fix:** keep the self-defence, but make it about her and smaller, so the player draws the conclusion:
> **{binder}** (inner): *She'll get over it. Everyone gets over it. …Right?*

If you want the slogan kept for the ch10 callback ("You were never my pulls"), save it for a later chapter where it can be quoted back at him.

---

## Should fix

### S1. Battle triggers sit in the middle of the fights they start (1-3, 1-7, 1-10)
- 1-3, l.159: "[BATTLE: **Stage 1-1 · Gate Drill** …]" comes *before* "Academy Form — First!" and the shoelace finish.
- 1-7, l.324: "[BATTLE: **Stage 1-2 · Tetsu's Alley** …]" comes before the brawl dialogue and Tetsu's chant.
- 1-10, l.440: "[BATTLE: **Stage 1-3 · Captain on the Dock** … narrative: losing fight; boss phase 2 at 50% HP triggers the chant.]" comes before Kairi's chant.

**Why it fails:** if the battle plays at the trigger, the player fights first and then watches the script act out the same fight. If the trigger only marks the level, it is in an odd spot. Either way the staging is unclear for Claude and for a VN reader.
**Fix:** add one line to the format key (l.22) saying when a [BATTLE] plays: before the level's script, during it, or after it. Then put each trigger where that rule says. If battles play after the story, move all three to the end of their level. Also say whether the chant in 1-10 happens in the story or as the in-battle phase 2.

### S2. The status screen gives away Aoi's arc (1-3, l.155)
> Note: Highest appraisal of his year. Hands: not shaking. Yet.

**Why it fails:** "Yet." is foreshadowing with a neon sign for Aoi's fear arc (the bible's payoff line is "My hands are shaking. Good."). It also breaks the bible's rule that status screens carry "facts and irony", because this is a prediction.
**Fix:** "Note: Highest appraisal of his year. Requests rematch before the first one is over." That keeps the irony and the ego without hinting at the shaking.

### S3. Toma brings back the background-character gag one scene after inventing it (1-8, l.404)
> **TOMA**: Sorry! Background characters panic! It's in the rules!

**Why it fails:** the pact is a sweet beat in 1-5 (l.267, "I just made it up, but it's the rule"). Quoting it back as a joke three scenes later turns it into a catchphrase, and c02 and c03 reuse it again.
**Fix:** "Sorry! It just came out!" Or let him point at someone else: "**TOMA** (pointing at the lake): …The lake did it?"

### S4. "Not lost" refers to something he hasn't learned yet (1-10, l.451)
> **{binder}** (inner): *Home: sinking. Not "lost". Sinking. As in* now*.*

**Why it fails:** he is contrasting with "Home: LOST", but he only learns in ch2 that every summoned hero's Home reads LOST (outline ch2). In ch1 he has seen "Home: — (no signal)" and "Home: ———".
**Fix:** "*Home: sinking. Not 'lost'. Not 'gone'. Sinking. As in* now*." Or simply: "*Home: SINKING. Present tense. As in* now*."

### S5. A stage direction explains Akari's silence (1-12, l.548)
> [CHAR L: Akari. She looks at the chains, and then at {binder}, and then away, at the lake, as if she's seeing a different lake.]

**Why it fails:** "a different lake" is vague and tells the reader there's a hidden memory. The Chronicle body already says "Akari doesn't say anything at all", so the staging should just show it.
**Fix:** "[CHAR L: Akari. She looks at the chains on Kairi's wrists. Her hand tightens on the lantern. She turns and walks away.]" Keep l.550–551 as they are.

### S6. He explains what the player just watched (1-13, l.612)
> **{binder}** (inner): *That's… that's a seam. She's sewing the hole closed. That's what a Mender* is*.*

**Why it fails:** the VFX line right before it (l.608, "Gold thread pours out and stitches the tear") already shows this, so the line is a caption on its own picture.
**Fix:** cut it. Or make it a character beat: "*She walked into crossbow fire to do that. Didn't even duck.*"

### S7. Kaien's "screen" line is unclear, and his smile gets a "which is worse" tag (1-14, l.650 and l.657)
> **KAIEN**: Your senior. (beat) The Sovereign sends his regards, Binder. He says to tell you, word for word — (he smiles, and it is not cruel, which is worse) —
> **KAIEN**: Mind the chains, kid. They look pretty on the screen. (to Akari) See you, Teacher. You'll step back. You always do.

**Why it fails:** "on the screen" could mean a Veil Window, a gacha screen, or a fourth-wall joke, and Kaien has no reason to talk about screens. "which is worse" is a narrator's tic (see N1).
**Fix:**
> (he smiles, pleasantly)
> **KAIEN**: Mind the chains, kid. They look nice on her. (to Akari) See you, Teacher. You'll step back. You always do.

### S8. The chapter-end recap reads like a log (1-15, l.671–672)
> **{binder}** (inner): *Day one. Fell out of the sky. Lost a duel I won. Watched a woman sew a hole in a wall. Put a chain on a pirate.*
> **{binder}** (inner): *Got a message from the final boss. He knows what a hoodie is.*

**Why it fails:** a list of four fragments is a summary, not a thought, and it slows down the quiet before the moon CG. "Final boss" also repeats his line from 1-2 (l.129).
**Fix:** one thought that stays on the thing hurting him:
> **{binder}** (inner): *Day one. And the only person I actually did anything to hates me for it.*

Keep "Day one" so M1's timeline stays anchored.

### S9. The romance-track ending is split into a cute two-step (1-15, l.699–700)
> **{binder}** (sitting very still, inner): *That wasn't a reflection.*
> **{binder}** (inner): *That was a* look*.*

**Why it fails:** the beat is right and the bible asks for it (§10), but splitting one sentence across two boxes with italics on "look" makes it wink at the audience.
**Fix:** one box, no italics: "*That wasn't a reflection. That was a look.*" Then let the Main Theme come in.

### S10. The bell hint in 1-5 may give away the hidden counter
> l.271: [VFX: for one frame, a faint gold numeral flickers at the corner of the screen: 1. It's gone before he can read it.]

**Why it fails:** the Forty Bells counter is hidden until ch8 (outline ledger). A gold "1" in the corner of the screen is a UI element the player will try to read, and some will guess it's a counter. This is a judgement call, so it's not a must.
**Fix:** keep the bell sound (l.270) and cut the numeral, or make it "a faint gold flicker at the corner of the screen, too quick to read."

### S11. The Chronicle body for 1-12 says something the script doesn't (1-12, l.515)
> …The Headmaster calls it a good night's work. Akari doesn't say anything at all.

**Why it fails:** in the script Akari does speak (l.550, "…Everyone who's bleeding, to the infirmary…"). The Chronicle is player-facing text, so it contradicts the scene.
**Fix:** "…Akari looks at the chains, then walks away."

---

## Nitpick

- **N1. "Which is worse" tic.** l.420 "[CHAR L: Akari. Expression: medical calm, which is worse than shouting.]" · l.432 "*Nobody here is the bad guy. That's so much worse.*" · l.650 "(he smiles, and it is not cruel, which is worse)". Three times in one chapter. Keep the one in l.432 (it's his voice) and make the other two plain: "Expression: medical calm." and see S7.
- **N2. Odd simile.** l.350 "**TETSU** (turning, grinning like Christmas)". Christmas means nothing here and reads as a translation artefact. → "(turning, grinning wide)".
- **N3. Odd phrase.** l.395 "[SFX: a huge wet ROAR of displaced water. Rain of lake.]" → "Sheets of lake water crash down on the dock."
- **N4. Odd image.** l.196 "…scarred hand on a cane, eyes that do math." → "…eyes that size you up." or "cold, measuring eyes."
- **N5. Repeated joke.** l.79 "that's a feature request, not a —" and l.94 "THIS IS NOT A FEATURE —". The second is fine as a callback, but if you want one fewer, l.94 → "THIS IS NOT IN THE BUILD —" (echoing l.71 instead).
- **N6. Internet slang that dates fast.** l.186 "*He was holding back. Great. Love that for me.*" → "*He was holding back. Great. Fantastic.*"
- **N7. Sitcom exchange.** l.332–333 "Hello, falling boy!" / "**{binder}**: Hello, drone girl!" → {binder}: "Uh. Hi?" The flat reply is funnier and keeps Tsumugi's energy one-sided.
- **N8. Clever quip.** l.141 "**{binder}**: The Veil calls me a lot of things. Today it called me "the pull". I have notes." It's a bit too polished for a panicked guy. → "It called me 'the pull'. I'd like to file a complaint."
- **N9. Explaining "kouhai".** l.654 "*Kouhai. That's not a word from here. That's from* my *school. My* world." Most anime fans know the word, and repeating "my" is heavy. → "*Kouhai.* He said it in Japanese."
- **N10. Over-written simile.** l.466 "[SFX: a sound like a cathedral organ played underwater.]" It's pretty but fuzzy. → "[SFX: a deep, wet bellow, like a horn blown under the lake.]" Optional.
- **N11. Place name.** l.414 "Gullhallow" is English-style. It's Kairi's dead world, so an exotic name fits the rules, but if it's renamed use a Japanese-plus-exotic mix. Not a problem as it stands.
- **N12. Stage 1-3 enemy slot.** Tsubame is an enemy because of the ink (l.440). The story justifies it, but it's still odd to see an ally in the enemy line-up. The outline's follow-up to swap in Ashen grunts stands. Not Saga's to fix in code.

---

## What works

- **The cold open (1-1).** "Great. A spear. My sixth spear. I'm building a fence." The QA ticket, the 61 → 62 voicemails, and "the falling star stops halfway down the screen. It turns and looks at him." This is a clean, funny, slightly creepy hook.
- **The public Veil Window (1-2).** "Congratulations. You are the pull." is the best line in the chapter, and the "…since the Sovereign." whisper is a good chill.
- **Voices are distinct.** With names covered you can tell Tsubame (field-report counting), Tetsu (loud, "Is it broken? Excellent."), Kairi (contracts, "landlubber", puddle), Akari ("It's a *me* order."), Aoi (clipped, "Outsider") and Kaien (mild, dry) apart. Toma's bun ramble (l.259–260) is exactly his run-on voice.
- **The shoelace win (1-3)** is the fun kind of comedy, and Aoi's quiet "Next time I won't hold back, Outsider." keeps his pride intact.
- **Appraisal as an argument (1-4).** "Sit." / "Don't sit near the altar." / "…Hover?" Exposition comes through conflict, and Akari's flinch at "Sometimes the future costs a class." quietly sets up ch4.
- **The rooftop (1-5).** The fist-bump pact and "I couldn't call her before either. I just… didn't." are warm without being preachy.
- **The tear (1-6/1-7).** "Like a face against a window, except — … — except it doesn't have one." is good creepy seeding for ch6. Tetsu's full chant and the impact frame are earned excess.
- **Kairi and the binding (1-9 to 1-12).** "Explain the puddle." The dilemma is fair: Toma is about to die, and she still says "I'd have pulled it, if you'd asked." The cracked bell for a forced bond, against the clear bell for Toma's pact, is a lovely quiet contrast. The Headmaster's "She serves you. That is the part that matters." makes him chilling without a speech.
- **The voicemail preview (1-12).** "Like she's sorry for calling." Hurts, and it doesn't push.
- **Kaien (1-14).** Pinning three students without looking, "Nobody steps back tonight.", "The hoodie's real. He said it would be.", and *"Welcome home, kouhai."* A great villain entrance.
- **The moon in the lake (1-15).** A strong, mysterious cliffhanger and a good romance seed. "…Hi?" is perfectly him.
- **Craft:** player-name tokens are used correctly everywhere, the battles are framed by story reasons, and the chapter hits the bible's ratio (set piece, cost, comedy, quiet scene).

---

## Summary for revision
- **Must fix (3):** M1 timeline runs backwards (1-6 "before dawn" → move to evening) · M2 *Saltwife* "sunk" vs mid-storm · M3 cut/replace the "Bonds are transactions" inner line in 1-12.
- **Should fix (11):** S1 battle trigger placement · S2 Aoi "Yet." · S3 Toma's background-character callback · S4 "Not 'lost'" · S5 "different lake" · S6 "what a Mender is" · S7 Kaien's "screen" and smile tag · S8 recap list · S9 "That was a *look*" split · S10 gold numeral "1" · S11 Chronicle vs script on Akari.
- **Nitpicks:** 12.
