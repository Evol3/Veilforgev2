# Urara Shirobara (V08), code id `sayo`

Batch 02, chunk 02a. Made by Gamer on 17 Dec 2026 from `docs/casting/sprite-briefs/batch-02.md` and the approved concept `art/character-designs/concepts/v08-urara-shirobara/concept-sheet.png`.
Tracker: SSR, tide, Duelist (code: void; tracker element used per Raf). Element and colours follow Kasting's tracker (Raf's decision); motion and effects follow the live kit in `veilforge-game/src/core/kits.js`.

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
| 0 | idle | 6 | formal side-on fencer: rapier low, hand at chest, hat touch, small salute |
| 1 | walk | 8 | upright fencer's advance, capelet swaying |
| 2 | atk | 7 | basic: en garde, big wind-up behind the head, long lunge, riposte, finishing thrust, white rose petals |
| 3 | cast | 6 | s0 Thin Line: salute, draws a silver line in the air, lunges along it (armour crack) |
| 4 | cast2 | 6 | s1 Mirror Guard: whirls the blade, a round silver mirror of light with petals forms in front (shield, guard) |
| 5 | ult | 8 | Hour of the Thin Blade: hat off and tossed, silver light on the blade, ring of white roses, deep crouch, flurry of thrusts, one final thin silver line, catches her hat |
| 6 | hurt | 3 | recoil with hat askew, stagger, recover |
| 7 | ko | 6 | off-balance, falls, knees, lies on her side with petals |

## Lookalike check
Checked against Mizuki (bright blue side ponytail, coral rapier guard) and Renka (long black hime cut): Urara keeps the sharp black bob, small navy hat with white rose, white-and-navy coat-dress and the formal upright stance; no deck roll. No red, crimson or magenta on her.

## Known weak spots
- Held frames (a stance frame reused instead of a bad drawing): none.
- Idle motion is deliberately small (proud, still fencer); hat touch and salute carry it.
- Poses come from generated pose grids, so small frame-to-frame changes in detail (trim, bottle count) remain. Feet are pinned to (210, 346) on grounded frames; lying KO frames are centred on the body.
