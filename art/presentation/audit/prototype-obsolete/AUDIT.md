> **OBSOLETE (17 Dec 2026).** This audit, and everything else in `prototype-obsolete/`, was made against the old Grok-app prototype (top-level `src/`, `server/`, `public/`). That is not the live game. The live game is Claude's `veilforge-game/` (0.10.1). The current audit is [../AUDIT.md](../AUDIT.md). Kept only for history; do not build on anything here. Images were reduced to 256-colour PNGs to save space.

# Veilforge character presentation — Phase 1 audit

By Stagehand. Repo HEAD at audit time: \`f60b785\`. Nothing under \`src/\`, \`art/spritesheets\`, \`art/cards\`, \`public/\` or \`art/character-designs/\` was changed. \`art/character-designs/cast-revamp/\` was only read.
Machine-readable list: \`inventory.json\`. Screenshots and annotated proof: \`images/\`.

## 1. Character inventory

**Playable (19, from \`src/game/data.ts\` \`UNITS\`).** The same units also appear as stage enemies.

| id | name | rarity | live portrait \`public/veilforge/<id>.jpg\` | battle sprite sheets in \`public/veilforge/sprites/<id>/\` | in \`UNIT_SHEETS\` |
|---|---|---|---|---|---|
| nyxara | Nyxara Mikazuki | eclipse | 1152x1728 JPG | idle, attack, ult | idle, attack |
| kael | Homura Infernum | eclipse | 1152x1728 JPG | idle, attack, ult | idle, attack |
| seraphine | Seraphine Shion | eclipse | 1152x1728 JPG | idle, attack, ult | idle, attack |
| vorr | Vorr | eclipse | 1152x1728 JPG | idle, attack, ult | idle, attack |
| mira | Mizuki | nova | 1152x1728 JPG | idle, attack, ult | idle, attack |
| rook | Shiden | nova | 1152x1728 JPG | idle, attack | **not wired** |
| lunette | Kohaku | nova | 1152x1728 JPG | idle | idle |
| jin | Jin Kurogane | nova | 1152x1728 JPG | idle, attack | **not wired** |
| halden | Garan | nova | 1152x1728 JPG | idle, attack | **not wired** |
| brine | Kairi | blaze | 1152x1728 JPG | idle | idle |
| ylva | Fuyuka | blaze | 1152x1728 JPG | idle, attack | idle, attack |
| ivyne | Seiran | blaze | 1152x1728 JPG | idle, attack | idle, attack |
| puck | Tetsu | blaze | 1152x1728 JPG | idle, attack | idle, attack |
| aoi | Aoi Ren | spark | 1152x1728 JPG | idle | idle |
| pell | Tsubame | spark | 1152x1728 JPG | idle, ult | idle |
| sable | Kuroha | eclipse | 1152x1728 JPG | none | no |
| dren | Kaien | nova | 1152x1728 JPG | none | no |
| toma | Toma Arata | spark | 1152x1728 JPG | none | no |
| wynn | Akari | blaze | 1152x1728 JPG | none | no |

Other art per character, all opaque: \`art/cards/<id>.jpg\`, \`art/full/<id>.png\`, \`art/ults/<id>.jpg\`, \`art/spritesheets/<id>.jpg\` (concept sheet on a background, copied to \`public/veilforge/spritesheets/\`), and \`public/veilforge/cast/<id>.jpg\` for the chronicle.

**Battle sprite sheets.** Every \`sheet-transparent.png\` is RGBA with a 2x2 grid of 4 frames. There are two cell sizes: 512x512 sheets (256 px cells: aoi, brine, kael idle/attack, lunette, nyxara idle/attack, pell idle) and 256x256 sheets (128 px cells: everything else). Feet sit at about 13.3–13.7% of the cell height above the bottom of the cell (16–17 px in 128 cells, 35 px in 256 cells; nyxara attack 14.8%). No content touches a cell edge.

**Enemies / grunts.** 5 grunt factions in \`art/character-designs/grunts/\` (ash, onikage, rimeguard, thornwild, voidsworn), with concept art and 4x4 sprite sheets in \`art/character-designs/grunt-spritesheets/\`. None are wired into the game (issue #1). Live stages use the playable units as enemies.

**NPCs / story.** \`public/veilforge/cast/*\` and \`public/veilforge/sheets/*\` (Nyxara sheets) exist, but \`chronicle.tsx\` and \`casting.tsx\` only render text. **The live app has no story/visual-novel or dialogue-portrait screen yet.** Story scripts and storyboards were added in recent commits, so these screens are probably coming.

**Banner women.** 16 new women in \`art/character-designs/women/\` / \`art/spritesheets/women/\`, not wired.

**FX.** 6 effect sheets in \`public/veilforge/sprites/fx/\` (bloom, flame, impact, storm, tide, void). They are declared in \`FX_SHEETS\`.

**Cast revamp (in progress, read-only).** See section 5.

## 2. Screens that show character art, and how they draw it

| screen | code | how the art is placed |
|---|---|---|
| Entrance / intro | \`src/components/veil/app.tsx:212-256\` | \`entrance.jpg\` full-screen \`object-cover\` |
| Home (Altar) | \`home.tsx:33-38\` | party leader portrait, section \`h-[62dvh]\`, \`object-cover object-top\`; desktop right aside \`app.tsx:203\` \`h-64\` |
| Summon / banner | \`summon.tsx:50-52\` | featured portrait in an \`h-80\` header, \`object-cover object-top\` |
| Reveal focus | \`reveal.tsx:78\` | full-screen \`object-cover object-top\` |
| Reveal results | \`reveal.tsx:117\` | \`Portrait\` in \`aspect-[2/3]\` cards, 5 columns |
| Pact → Lineup | \`lineup.tsx:7-11, 52-56, 75, 111\` | slots \`h-36/h-40/h-44\`, \`object-[center_18%]\`; bench thumbnails \`h-16\` \`object-top\` |
| Pact → Codex grid | \`roster.tsx:75-77\` | \`Portrait\` in \`h-32\` cards, \`object-top\` |
| Character detail | \`roster.tsx:96-98\` | \`Portrait\` in an \`h-80\` header, \`object-top\` + gradient |
| Battle | \`battle.tsx:289-330\`, \`cast.tsx:279-357\` | **SVG \`FighterModel\`** in each \`PlatformActor\`: \`absolute bottom-[22%] w-[18%]\`, figure box \`h-36\`; allies \`left 4+11i%\`, enemies \`left 58+13i%\`; z-10, or z-30 while moving |
| Supply → medal exchange | \`shop.tsx:99-101\` | \`Portrait\` thumbnail \`h-20 w-14\` |
| Chronicle / Casting | \`chronicle.tsx\`, \`casting.tsx\` | no art |

\`Portrait\` (\`bits.tsx:80\`) defaults to \`object-cover object-top\`. **Every portrait slot is the same 1152x1728 image cropped differently by the slot's aspect ratio.** With \`object-top\`, a wide slot cuts off the bottom; it never cuts off the top of the source image.

**Key fact: the battle sprite sheets are never displayed.** \`sprite.tsx\` (\`UNIT_SHEETS\`, \`SheetPlayer\`, \`BattleFigure\`) is not imported by any component. Battle draws flat, faceless SVG stick figures from \`cast.tsx\`.

## 3. Findings

Severity: **high** = clearly broken or misleading in the live game; **med** = clearly visible, hurts the look; **low** = minor or only matters later.

| id | character | screen | problem | severity | evidence | likely cause | proposed fix |
|---|---|---|---|---|---|---|---|
| F01 | all 19 | battle | Battle shows faceless SVG placeholder figures, not the character art. No character is recognisable in battle. | **high** | images/annot-battle-overlap-names.png, images/screen-battle-4-1-idle.png | \`battle.tsx\` → \`PlatformActor\` → \`FighterModel\` (\`cast.tsx\`); \`sprite.tsx\` is never imported | Phase 2: use the revamp sprite sheets in battle with a framing spec (anchor = feet baseline) |
| F02 | all | Pact lineup (390x844) | The leader slot's portrait covers the **Codex** button, so it cannot be tapped by a normal click. Playwright's click was intercepted by the \`IMG\`. | **high** | images/annot-lineup-codex-and-bottom-row.png | leader slot art overflows upward over the header row (\`lineup.tsx:39-40\` button vs slot 0 art \`:75\`); no \`overflow-hidden\`/\`z-index\` on the header | Clip the slot art to its card, or give the header \`relative z-10\` |
| F03 | all | battle | Actor boxes are 18% wide but spaced 11% (allies) and 13% (enemies) apart, so neighbouring boxes overlap by 7% / 5% of the stage width. Drawn figures nearly touch, and the **name labels collide into one run** ("KurohaHomuraNyxara…"). | **high** | images/annot-battle-overlap-names.png, images/screen-battle-4-1-idle.png | \`cast.tsx:321\` \`w-[18%]\`; \`battle.tsx:312\` / \`:322\` spacing; name at \`cast.tsx:347\` | Narrower slots with a gap, or drop per-figure names and show names in the HP/turn UI; depth rows (front/back) for 5+ units |
| F04 | Nyxara (leader) | Pact lineup 360x640 | On a short screen the leader card is pushed up under the top bar and its head is cut off. | med | images/annot-lineup-360x640.png | fixed-height slots (\`h-36\`…\`h-44\`) and no small-height layout | Size the lineup with \`dvh\`/aspect ratios, or keep the top of the head in a safe area |
| F05 | Aoi, Kairi (bottom row) | Pact lineup 390x844 | The bench / "Deployable 5/5" panel covers the bottom of the lower-row cards and hides their names. | med | images/annot-lineup-codex-and-bottom-row.png | fixed heights plus the bench panel stacked below with no scroll room | Let the stage shrink, or put the bench below in normal flow with padding |
| F06 | brine, lunette, vorr, ylva | source portraits (any \`object-top\` slot) | The art itself is cut at the top edge of the source image: Kairi's hat brim, Kohaku's fox ears, Vorr's horns and Fuyuka's antlers/hair touch the top row. Any slot that shows the full height shows the cut. | med | images/annot-portrait-top-edge.png | source art cropped at the canvas top | Regenerate or extend with headroom, or use per-character offsets. The framing spec should record head-top per portrait. |
| F07 | all | home, summon, detail, lineup, codex | Crop is decided only by slot aspect. The \`h-80\` headers (summon, detail, 390x320) show only ~55% of the source height; lineup side slots ~59%; reveal focus crops ~31% of the width. Framing differs a lot between screens and is not tuned per character. | med | images/screen-summon-390.png, images/screen-detail-nyxara-390.png, images/screen-lineup-430x932.png | one image + global \`object-top\` / \`object-[center_18%]\` (\`bits.tsx:80\`, \`lineup.tsx:75\`) | Per-character focal point (face centre) and per-slot crop boxes in the framing spec |
| F08 | all | battle | Figures are ~63 px tall in a 48dvh (~405 px) field, so about 80% of the battle stage is empty. | med | images/screen-battle-1-1-idle.png | figure box \`h-36\` with SVG figures drawn small inside it; SVG scale 0.86 (puck, aoi) / 1.06 (broad) | Scale sprites to a target height (~55–65% of stage height); per-character scale in the spec |
| F09 | lunette, nyxara, brine, kael, vorr… | (unused) battle sheets | Magenta/pink fringe on transparent edges: lunette idle 492 px, nyxara ult 649, nyxara idle 285, kael idle 202 / attack 194 / ult 247, brine idle 244, vorr ult 110, vorr idle 61. Visible as a pink halo on light backgrounds. | med | images/annot-sprite-fringe-specks.png | background removal left chroma-key colour in semi-transparent edge pixels | Defringe / recolour edge pixels from nearby opaque pixels; or replace with revamp art |
| F10 | nyxara, seraphine, lunette, pell, brine | (unused) battle sheets | Isolated stray specks (opaque islands ≤12 px): nyxara idle 66, seraphine ult 57, kael ult 51, lunette idle 27, nyxara attack 25, seraphine attack 25, pell idle 15. | low | images/annot-sprite-fringe-specks.png | keying leftovers | Remove small connected components |
| F11 | all sheets | (unused) battle sheets | Two resolutions mixed: 256 px and 128 px cells. The 128 px sheets are muddy and blurry when shown at battle size. | low (now) / med (if wired) | inventory.json (frame cell sizes) | assets made in separate batches | Use the revamp sheets (one format) instead |
| F12 | sable, dren, toma, wynn | (unused) | No battle sprite sheets at all for Kuroha, Kaien, Toma Arata, Akari. | low | inventory.json | not produced yet | Covered by the revamp (all four are in cast-revamp) |
| F13 | jin, halden, rook | (unused) | Sheets exist but are not listed in \`UNIT_SHEETS\` (\`sprite.tsx:11\`). | low | inventory.json | mapping incomplete | Not needed if the revamp replaces these sheets |
| F14 | all | story / VN | No story or dialogue screen exists yet, so story framing and animations cannot be audited in game. | low | — | not built | Define the VN staging spec in phase 2 before Claude builds the screen |

Duplicate check: jin and halden idle sheets look similar in style and pose but are different files (different MD5 and pixels). Not flagged as duplicates.

## 4. Content-rule check

- **Adult designs:** all 19 playable portraits and the 16 banner women look like adult anime designs. Some women are revealing (bikini-armour / thigh-high / cleavage fanservice) but nothing explicit was seen.
- **Grunts faceless/masked:** pass. All inspected grunt heads (ash, onikage, rimeguard, thornwild, voidsworn) wear masks, helmets or hoods.
- **Copyrighted names/designs:** no clear copies found. Note: "Homura" (kael) is also the name of a well-known anime character; the design did not look copied. Worth a naming check by the casting owner, not a violation I can confirm.
- The SVG battle placeholders are faceless for every unit. That is a presentation problem (F01), not a grunt rule issue.

## 5. Cast revamp (in progress) — read-only notes

At audit time the folder holds 28 characters. 20 are tracked in git; 8 are untracked and in progress: emiri-hisui, himari-rosa, hinata-ori, kotone-kin, mao-enka, shirase-kuren, shizuku-rei, yoru-shiro. That is more than the eight named in the brief. Batches 2 and 3 are already committed (8cefe95, 296a293). The eight named revamped characters are all present.

Common format for all of them:
- \`sheet.png\` is 1192x804, a 4x4 grid of **298x201** cells.
- \`frames/*.png\` are 298x201 RGBA, 16 frames each.
- **Feet baseline: 4 px above the bottom of every frame** (gap 4 on all frames checked).

| id | idle-1 content height (px) | idle-1 content x-range | feet gap |
|---|---|---|---|
| jin | 193 | 80–216 | 4 |
| kael | 192 | 81–215 | 4 |
| lunette | 180 | 55–241 | 4 |
| mira | 193 | 67–230 | 4 |
| nyxara | 193 | 70–227 | 4 |
| rook | 193 | 55–241 | 4 |
| seraphine | 190 | 51–245 | 4 |
| vorr | 191 | 67–230 | 4 |

Lunette is noticeably shorter (180 vs ~192). Wide weapons (lunette, rook, seraphine) reach further sideways, so slot width must allow ~190 px of a 298 px cell. Full per-character data for all 28 is in \`inventory.json\` → \`cast_revamp_in_progress\`. Contact sheet: images/cast-revamp-idle-frames-readonly.png.

## 6. Phase 2 fix plan (outline)

**Framing spec** (\`art/presentation/framing/framing-spec.json\` + doc):
- Canonical sprite canvas: the revamp 298x201 cell. Pivot = feet baseline, 4 px above the bottom, horizontally at the body centre (not the weapon centre).
- Per character: feet x, content bbox per frame, weapon overhang left/right, target on-screen height, scale factor, facing.
- Battle: slot positions that leave a gap between figures at 5v5, slot width ≥ widest weapon, name labels moved off the platform line or stacked, z-order (back row < front row < active attacker z-30 < FX < damage numbers < turn label).
- Portraits: per character face centre and head-top; per slot (home, banner, detail, codex, lineup leader/side/bottom, bench, reveal, shop) a crop box or \`object-position\`, plus safe areas for the top bar and bottom nav. Special handling for hats, ears, horns and antlers cut at the source top (F06).
- Story/VN: standing positions (left/centre/right), bust crop, talk/idle loops, and z-order vs the dialogue box.

**Asset cleanup:** defringe magenta edges (F09) and remove specks (F10) on any old sheet still used. Prefer the revamp sheets for battle. Flag source portraits with cut tops.

**Story animations per character:** sprite sheets + JSON (\`{frames:[{x,y,w,h,duration}], animations:{idle,talk,emote_*,enter,exit,hit,victory}, pivot, feet}\`). Plan: idle breathe + blink (4–6 frames), talk (mouth loop, 2–3 frames), 2–3 emotes (e.g. happy, angry, surprised), entrance and exit (slide/fade or step-in), reactions (hit flinch, victory). Start from the revamp idle frames where they exist.

**Integration points for Claude (to be raised as issues later, not now):**
- \`cast.tsx\` \`PlatformActor\`/\`FighterModel\`: swap the SVG for sprites, change slot width/spacing and name labels.
- \`battle.tsx:312, :322\`: slot positions.
- \`bits.tsx:80\` \`Portrait\`: accept a per-character/per-slot \`object-position\`.
- \`lineup.tsx\`: Codex overlap, short-screen clipping, bench covering the bottom row.
- New story/VN screen staging.

## 7. Not verified / limits
- Screenshots are headless Chromium at 390x844 (plus 360x640, 430x932 and 1440 desktop for some screens). Real devices may differ.
- The old battle sprite sheets are not shown in the live game, so their fringe/speck findings come from rendering the files on white/dark backgrounds, not from in-game screenshots.
- Stray-speck and fringe counts are automated thresholds; a few counted pixels may be intentional highlights.
- The revamp folder was changing while I worked. Measurements are a snapshot.
