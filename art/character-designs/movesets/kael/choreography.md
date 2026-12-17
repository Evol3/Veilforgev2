# Kael (Homura Infernum): choreography

Pilot moveset to [SPEC.md](../SPEC.md) v4, from Motion's [MOVES.md](../MOVES.md) entry `kael` and his live veilforge-game kit (`veilforge-game/src/core/kits.js`: skills Ember Fist, Throne’s Decree; ult Dragonwake from `data.js`). Element and colours: **flame** (Kasting's roster tracker). Every frame was drawn for Kael: no shared or recoloured motion.

Frames are 0-based. Body cell 768x512, feet (320, 488). Game export: `game-sheet.png` 8x8 of 512x384, feet (210, 346), scale 0.8407.

| Sheet | Kit | MOVES.md beat | Frames | Beats by frame |
|---|---|---|---|---|
| idle | - | Stance and idle | 8 @ 8 fps, loop | 0 showboat stance, sword on right shoulder, dragon arm low; 1-3 shoulder roll, sword bounce; 4-5 grin; 6 dragon-fist chest thump; 7 settle |
| move | - | (stride) | 8 @ 12, loop | heavy royal stride, sword stays on the shoulder, cape trailing |
| hurt | - | | 4 @ 12 | 0-2 recoil off the sword, 3 back to stance |
| ko | - | | 7 @ 10, hold last | 0-2 stagger, 3-4 sword planted, down on a knee, 5-6 collapse face down |
| victory | - | | 8 @ 8, hold last, loop_from 6 | sword raised, swung back onto the shoulder, chin up |
| basic-a | basic | Basics (B) Shoulder drop | 8 @ 14, hit 4 | 0-1 sword lifts off the shoulder, 2 high over the head, 3 falls, **4 heavy chop into the floor**, 5-6 drag, 7 back up |
| basic-b | basic | Basics (C) Royal backhand | 8 @ 14, hit 3 | 0-2 dragon claw drawn back, **3 wide claw rake**, 4-7 pose |
| skill-ember-fist | s0 | Skill 1 Ember Fist | 8 @ 14, hit 4 | 0-2 short step, arm cocked (offsets step him in), 3 knuckles out, **4 dragon-fist contact**, ember spray on fx-front 3-7, 7 stance |
| skill-thrones-decree | s1 | Skill 2 Throne’s Decree | 12 @ 14, hit 6 | 0-1 plants feet, points the arm, 2-6 drags the greatsword through the 270° lava arc (fx-back), **6 arc complete, rolls over the enemy line**, 8-11 sword planted like a throne, he leans on it |
| ult | ult | Ult Dragonwake | 22 @ 14, hit 9 | 0 stance; 1 sword planted (prop on fx-back to 16); 1-8 charge: scales light, flame pillar on fx-back, **AIR** offsets 3-8 lift him (to -56 px); **9 slams the dragon arm into the ground**, ground fire on fx-front 9-16, dragonwake cue at the target line; 10-16 crouched in the fire; 17-21 stands up out of it, sword back on the shoulder, points at the enemy (hold) |
| ult-cutin | ult | Cut-in | 6 @ 12, hold last | roaring close-up, crown flaring; push-in made in code |

Cues: fire-burst at Ember Fist contact, heavy-impact-burst at the shoulder drop, buff-power-up at the charge, signature dragonwake at the slam (its hits f2, f4). See manifest.json for every fx/sfx cue.

## Drawn vs held, and known weak frames
- Key poses come from image generation (one strip per animation) then code cleanup; holds stretch the hit frames.
- Not drawn: MOVES.md basic (A) Dragon-arm hook, because Ember Fist already uses the hook-and-embers punch; the pilot has two basics.
- Ember Fist has 8 drawn frames (SPEC budget 10-16 for skills): it is a short jab, padded with holds (1: +1, 4: +2).
- Scale drifts a little between strips (about ±5% head height); frames 0-1 of the decree and frame 0 of the ult were rescaled by hand.
- Idle torso drifts up to 5 px between frames (generator jitter); feet are locked to the anchor on every grounded frame.
- The ult charge frames (2-8) show the dragon arm as large swirling flame; the dragon eye opening on the arm is only in the cut-in.
