# Otoha Sagiri (V05), code id `rin`

Batch 02, chunk 02a. Made by Gamer on 17 Dec 2026 from `docs/casting/sprite-briefs/batch-02.md` and the approved concept `art/character-designs/concepts/v05-otoha-sagiri/concept-sheet.png`.
Tracker: SR, void, Skirmisher (crit) (code: SSR; Raf decides rarity). Element and colours follow Kasting's tracker (Raf's decision); motion and effects follow the live kit in `veilforge-game/src/core/kits.js`.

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
| 0 | idle | 6 | knife-juggler idle: spins and flips a dagger, coat and scarf sway |
| 1 | walk | 8 | long prowling strides, coat tails streaming |
| 2 | atk | 7 | basic: wind-up, two underhand knife throws with grey mist, dash, crossing X slash |
| 3 | cast | 6 | s0 Two at Once: draws two knives, double throw with grey-green mist, stabbing lunge (2 hits, poison) |
| 4 | cast2 | 6 | s1 Step Out of It: scarf up, vanishes into grey mist, sidestep with a mist afterimage (haste, power) |
| 5 | ult | 8 | No Second Cut: sheathes, mist pools, ring of hovering knives, low dash, one long silver cut, knives fall |
| 6 | hurt | 3 | recoil, stagger, recover |
| 7 | ko | 6 | off-balance, falls, knees, lies on her side with both daggers |

## Lookalike check
Checked against Shizuku (icy-blue bob), Yoru (platinum undercut with long fringe, navy coat), Sora (silver pixie with cobalt) and Tamao (calico cat, daggers): Otoha keeps the spiky platinum undercut, long charcoal coat and vermilion scarf, and stands tall. Effects stay grey mist and steel, never violet.

## Known weak spots
- Held frames (a stance frame reused instead of a bad drawing): idle-5 reuses idle-0, ult-7 reuses ult-0.
- The vermilion scarf reads quite red at 1x; it is the approved colour. Her skin tone is darker in some generated poses than in the concept.
- Poses come from generated pose grids, so small frame-to-frame changes in detail (trim, bottle count) remain. Feet are pinned to (210, 346) on grounded frames; lying KO frames are centred on the body.
