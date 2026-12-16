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

## Known weak frames

- Walk rows move very little for most grunts. They read as a shuffle, not a full stride.
- ash-crossbowman: the attack row barely changes apart from a small muzzle flash.
- ash-pikeman: hurt-1 still shows the thrust effect on the spear tip.
- ash-sergeant and ash-footsoldier: on attack-3 the blade turns into a slash smear.
- ash-footsoldier: the buckler from the anime design is dropped in the chibi frames.
