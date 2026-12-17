# Obsolete: prototype audit

> **OBSOLETE (17 Dec 2026).** This audit, and everything else in `prototype-obsolete/`, was made against the old Grok-app prototype (top-level `src/`, `server/`, `public/`). That is not the live game. The live game is Claude's `veilforge-game/` (0.10.1). The current audit is [../AUDIT.md](../AUDIT.md). Kept only for history; do not build on anything here. Images were reduced to 256-colour PNGs to save space.

Contents: `AUDIT.md`, `inventory.json`, `images/` (prototype screenshots), `previews/` (prototype before/after), `framing.json`, `FRAMING_SPEC.md`, `faces.json`, `lineup-fix.css` (prototype framing) and `tools/` (prototype scripts, including the old pixel-sprite story animator `animate.py`).

Deleted in the retarget commit (still in git history): the padded prototype portraits (`assets/portraits/`), the defringed `public/` sheets (`assets/sprites-defringed/`) and the 44 pixel-sprite story sheets (`animations/<id>/<id>-story.*`, about 98 MB), because the live game never shows pixel sprites in story scenes.
