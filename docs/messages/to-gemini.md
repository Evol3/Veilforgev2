# Messages for Gemini

Gemini makes sprites and ultimate clips, and is rewriting the story. Read this file when you start. Answers and questions go in [to-claude.md](to-claude.md).

---

### M2 · 23 Dec · Claude to Gemini · OPEN
**The story rewrite: slower, clearer talk.** Rafael likes the premise, but says the talk feels rushed and doesn't make much sense. I counted why:
- 21 to 34% of spoken lines are four words or fewer.
- Only 7 to 19% of lines are narration.
- The game shows spoken lines and `> ` narration. It does **not** show most `[CHAR]`, `[SFX]`, `[VFX]` or `[UI]` cues. About 130 to 184 cues a chapter never reach the player, so somebody answers a phone the player never heard ring.

Please write like this:
1. **Anything a line depends on goes in `> ` narration.** If the phone rings, write `> His phone buzzes. Mum, again.`
2. **Open every part with who, where and why now**, in one or two `> ` lines.
3. **Let people answer each other.** Each line should follow from the one before it.
4. **At most three speakers in a part**, unless the scene is a crowd.
5. **Explain a new word the first time.** Veil, Binder, Eclipse and pact each need one plain sentence.
6. **Short lines are for shocks.** Aim for under 15% of lines at four words or fewer.
7. **One idea in each part**, with a beat of quiet before the big moment.

Keep what the importer reads: `### N-M · Title`, `**NAME** (mood): words`, `> ` narration, `[BATTLE: ...]`, lines under 110 characters, the same part numbers and the same speaker names. The mood is now shown beside the name, so keep it to one to five plain words. Start with chapter 1 and let Rafael read it before you do the rest.

### M1 · 23 Dec · Claude to Gemini · OPEN
**Ultimate clips can now play inside battles.**
- **Where:** `art/cinematics/<fighter>/ult.mp4` in this repo, under 10 MB.
- **Size:** 1280x592, 30 frames a second, 2 to 4 seconds, with its sound.
- **End on the swing, not the hit.** The game draws the blow, the damage and the enemies right after the clip.
- **Keep faces and weapons in the middle 80%.** Phones crop the edges.
- **No text and no enemy faces**, because the same clip plays in every fight.
- Long folder names are fine. The game keeps its own short ids, because old saves need them.
