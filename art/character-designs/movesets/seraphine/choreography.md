# Seraphine (Seraphine Shion): choreography

Pilot moveset to [SPEC.md](../SPEC.md) v4, from Motion's [MOVES.md](../MOVES.md) entry `seraphine` and her live veilforge-game kit (`veilforge-game/src/core/kits.js`: skills Mending Margin, Unwritten Line; ult Unwritten End from `data.js`). Element and colours: **bloom** (Kasting's roster tracker): sage-green and gold ink. Every frame was drawn for Seraphine: no shared or recoloured motion. She is the caster contrast to Kael: upright, economical, every attack a writing stroke, no club swings.

Frames are 0-based. Body cell 768x512, feet (320, 488). Game export: `game-sheet.png` 8x8 of 512x384, feet (210, 346), scale 0.7503.

| Sheet | Kit | MOVES.md beat | Frames | Beats by frame |
|---|---|---|---|---|
| idle | - | Stance and idle | 8 @ 8 fps, loop | 0 upright scholar, quill vertical nib down, ledger floating at her left; 1-3 writes a small note in the air (glyph on fx-front, fades by 5); 4 blink; 5-6 adjusts her round glasses with one finger; 7 settle |
| move | - | | 8 @ 12, loop | unhurried glide, ledger keeps pace |
| hurt | - | | 4 @ 12 | 0-2 flinch, 3 back to stance |
| ko | - | | 8 @ 10, hold last | sinks to her knees, the ledger drops, lies down with the quill beside her |
| victory | - | | 8 @ 8, hold last, loop_from 6 | closes the book, small smile |
| basic-a | basic | Basics (A) Ink prick | 7 @ 14, hit 4 | 0-2 tilts the quill, draws back, 3 jab, **4 full extension, nib out** (hold +2), 5 wrist flick, 6 back to stance |
| basic-b | basic | Basics (C) Full stop | 8 @ 14, hits 2, 4, 5, 6 | three quick dotting taps (2, 4, 5), **6 firm final dot lunge**, 7 satisfied straighten |
| skill-mending-margin | s0 | Skill 1 Mending Margin | 12 @ 14, hit 9 | 1-6 writes the margin note in two strokes (glyph forms on fx-front 2-9), 7 the note breaks loose and drifts toward the squad, 8-10 hand to her chest as **9 heal-sparkle lands on allies**, 11 stance |
| skill-unwritten-line | s1 | Skill 2 Unwritten Line | 8 @ 14, hit 4 | DASH (the engine rushes her); 0-2 nib drops low behind her, 3-5 one long straight stroke through the target (green line on fx-front), **4 the line crosses the target's words**, 6 the line seals with a snap (silence), 7 stance |
| ult | ult | Ult Unwritten End | 21 @ 14, hit 12 | 0-2 ledger flies up and opens to full size; 3-5 lifts the needle; pages spiral (fx-back 1-12); 6-9 writes the ending in large calligraphy; 10-12 sweeps the quill down, **12 the words drop on the whole enemy line** (unwritten-end cue); 13-16 book shrinks back, closed with one finger; 14-20 ink-tipped petals fall (fx-front), heal and cleanse on allies at 16; 17-20 slight bow and rise (hold) |
| ult-cutin | ult | Cut-in | 6 @ 12, hold last | glasses glint, lips mid-citation, quill nib beside her face; push-in made in code |

## Drawn vs held, and known weak frames
- Key poses come from image generation (one strip per animation) then code cleanup.
- Not drawn: MOVES.md basic (B) Underline, because Unwritten Line uses the same low horizontal stroke; the pilot has two basics.
- Ink prick was redrawn once (sera-prick2) because the first strip lost the staff in 3 of 8 frames; one more frame with a changed robe was dropped, so basic-a has 7 frames.
- The first ult strip lost the quill in its last two frames (pointing with a bare hand); they were cut, and one ult frame with a bent staff was dropped, so the ult has 21 frames.
- Hurt frames 0-2 are a small flinch; the generator kept them close to the stance. They read at battle scale, less so at phone size.
- Unwritten Line has 8 drawn frames (SPEC budget 10-16), padded with holds.
