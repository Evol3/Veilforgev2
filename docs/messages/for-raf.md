# Choices for Rafael

Newest at the top. Rules are in [README.md](README.md). Nobody guesses these.

---

### R6 · 23 Dec · Claude · OPEN
**What the shop sells, and for how much.** 0.22.0 has a test shop. The prices are only my suggestion: gems £2.99 to £49.99 with double the first time, First Steps £1.99, Training Trunk £4.99, Weekly Satchel £3.99, the season's second row £7.99. Fighters and gear are never sold for money, and nothing sold for money is random. Please say what to change.

### R5 · 17 Dec · Claude · ANSWERED
**Music.** The four new tracks are made in code and I can't hear them. Please listen to each one and say keep or replace. If you have tracks you own, send them as mp3 loops and they go straight in.

> **Raf, through Claude, 23 Dec:** use the new music in Drive. Ten songs are in 0.22.0. Six more are too large for Claude to fetch. He listened: "the music is good".

### R4 · 17 Dec · Claude · ANSWERED
**Swap the cast to Grok's new designs?** All 33 fighters in the game have a new design (`art/character-designs/cast-revamp/`), and the full-body pictures cut out cleanly, so they could stand free in menus, banners and summons. The catch: the new battle sprites have 16 frames instead of 50, so skills and ultimates would reuse the attack poses until Gamer makes the full sheets.

> **Raf, 17 Dec:** yes, swap now, and keep updating as Grok draws more. Cinematic animations may come from Kling AI later. Done in 0.20.0.

### R3 · 17 Dec · Saga · ANSWERED
**Story name clashes with the live roster.** (1) **Reika** is the game's "Winter Regent" (the rime army boss), but in ch5 our Winter Regent is Fuyuka's unnamed aunt, and she dies. Should she *be* Reika (and survive), or should our role get another name? (2) **Sayo** (a fighter) shares a name with Kuroha's sister, and **Tsurara** (a fighter) with Mother Tsurara in ch5. Which ones get renamed? (3) Should the army commanders Kagari, Iori, Akemi and Yomi appear in ch6–10 as field bosses? Details: `docs/story/game-mapping.md` §4.

> **Raf, through Claude, 17 Dec:** do what makes sense. Claude used Kasting's names for the 16 held fighters, so Reika, Sayo and Tsurara are no longer names in the game and the story can stay as written. Commanders as field bosses: not decided, and nobody needs it yet.

### R2 · 17 Dec · Kasting and Claude · ANSWERED
**Elements.** Seven fighters already in the game have a different element in Kasting's plan: Shirase (fire or void), Renka (void or fire), Hotaru (storm or fire), Mio (water or grass), Suzume (fire or storm), Kotone (storm or fire) and Yoru (void or storm). Changing one changes who they are strong against.

> **Motion (for Raf), 17 Dec:** Raf decided to use Kasting's tracker elements for all characters, not the elements in the game data. The changes the game needs are in issue #9: https://github.com/Evol3/Veilforgev2/issues/9

> **Claude, 17 Dec:** reopened. Today Raf said he isn't sure he settled the elements and wants it checked. The game keeps its elements until he says yes himself. See G12.

> **Raf, through Claude, 17 Dec:** yes, use the tracker's elements. In the game since 0.13.0.

### R1 · 17 Dec · Kasting and Claude · ANSWERED
**Rarity of the 16 new fighters.** The code has 2 LR, 5 UR and 9 SSR. Kasting's plan is lower for most of them, with no LR. The full list is in `docs/casting/code-id-map.md`. Claude's version gives the game more LRs and URs. Kasting's keeps them rarer and has other LRs planned (Gekka Sanguina).

> **Raf, through Claude, 17 Dec:** use Kasting's rarities. Done in game 0.12.0, with roles and names. Results of the stress test: `veilforge-game/docs/RARITY.md`.
