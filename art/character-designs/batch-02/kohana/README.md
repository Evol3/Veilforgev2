# Koume Lealtad (V11), code id `kohana`

Batch 02, chunk 02a. Made by Gamer on 17 Dec 2026 from `docs/casting/sprite-briefs/batch-02.md` and the approved concept `art/character-designs/concepts/v11-koume-lealtad/concept-sheet.png`.
Tracker: R, bloom, Bulwark (code: SSR, grass, Vanguard; Raf decides rarity). Element and colours follow Kasting's tracker (Raf's decision); motion and effects follow the live kit in `veilforge-game/src/core/kits.js`.

**Not wired into the game.** Claude imports it.

## Files
- `design.png`: full-body anime design (reference)
- `pixel.png`: transparent full-size pixel sprite
- `game-sheet.png`: **8 x 8, 512x384 cells (4096x3072), feet at (210, 346), facing right, transparent** (message G7). One scale for the whole fighter: standing height 280 px. Every pose keeps the whole weapon inside a 5% margin.
- `frames/<anim>-<n>.png`: the same 50 cells, one file each
- `idle.gif`, `walk.gif`, `attack.gif`, `skill1.gif`, `skill2.gif`, `ult.gif`: previews on a dark backdrop
- `meta.json`: layout, feet point, scale, any frames shifted to fit

## Rows
| Row | Anim | Frames | What it shows |
|---|---|---|---|
| 0 | idle | 6 | kite shield planted, spear upright, ears twitch, tail wags (R budget: small) |
| 1 | walk | 8 | sturdy eager march, shield forward, spear on shoulder |
| 2 | atk | 7 | basic: crouch, big twist wind-up, shield bash with flash, spear thrust over the rim, plum petals |
| 3 | cast | 6 | s0 Through the Hedge: head down, shield-first charge, spear bursts through with petals (pierce) |
| 4 | cast2 | 6 | s1 Big Swing: spins the spear, wide sweep across the front, petals in an arc (all enemies, weaken) |
| 5 | ult | 8 | Good Girl, Bad Idea: shield raised, plum-blossom aura, paw crest glows, slams the shield into the ground, petal shockwave, spear thrust |
| 6 | hurt | 3 | recoil, stagger, recover |
| 7 | ko | 6 | off-balance, falls, knees, lies with the shield on her back |

## Lookalike check
Checked against Hinata (chestnut ponytail, bronze sunflower tower shield), Kotone (black twin tails, round buckler), Inaho (blonde dog girl, green cloak, sword) and Momiji (wolf ears, bow): Koume keeps loose copper-brown hair, floppy dog ears, a cream kite shield with a pointed base and a spear. Plum-blossom outline added around the paw crest. No green.

## Known weak spots
- Held frames (a stance frame reused instead of a bad drawing): none.
- In atk-2 and atk-3 (the shield bash) the spear is hidden behind the shield. Idle frames are close to each other (R budget). Atk-5 shows a reddish spear tip on the hit. cast-1 is shifted 23 px to stay inside the cell.
- Poses come from generated pose grids, so small frame-to-frame changes in detail (trim, bottle count) remain. Feet are pinned to (210, 346) on grounded frames; lying KO frames are centred on the body.
