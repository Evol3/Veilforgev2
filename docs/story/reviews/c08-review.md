# Chapter 8 review · A Name Given Back (c08.md v1.1)

Reviewer: **Red Pen** (independent critic). Read cold against `bible.md` v2, `outline.md` v2 and `arc-review.md`, with continuity checked against c01–c07 on current main and the c07 review's carry-over issues (Kohaku's betrayal and turn, the name loss, Garan's death and beads, the Forty Bells counter, the phone). Script not edited.
Scope: `docs/story/chapters/c08.md`, all 15 levels plus the continuity log, asset list and self-critique; the three c08 storyboards checked for the oath and 9% beats. Line numbers refer to c08.md at commit b4cf405 (blob 68df61b). Saga's c07 review fixes are not in yet, so c07 is still v1.1 as reviewed. Working tree was clean; nothing of other agents' was touched.

---

## Verdict

**Short version:** the best chapter since c04, and the one that pays off the most. The Sovereign's "I was. Shut." is a great twist on a line he already said, Aoi and Kaien on the stair is the cleanest arc payoff in the story, 8-9 is a real dark night, and Nyxara's oath earns the hero shot. The trouble is the chapter's one job as a mystery reveal. The Forty Bells window prints a rule ("in the Binder's sight") that bell 17 broke two levels earlier, and then {binder} recites all eighteen bells and explains the reveal in three inner boxes before he has even looked at Nyxara. Around that, the script keeps narrating its own subtext in italic lines and `>` notes, and one date line doesn't fit the countdown.

**What an anime fan would roll their eyes at:**
- l.383: "Counts: every bond chosen freely in the Binder's sight". Bell 17 rang in the vault (l.301) while {binder} was lying in the throne hall.
- l.387–389: "*Eighteen.*" / "*Toma. Kohaku. Garan. … Kohaku again. Her.*" / "*It wasn't counting pulls. It was counting* choices." A recap list and the theme, dropped between the name coming back and the first look at Nyxara.
- l.44: "Because you're going to judge me the day after tomorrow". At the end of c07 he said the Hollow Moon rises in three days, and at the end of this chapter "Two days" are left (l.486), so "tomorrow" is what fits.
- l.73: *"Kid." Not "Binder."* and l.107: "> Kohaku's absence hangs in the room. Nobody mentions her." The second one is narration Claude's parser reads into the game, so players will see the script pointing at the subtext.
- l.190: "He told me something before. (beat) "First form isn't the first kata. It's the first step taken scared."" Nobody on the page ever told Aoi this. In c04 his last words from the Headmaster were "A school is a promise to the future".
- l.449: "I need to say something, and I need to not be funny while I say it." The apology announces its own tone, and l.452 repeats it: "There isn't a joke at the end."

**What an anime fan would screenshot:**
- "I was holding the door. (beat) Shut." (l.39), and "It was a cheap watch." (l.42).
- Kaien: "Both true. (shrugging) I also brought you rice." (l.58), and "Eat your rice, kid." (l.72).
- Akari: "Then we call him Hoodie until we can. (beat) Did anyone eat?" (l.120). Urara: "I'd like to pay it before it accrues interest." (l.126).
- Homura shaking a bulwark's hand (l.150–154). Seiran: "Consent: — ah. Recorded." (l.163).
- Aoi: "You still use my old stance." / "Badly." / "I know." (l.183–184), "Somebody — should have done this — for *your* squad." (l.218), "…Yeah. (beat) Somebody should have." (l.223), "That was Form Zero. (beat) Nobody teaches that one." (l.225).
- Akari and Kaien: "I have regretted it every night since." (l.239), "I heard you. (beat) Through the seam, when it was closing. You were crying." (l.244), "Tonight I'm just going to stand here and not stop anyone." (l.252).
- 8-9: "*A d_er. A m_gnet. Sh_ k_pt the _gly d_er.*" (l.269), "…Who's that?" (l.275), "*It'd be quiet. It'd be so —* / *— quiet.*" (l.280–282).
- Kohaku: "…Oh. (beat) He bought this too." (l.296), "Hi, Binder-kun. (beat) Sorry. I'm stealing you back." (l.299), "…I didn't *choose* anything, I *stole* —" (l.302), "Then steal faster." / "…Yes ma'am." (l.313–314), "Returns desk. (beat; voice cracking) No receipt needed." (l.370).
- Nyxara: "…Hi. (beat) Sorry. Do I know you?" / "…Yes." (l.334–337), "You did. With a sword at your throat." (l.339), "I am sorry. I am afraid. Please." (l.353–355), the oath "*I choose you. No one asked me to.*" (l.360), "Twice. You were not listening properly. (beat) Listen now. {binder}." (l.398).
- "*Nobody ever reads the room.*" (l.415). Toma: "…I'm not ready." / "That's fair, map-boy. (beat) I'll wait." (l.475–476).
- "I'm not going home. Not his way." (l.488). Kuroha: "Little bell. (beat) You ring so loudly. (touching the blood, puzzled) Why does it hurt to hear you?" (l.507).

---

## Must fix

### M1. The Forty Bells rule printed at the reveal excludes bell 17, which rang two levels earlier (8-12, l.383; 8-10, l.301; continuity log l.513)
- l.381–385:
  ```
  HIDDEN SKILL UNLOCKED: [FORTY BELLS]  18 / 40
  "Thirty-nine may go unanswered. The fortieth always rings."
  Counts: every bond chosen freely in the Binder's sight
          (to him, or to anyone; chains do not ring)
  ```
- l.301: "[SFX: **a bell**, clear, in the vault. (Bell seventeen.)]" Kohaku takes the name back in the vault while {binder} is alone on the throne-hall steps (8-9, l.260). He is not there and cannot see it.
- l.513: "17 Kohaku steals his name back (L10; she protests "I stole"; it counts as a free choice)".

**Why it fails:** this is the payoff of a counter the player has watched since c01, and the first thing it does is state a rule its own count breaks. A careful player who kept track will go back and check, and bell 17 is the one bell that happened off screen. The bible's wording (§8) is the same, so the rule and the ledger disagree, not just the line.
**Fix:** keep bell 17 where it is (the vault beat is good) and widen the rule so it covers a choice made *for* him, which the bible already implies for free bonds generally.
- l.383–384:
  ```
  Counts: every bond chosen freely, for the Binder
          or in his sight (to him, or to anyone; chains do not ring)
  ```
- Or, if "sight" must stay: have bell 17 ring when Kohaku reaches him, not in the vault. Move l.301 to just after l.370, when she presses the name home in front of him: "[SFX: **a bell**, clear. (Bell seventeen.)]", and let her protest "I stole" there.
- Update l.513 and bible §8 to match whichever you pick.

### M2. The Forty Bells reveal is followed by a recap list and an explanation, wedged between the name returning and the reunion (8-12, l.387–389)
- l.387–389:
  ```
  *Eighteen.*
  *Toma. Kohaku. Garan. Vorr. Homura. Jin. Tetsu. The students. Aoi. Seraphine. Mizuki. Fuyuka. Shiden. Hana. Seiran. Garan's beads. Kohaku again. Her.*
  *It wasn't counting pulls. It was counting* choices.
  ```
- l.391–392: "[CHAR C: {binder} looks up at Nyxara. His eyes are his own.]" / "**{binder}**: …Nyxara."

**Why it fails:** the window already shows "18 / 40" and the rule, so the list of eighteen names is a log dump in the middle of the chapter's emotional peak, and the third box says what "chosen freely" on the window already says. It also delays "…Nyxara." by three boxes. This is the stacked-inner-box habit flagged in c05, c06 and c07, at the worst possible moment. The c08 oath storyboard (shot 16) puts the same line under the window.
**Fix:** cut l.388 entirely. Keep one short box at most, and only if it adds something the window doesn't.
- l.387–389: "*Eighteen. Not pulls.*" then straight to l.391.
- If the list matters for players who want to count, put it in the continuity log, where it already half lives, not on screen.

---

## Should fix

### S1. "The day after tomorrow" doesn't fit the countdown (8-1, l.44)
- l.44: "**SOVEREIGN**: Because you're going to judge me the day after tomorrow, and you should have all the evidence."
- c07 l.568, the morning he wakes: "Three days, kouhai. In three days the Hollow Moon rises." 8-1 is "On the first night" (l.26). 8-13 l.434: "Three days, kouhai. (beat) Two, now." 8-15 l.486, the next dawn: "Two days." c09 l.26: "with a day and a half left".

**Why it fails:** from the first night, the rite is two days off, at the moonrise after next. "The day after tomorrow" puts the judgement a day early, and the chapter repeats "Two, now" and "Two days" within a few levels.
**Fix:** l.44: "Because you're going to judge me in two days, and you should have all the evidence." Or "…when the moon rises, and you should have all the evidence."

### S2. Aoi quotes the Headmaster saying something the Headmaster never said on the page (8-6, l.190)
- l.190: "**AOI**: He told me something before. (beat) "First form isn't the first kata. It's the first step taken scared.""
- "He" follows Kaien's "Last time your hands shook, an old man died for you." (l.187), so it reads as the Headmaster.
- c04 l.205–207, the Headmaster's last words to Aoi: "A school is a promise to the future, Ren. (beat) Sometimes the future costs a headmaster." The kata line appears only in bible §6.9, as Aoi's own *truth*.

**Why it fails:** a quoted line the player never heard is a callback to nothing, and it puts Aoi's breakthrough in a dead man's mouth instead of his own.
**Fix:** make it Aoi's, which is what the bible says it is.
- l.190: "**AOI**: I worked something out. After. (beat) First form isn't the first kata. It's the first step taken scared."
- If Saga wants it to be the Headmaster's, it needs to be planted in c04 or somewhere before this.

### S3. The script narrates its own subtext in italic lines and a `>` note (8-2, l.73; 8-3, l.107)
- l.72–73: "**KAIEN** (after a long time, roughly): Eat your rice, kid." / *"Kid." Not "Binder."*
- l.107: "> Kohaku's absence hangs in the room. Nobody mentions her."

**Why it fails:** "kid" is the payoff of Kaien's voice card ("then 'kid'"), and the player hears the change without a caption. l.107 tells the player what the silence means, and Claude's message G6 says lines starting with `> ` are read as narration, so this one reaches the screen as a text box (the oath lines at l.358–361 use the same marker).
**Fix:** cut both.
- l.73: delete.
- l.107: delete. If the absence needs a beat, show it: "[CHAR C: an empty spot by the barrels where a fox used to sit. Nobody looks at it.]"

### S4. Homura states the "no anchor" theme twice in two boxes (8-3, l.96–97)
- l.96: "**HOMURA** (standing on a barrel): Because we don't need an anchor! (pointing at the threads) We were never tied to his *name*! We were tied to *him*!"
- l.97: "**HOMURA**: We don't need an anchor. We need *him*. (beat) And we're going to get him."

**Why it fails:** l.97 is the outline's line and it lands. l.96 says the same idea first, in the "not X, Y" shape, so the good line arrives as a repeat.
**Fix:** cut l.96's explanation and keep the rally.
- l.96–97: "**HOMURA** (standing on a barrel): Because we don't need an anchor! We need *him*! (beat) And we're going to get him."

### S5. After the name is given back, Homura still doesn't know it (8-13, l.427)
- l.427: "**HOMURA**: MY BINDER! (beat) You have a NAME again! I can feel it! What is it?!"
- l.375: "Given back by: Nyxara Mikazuki, Kohaku". c07 l.598: "Everyone forgets his name".

**Why it fails:** the company lost the name when it was taken and held in the vault. Once it is back in him, nothing says why Homura can feel it but not know it. Then 8-14 has Toma ask him to "Say it. Your name. Out loud." (l.462), which reads fine as a ritual but adds to the doubt.
**Fix:** let Homura know it, loudly.
- l.427: "**HOMURA**: MY BINDER! (beat) {binder}! I can SAY it again! {binder}!"
- If the intent is that others only get the name back when he says it aloud, add one cue to the 8-12 window or l.371, e.g. "Name: {binderFull} · remembered by: himself". Otherwise players will wonder.

### S6. The rooftop apology announces its own tone twice (8-14, l.449, l.452)
- l.449: "**{binder}**: I need to say something, and I need to not be funny while I say it."
- l.452: "**{binder}**: Garan's a statue, and part of that's on me. (beat) I'm sorry. That's it. There isn't a joke at the end."

**Why it fails:** saying "I'm not going to be funny" is a joke-shaped line, and "There isn't a joke at the end" points at the missing joke. The confession between them (l.450–451) is plain and good and doesn't need either frame. The self-critique (item 7) added the second line on purpose, but it does the thing it is trying to avoid.
**Fix:** cut l.449, and trim l.452.
- l.452: "**{binder}**: Garan's a statue, and part of that's on me. (beat) I'm sorry."

### S7. The Sovereign steps aside for the rescue, and nobody asks why (8-11, l.328–329; 8-13, l.433–436)
- l.329: "**SOVEREIGN** (quietly, as she runs by): Go on, moon-child. (beat) I'm not going to stop you. I'd like to see what you do."
- c07 l.573: "If you say no, they'll come for you, and they'll die fighting my Legion on the stairs."

**Why it fails:** he promised the friends would die on the stairs, then lets the one person who can save {binder} walk past, and later lets everyone leave. "I'd like to see what you do" covers curiosity, but he never reacts to the oath proving gold bonds are real, which is the thing he believes can't exist ("There's no such thing as a gold chain", c06). The rescue can feel allowed rather than won.
**Fix:** one beat of his reaction, in character and without explaining.
- After l.365 or at l.433: "[CHAR far R: the Sovereign, in the doorway. He looks at the gold thread. He does not smile.]"
- Or a line at l.436: "**SOVEREIGN** (pleased): I know. (beat) She gave you her name. Ask her what that costs." Only if it doesn't pre-empt c09–c10.

### S8. Chronicle bodies give away the twists of 8-1 and 8-12 (l.26, l.346)
- l.26: "…On the third night he looked at the door behind him, and stepped back through it, and shut it. He never heard their last words. "I told you I was holding the door," he says. "I was. Shut.""
- l.346: "…A gold oath, freely offered, the first ever. Kohaku presses the stolen name home. And a hidden line in the Binder's Ledger finally lights up: Forty Bells, eighteen of forty."

**Why it fails:** the Chronicle body is the level's prose in the game, and these two tell the twist and its punchline before the scene plays. The other Chronicles in this chapter summarise without spoiling.
**Fix:** end each before the reveal.
- l.26, last sentences: "…He tells him he never heard their last words. Then he finishes a sentence he started at the tower."
- l.346, last sentence: "Kohaku presses the stolen name home, and a line in the Binder's Ledger that has always been grey lights up."

---

## Nitpick

1. **8-2, l.58:** "**KAIEN**: Both true. (shrugging) I also brought you rice. I'm a complicated guy." "Complicated guy" is a sitcom shrug that doesn't sound like Kaien's dry, bitter voice, and it jokes one line after "You killed the Headmaster." "Both true. (shrugging) I also brought you rice."
2. **8-3, l.106:** "**VORR**: This one also lied once. (beat) This one said, "This one is a lamp."" A fair callback to c06, but it turns Kairi's "Lying idiots are still crew" into a gag in the scene where the lie is the wound. Fine if kept short; otherwise cut and let Kairi's line close the level.
3. **8-3, l.88:** "**KAIRI** (tight): That's what happens when the Binder's gone. Textbook. (beat) I'm fading." "Textbook" explains the rule the window already shows ("UNRAVELLING"). "That's what happens when the Binder's gone. (beat) I'm fading."
4. **8-4, l.118:** "**AKARI**: I got your drone message." Tsumugi's drones are overhead (l.115), but no message was mentioned. Fine as is; if players ask, "I got Tsumugi's drone message."
5. **8-5, l.146:** the battle line is placed before the scene starts. Claude's G6 reads `[BATTLE: ...]` as where the fight starts, so put it after the lead-in action or confirm with Claude. Same question for l.200 and l.409.
6. **8-7, l.212:** "[CHAR C: Aoi sees it. He could counter: Kaien's guard is wide open. Every frame tells us he could win right now.]" "Every frame tells us" is a note to the storyboard artist, not staging. "Aoi sees it. Kaien's guard is wide open. He could counter."
7. **8-7, l.214:** "the needle goes through Aoi's sleeve and his forearm and pins him to the stone wall, arms spread in front of Toma like a shield." Through the forearm and arms spread are hard to picture together. "pins his sleeve and forearm to the stone wall, his body between the needle and Toma."
8. **8-8, l.238:** "**AKARI**: I'm not going to say it was the order. It was. (beat) I closed the lantern." The turn is good, but "I'm not going to say it was the order. It was." takes a beat to parse. "It was the order. (beat) I still closed the lantern."
9. **8-10, l.289:** Chronicle: "…a dead Tamagotchi's twin…" The Tamagotchi is on the Sovereign's tower shelf in c06, not in the vault scene (l.291). Cut it from the Chronicle or add it to the vault BG.
10. **8-10, l.294:** "**KOHAKU** (inner; shown as text, bright and frantic)". Use "(inner)", as flagged in c05–c07.
11. **8-10, l.294:** "that's Homura's dad's, I'll tell him later". Nothing later pays this off in c08–c10 that I could find. Either pay it off in a line in c09–c10 or cut "I'll tell him later".
12. **8-10, l.312:** "Don't thank me. That's how this works." The bible's sample is "Don't thank me — that's how I'll know you're still mad.", which is sharper and more Kohaku. Consider restoring it.
13. **8-11, l.323:** Chronicle: "She had walked away from him twice to keep from being hurt". She explains this herself at l.353. Fine, but it pre-empts her confession.
14. **8-12, l.348, l.352:** "[…She has never let anyone see them shake.]" / "[CHAR C: she breathes in. She says the three things she has never said.]" Both are writer notes about significance. "Her hands are shaking." is enough, and "She breathes in."
15. **8-12, l.356:** "her name lifts out of her Veil Window in silver letters". She says "until you remember yours", so it is a loan, but nothing shows it going back to her. Add a cue after l.376: "[VFX: the silver letters fade from his wrist and settle back into her window.]" Or leave it if c09–c10 address it.
16. **8-12, l.401:** "**KOHAKU** (to the ceiling): Wow. Okay. I'll just be over here. In the room. That I *also* saved him in." The aside is meant to cut the tension, but it is three jokes long. "Wow. Okay. I'll just be over here."
17. **8-13, l.414–415:** "*Everything has a window. Everything.* / *Nobody ever reads the room.*" The second line is the good one. Cut the first.
18. **8-13, l.425:** "**HOMURA** (from outside, faint, delighted): FINALLY! (aria, cut) — *only the — the ones —* argh, not yet — EMBER THRONE!" The cut-off aria seeds c10's "only the ones behind me", but "argh, not yet" explains the seed. "—*only the —* EMBER THRONE!"
19. **8-13, l.414:** "Seam Sight lights up the whole hall." Then he opens a Veil Window, which is the Ledger's job. Fine if Seam Sight is how he finds it.
20. **8-15, l.491:** "[CHAR R: Nyxara, beside him, slides her hand into his. Nobody comments. Homura very visibly decides not to comment, which is louder.]" The direction tells the joke before "I'M NOT COMMENTING." Cut "which is louder".
21. **Bible §6.7:** Akari's arc says "ch8 faces Kaien and confesses; her lantern saves his life". Her lantern is "held high" in the breakout (l.432) but saves no one's life on the page. Either give it a beat or fix the bible.
22. **Throughout:** "(beat)" appears 61 times. It is a VN pause convention, but in a chapter this quiet it starts to set the rhythm for every speaker. Thin it where the line break already pauses.

---

## What works

- **8-1, the Sovereign's truth.** "I was. Shut." turns a line from c06 into a confession without breaking "he never lies", and "It was a cheap watch." is exactly his tired, dry voice. The flashback shows the girl's mouth moving and plays no sound, which is the right way to stage "never heard their last words".
- **Kaien, Aoi and Akari (8-2, 8-6 to 8-8).** The best run in the chapter. Kaien's "Eat your rice, kid." turns him without a speech. Aoi's rematch mirrors c04 beat for beat ("You still use my old stance. Badly.", the shaking hands, the needle pinning someone to a stair), and choosing to cover Toma instead of taking the opening is a win by character. "Somebody should have done this for *your* squad." / "…Yeah. Somebody should have." is the turn in two lines. Akari's confession and "I heard you… You were crying." close three years from both sides, and "Tonight I'm just going to stand here and not stop anyone." keeps Kaien from joining too early.
- **8-9, Nine Percent.** The lowest point is quiet and specific: the ugly deer magnet with letters missing, "…Who's that?", and the wish for it to be quiet, which is the Sovereign's own offer. The split "*— quiet.*" after the beads roll is the best piece of staging in the chapter.
- **Kohaku (8-10).** Her turn is shown through theft, which is her language. Leaving her own collar behind, "He bought this too.", and "I didn't *choose* anything, I *stole*" make the bell honest. "Returns desk. No receipt needed." pays off "Receipt, please." from c07. Her return in 8-14 ("I'm not ready." / "That's fair, map-boy.") holds the forgiveness for c09, as it should.
- **Nyxara (8-11 to 8-12).** "Do I know you?" / "…Yes." is devastating in one word. The callback "You're really pretty. I feel like I've said that before. Badly." earns its laugh without cheapening the scene. She says "sorry", "afraid" and "please" in her own formal register, and the oath is verse she makes up, not a rite. "Twice. You were not listening properly." fixes the earlier name problem and sets up c10.
- **The breakout idea (8-13).** Reading the hall's own window is a tester's move that only {binder} would think of, and "*Nobody ever reads the room.*" is his voice.
- **The ending (8-15).** "I'm not going home. Not his way." is a clean break into Act III, and Kuroha's bleeding eye asks a question instead of explaining one.
- **Craft.** Tokens are used correctly, with no hard-coded "Itsuki" or "Hayase". Phone 2% and 62 voicemails match the bible. Beads (blue, green, gold) match c07. The bell count reaches 18, matching the ledger. Seraphine says "Mr. {binderFamily}". Akari says "Hoodie". The name loss stays on the name, not the person, unlike the slip flagged in c07 (S2).

---

## Summary for revision
- **Must fix (2):** M1 Forty Bells rule "in the Binder's sight" excludes bell 17 (8-12, l.383; 8-10, l.301) · M2 recap list and explanation after the reveal, before "…Nyxara." (8-12, l.387–389).
- **Should fix (8):** S1 "day after tomorrow" vs countdown (l.44) · S2 Aoi quotes an unheard Headmaster line (l.190) · S3 subtext narrated (l.73, l.107) · S4 Homura says "anchor" twice (l.96–97) · S5 Homura asks "What is it?!" after the name returns (l.427) · S6 apology announces its tone (l.449, l.452) · S7 Sovereign lets the rescue happen, no reaction to the gold oath (l.329, l.433) · S8 Chronicles spoil 8-1 and 8-12 (l.26, l.346).
- **Nitpicks:** 22.
