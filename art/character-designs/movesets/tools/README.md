# Moveset build scripts (pilot)

Gamer's pipeline for SPEC.md v4. Needs Python 3 with numpy, pillow, scipy.
- `mvlib.py`: chroma key (green or magenta) with despill, frame extraction from a generated grid, palette snap to the fighter's cast-revamp sheet.png + pixel.png, binary alpha, stray-pixel removal.
- `build.py`: places frames on the feet anchor, scales, offsets, VFX layers, overflow to fx-front, sheets, GIFs, contact sheet, manifest.json and the 8x8 game-sheet.png.
- `run_<id>.py`: one config per fighter (which generated strip and frame feeds each sheet, holds, hits, offsets, cues, game picks).
Paths at the top of build.py and mvlib.py point at the generated strips (`GEN`) and the repo (`REPO`); change them for your machine.
