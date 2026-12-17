# Making battle sprites

The look: a small, big-headed, smooth pixel fighter, like Akari. Every sprite is cut from a generated sheet by `tools/sheets/grid.py`.

## Two kinds of sheet
| Sheet | Where | Layout |
|---|---|---|
| Main sheet, one per fighter | `art/spritesheets/<id>.jpg` | 30 poses, 6 across and 5 down, 1792x1008. Tetsu (`puck`) has 10 across |
| Soldiers | `art/grunts/<id>-sheet.png` | 16 poses, 4 across and 4 down, clear background. Run `grunts.py` |
| Extra poses, optional | `art/concepts/<id>.png` | 6 poses, 3 across and 2 down: stand, run, attack, cast, hurt, knocked down |

All poses face right on plain bright magenta, the same size, with nothing touching.

## Prompt for a six-pose sheet
Attach the fighter's painting from `art/portraits/` and, for matching clothes, their main sheet:

> Pixel art game sprite sheet of this character as a cute chibi, big head, same outfit and weapon. Six full-body poses in a 3 by 2 grid, all facing right, same size: standing, running, attacking with their weapon, casting, getting hurt, knocked down. Plain solid bright magenta background. No text, no frames, no glow, no shadows. Nothing touching or overlapping.

Save the full-size picture, not a screenshot. The ids are in the cast table in [HANDOFF.md](HANDOFF.md).

## Put it in the game
1. Poses are numbered ten times the row plus the column, from 0. Extra poses are 60 to 65. In `grid.py`, use `own('<id>', ...)` to choose poses for each move. Anyone not listed uses `BASE`.
2. If you added a six-pose sheet, add the id to `SIX`.
3. For a new fighter, add the id to `HI` in `src/view/sprite.js`.
4. Run `python tools/sheets/grid.py <id>` and look at `grid.png` in your temp folder. Then `npm run build`.

## What not to do
Sprites warped from the portraits were rejected by the owner. So were Grok's first sprite sheets, which are not the ones in `art/spritesheets/`.
