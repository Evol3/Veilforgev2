# Character presentation audit: live game (veilforge-game 0.10.1)

By Stagehand, 17 Dec 2026. Target: `veilforge-game/` at commit `13fd501` (0.10.1), built locally with `python build.py`, screenshots from its own `e2e/look.mjs` (plus a step that closes the daily-gift popups first). Nothing in `veilforge-game/` was changed. The old prototype audit is in [prototype-obsolete/](prototype-obsolete/) and is **obsolete**.

Screens checked at **844x390**, **740x360** (Claude's G5 asks) and **360x640 upright** (the game turns it sideways, so it plays as 640x360). Upright 390x844 plays as 844x390. Screens with characters: home (hub painting), summon, roster, detail (stats/skills), squad, briefing, story map, VN scenes (vn, vn2, vn3), fight.

Proof:
- Contact sheets of every screen: [images/screens-844x390.png](images/screens-844x390.png), [images/screens-740x360.png](images/screens-740x360.png), [images/screens-360x640.png](images/screens-360x640.png)
- Battle overlays (now vs proposed, real screenshots): [../previews/battle-bars-844x390-before-after.png](../previews/battle-bars-844x390-before-after.png), [740x360](../previews/battle-bars-740x360-before-after.png), [640x360](../previews/battle-bars-640x360-before-after.png). Numbers: [battle-proof.json](battle-proof.json)
- Painting eye lines: [images/eyeline-check.png](images/eyeline-check.png), numbers in [../framing/eyeline-check.json](../framing/eyeline-check.json)
- Machine-readable list: [inventory.json](inventory.json)

"Proposed" screenshots come from a **local copy** of the game with a 3-line change in `fight.js` (front row 25 units up, its bars under the feet). That copy lives outside the repo. The real change is Claude's call.

## Findings, worst first

| # | Severity | Screen | What is wrong | Proof | Code |
|---|---|---|---|---|---|
| L1 | High | Battle | **Front-row HP bars, element chips and status chips are drawn across the back-row fighters.** The bars sit at feet − size×62 (about 380 units up) and the back row stands at 455, between the front fighters, so every bar lands on a back fighter's legs or waist. 4 crossings at 844x390 and 740x360, 5 at 640x360. Bars are drawn after the sprites, so they always win. | battle-bars-*.png (red boxes) | `src/view/fight.js:65` (GL bar, `by=y-s*62`), `:40` (`.elb` and `.over` chips), `:4` `FORM` |
| L2 | Medium | Battle | **Bars clip the top of every head.** The bar line is 141 px above the feet in a 256x192 cell. All 33 current 256x192 sheets reach 145–151 px, so the bar box (10.5 units tall) covers the top 4–8 screen px of hair, ears and ornaments. Gamer's `kael` pilot `game-sheet.png` (512x384) reaches y 33 in idle, 30 px above the bar line. | battle-bars-844x390 (top row) | `fight.js:65`, `:40` |
| L3 | Medium | Battle | **Front feet nearly touch the bottom panel on 360-tall screens.** Panel top is at 657 units, front feet at 640: 17 units (7 px) at 740x360 and 640x360, 34 at 844x390. The auras and shadows already touch it, and there is no room for anything under the feet. | magenta line in battle-bars-*.png | `fight.js:4` FORM y 632–640 |
| L4 | Medium | Battle | **Front row crowds on narrow screens.** FORM uses fixed fractions of the width, so front fighters are 302 units apart at 844x390 but 248 at 640x360. A 256-cell idle wider than about 135 px touches its neighbour there. Now: shizuku 179, pell 167 (hawk), beniko 146, ylva 143, himari 143, yoru 138. Gamer's kael pilot idle is 278–288 px wide in its 512 cell (139–144 at 256). | battle-bars-640x360 | `fight.js:4`, `:13` `pos()` |
| L5 | Medium | Story, menus | **`person()` throws away `o.dy` and `o.flip`.** `(o.dy\|\|0)*0` means the roster/detail bob that `stand()` asks for never shows, and no story motion is possible. `vn.js` passes `flip` for the right slot, but `person()` never reads it. Maybe this is on purpose, but then the callers carry dead code. The story-motion clips here need `dy` to work. | code | `src/view/places.js:19`, `src/view/app.js:118`, `src/view/vn.js:17` |
| L6 | Low | Battle | The "−5 stamina, 95 left" toast sits at 23% height in the middle, over back-row heads at 740x360 and 640x360 (Akari in the shots). | battle-bars-640x360 | `src/view/skin.css:66` `#tot` |
| L7 | Low | Battle | The void weather tiles small purple pixel wisps over the whole fight (`void-wisps` + `rift-mote`). At phone size they look like stray or dead pixels: the "weird spots" Raf asked about. It is a design choice, so it's flagged only. | screens-844x390 fight | `src/view/weather.js` `air()` |
| L8 | Info | Story | **Painting eye lines are right.** All 33 paintings in the game have `face` values within 3% of a face detector, or checked by eye where the detector found nothing. No change needed. | images/eyeline-check.png | `src/core/data.js` `u(...)` |
| L9 | Info | All | Already known, **not re-filed**: the paintings show the old looks and don't match the revamped sprites (G1, ART-REQUESTS); the sprite redos and bigger cells (G2, G7, ART-REQUESTS); Gin and Sumire redo; #3. | — | — |
| L10 | Info | Story | The 16 `HOLD` fighters have no painting, so scenes show them by name only. That is the rule in AGENTS.md, not a bug. | — | `src/core/data.js:10` |

Screens with no character problem found at these sizes: home (hub painting), summon banner, roster and detail paintings, squad and briefing thumbnails, VN two-speaker and one-speaker layouts. The paintings are drawn whole in a slanted frame, so nothing is cut badly. At 844x390 the bottom ~21% of a VN painting falls below the screen; that is the design (bust shot).

## Not done or weak
- Battle numbers use the **median** sprite body (123x147 px in a 256 cell). Single fighters vary; per-fighter boxes are in `framing.json` → `characters.<id>.battle`.
- The "proposed" fix still puts bars on the panel edge at 640x360. Lift the front row to panel top − 42 units, or make the panel shorter there.
- The fight screenshots before and after are from different moments of the same scripted turn, so statuses differ.
