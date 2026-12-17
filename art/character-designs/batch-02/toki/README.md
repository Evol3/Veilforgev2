# Kozue Shiokaze (V07), code id `toki`

Batch 02, chunk 02a. Made by Gamer on 17 Dec 2026 from `docs/casting/sprite-briefs/batch-02.md` and the approved concept `art/character-designs/concepts/v07-kozue-shiokaze/concept-sheet.png`.
Tracker: SR, storm, Marksman (code: SSR, water; tracker element used per Raf). Element and colours follow Kasting's tracker (Raf's decision); motion and effects follow the live kit in `veilforge-game/src/core/kits.js`.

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
| 0 | idle | 6 | crossbow cradled, scarf and ponytail flutter, taps goggles, spins a bolt |
| 1 | walk | 8 | bouncy jog, crossbow across her chest |
| 2 | atk | 7 | basic: shoulders the crossbow, two-bolt burst with wind streaks, cranks the lever |
| 3 | cast | 6 | s0 One Breath: kneels, goggles down, one long piercing bolt with a wind spiral |
| 4 | cast2 | 6 | s1 Pin Them: hops back, heavy weighted bolt fired down-forward (stun) |
| 5 | ult | 8 | Heron Shot: wind aura and heron feathers, rapid fan volley, final heavy shot, blows on the tip |
| 6 | hurt | 3 | recoil, stagger, recover |
| 7 | ko | 6 | off-balance, falls, knees, lies on her back with the crossbow |

## Lookalike check
Checked against Kairi (dark-teal braids), Kaien (sea-green undercut), Mio (mint bob): Kozue's hair is bright cyan, short, spiky and high, with the orange scarf and goggles. No bow draw pose (Fuyuka and Wakaba own those).

## Known weak spots
- Held frames (a stance frame reused instead of a bad drawing): none.
- The charcoal jacket reads slightly olive after keying in a few frames. Bolt flashes are small; Forge FX muzzle flash (pending) can add more.
- Poses come from generated pose grids, so small frame-to-frame changes in detail (trim, bottle count) remain. Feet are pinned to (210, 346) on grounded frames; lying KO frames are centred on the body.
