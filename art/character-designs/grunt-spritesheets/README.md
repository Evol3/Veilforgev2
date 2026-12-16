# Grunt sprite sheets (Ashen Legion)

Concept art only, not wired into the game. One folder per grunt. The chibi style follows `art/spritesheets/*.jpg`.

Each folder has:

- `sheet.png`: transparent PNG, 4 columns by 4 rows, 1192x804. Every cell is 298x201, the same cell size as the roster sheets in `art/spritesheets/` (1792x1008 split 6x5).
- `frames/<action>-N.png`: each cell as its own 298x201 transparent PNG. The character faces right and stands on a baseline 4 px above the cell bottom, centred horizontally. Every frame of one grunt uses the same scale.
- `idle.gif` and `attack.gif`: looping previews (150 ms and 120 ms per frame).

## Layout

| Row | Frames |
|---|---|
| 1 | idle-1 to idle-4 |
| 2 | walk-1 to walk-4 |
| 3 | attack-1 to attack-4 (wind-up, swing, impact, recover) |
| 4 | hurt-1, hurt-2, defeat-1, defeat-2 |

The in-game fighters use `public/veilforge/sprites/<name>/idle-1..4.png`. To wire a grunt, copy the frames you need and add the enemy in the game code. That has not been done.

| Name | Role |
|---|---|
| ash-footsoldier | Sword footsoldier. Basic line infantry with a one-handed sword and round buckler. |
| ash-pikeman | Spearman. Long spear, keeps enemies at reach with forward thrusts. |
| ash-bulwark | Shield bearer. Tower shield and spiked mace, the tank of the squad. |
| ash-crossbowman | Crossbowman. Hooded ranged shooter with a heavy crossbow and goggle visor. |
| ash-acolyte | Acolyte caster. Hooded robed mage with a bone staff and red crystal, casts blood-red runes. |
| ash-skulker | Dagger skirmisher. Fast hooded scout with twin curved daggers. |
| ash-brute | Heavy brute. Huge horned heavy with a two-handed war hammer and ground smash. |
| ash-sergeant | Squad leader. Ornate armour, red plume, single falchion and a signal horn. |

## Weak frames: what was fixed (polish pass, Dec 2026)

All 40 grunts (Ashen Legion and the four new factions) had a polish pass. Sheet format and file names are unchanged (4x4 grid, 298x201 cells, transparent). The frames, `sheet.png`, `idle.gif` and `attack.gif` were rebuilt for every grunt.

Fixed:
- Walk rows: rebuilt by hand in Pillow from a good pose for all 40 grunts. Legs alternate front and back, the body bobs 1 px, and capes and hems trail behind. Weapons and shields are masked out so they don't bend with the legs.
- ash-footsoldier: the buckler is back on the off hand in every frame (dropped beside the body in defeat). No chibi frame had the buckler to copy, so it was drawn at the same pixel scale from the anime design.
- ash-footsoldier, ash-sergeant, voidsworn-sergeant: attack-3 keeps the blade visible with a slash trail behind it, not a smear in its place.
- thornwild-footsoldier: attack-3 shows the full sword with the green trail behind it. attack-1 and attack-2 now lean back for the wind-up and forward for the strike.
- ash-crossbowman and voidsworn-crossbowman: the attack row goes aim, fire (with recoil and muzzle flash), bolt in flight, recover.
- rimeguard-bulwark and thornwild-bulwark: the attack row is a shield bash (brace, charge, impact, recover). The shield shows in all four frames.
- rimeguard-pikeman: a clear spear thrust (draw back, thrust, impact, recover).
- onikage-skulker: a dagger lunge (crouch, lunge, impact, recover).
- rimeguard-sergeant: idle-1 to idle-4 and the walk row are rebuilt from frames that hold the sword, so the sword never goes missing.
- onikage-bulwark: the walk row is rebuilt from a pose with the shield, so the shield shows in all four frames.
- voidsworn-sergeant: attack-1 is a wind-up from the attack-2 pose with no floating shards. Stray shards are removed from attack-4.
- rimeguard-brute: attack-1 is a wind-up from the attack-2 axe pose, so the axe no longer jumps.
- ash-acolyte: the blood-red rune circle is back in attack-2 to attack-4 (forming, full, flare).
- ash-pikeman: hurt-1 is a recoil from the idle pose with no thrust effect.

### Still rough

- Walk strides are made by moving and shearing the legs of one pose. Knees don't really bend, so the stride reads well at game size but looks stiff zoomed in. On long robes and capes (acolytes, thornwild-shaman) the stride is mostly bob and hem sway.
- Rebuilt attack rows come from one or two source poses, with lean, offsets and effects added. They read as wind-up, strike and recover, but they are not fully redrawn key poses. voidsworn-sergeant attack-1 and attack-2 are close.
- ash-sergeant: the attack-3 slash trail sits slightly above the blade.
- Crossbow rows show recoil and a bolt, but no reload.
- Not on the original list, so left as they were: ash-skulker attack-2 and ash-bulwark attack-3 still have a slash effect over most of the weapon.

## Other factions

Four more factions have the same sheet format, one subfolder each: `rimeguard/`, `onikage/`, `thornwild/` and `voidsworn/`. Each holds eight `<faction>-<role>` folders. The Ashen Legion folders above are unchanged.

### Weak frames in the new factions

The new factions were polished in the same pass. See "Weak frames: what was fixed" above for what changed and what is still rough.
