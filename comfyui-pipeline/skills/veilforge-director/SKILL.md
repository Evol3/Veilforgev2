---
name: veilforge-director
description: Direct a whole Veilforge video (character reveal, banner, cinematic short, ult showcase) from a brief: write the series bible, shot list and storyboard, get approval, then turn it into ComfyUI scene workflows that keep characters, locations, weapons and voices consistent across every shot. Use before any multi-shot Veilforge video, and when revising one from a note.
---

# Veilforge Director: brief → bible → shot list → storyboard → render → revise by note

The working model is the "director agent" approach used by tools like OpenArt Director: you plan the whole piece first, lock every recurring element in a **bible**, approve a **storyboard of keys** before any animation, and **revise by note** so only the affected shots are redone.

It runs fully locally:
- MOSS + MossMyth draws the keys.
- H3 animates between keys.
- Qwen3-TTS does the voices.
- A ComfyUI scene workflow assembles each shot (see the **veilforge-scenes** skill).

## Why this exists
Without a bible, shots drift apart:
- the establishing shot was a gothic town, but the pillar shots were drawn in a different city;
- she was crouched where she should have been standing;
- "aura claws" turned into swords.

Every one of those came from describing the same thing differently in two places. **The bible is written once. Shots reference it and never re-describe it.**

## Step 1: Brief (ask only what is missing)
- Character(s) and rarity. Rarity sets the ult length: R 5 s, SR 6, SSR 7, UR 8–9, LR 10.
- Deliverable: banner intro, cinematic short, gameplay ult, or all three in one video. Default order: banner → short → ult → intro card.
- Beats in the user's own words. Keep their exact wording for anything they specified, e.g. "standing on top of the pillar, turns to camera, feral crouch, close-up of her claw breaking the pillar as she launches, ult, cut to name card".
- Voice lines and where they land.

## Step 2: Bible (one file per project: `bible/<project>.md`, template in references/bible_template.md)
Lock these, word for word, before drawing anything:
1. **Character card.** Look tags, the design reference image, and a **weapon rule**: what she fights with, and what must never appear, which goes into the negative prompt.
2. **Location cards.** One paragraph per location: the architecture, the light sources (moon position, window colours, fires), the weather and the key props (e.g. "the tall broken column she stands on"). Every shot in a location pastes this paragraph unchanged.
3. **Camera lines.** One per shot, e.g. "medium-wide, slightly behind and below, column top visible under her boots, camera locked off".
4. **Voice card.** The locked voice preset name (see VOICES.md), the language, and the delivery notes.
5. **Colour script.** One element colour per character (Saeka: teal on night blue + warm orange windows).
6. **Continuity facts.** Statements that must stay true across cuts, e.g. "she is ON TOP of the column in shots 1–3", "she is standing in shot 1", "her hands are always fully armoured".

## Step 3: Shot list (`bible/<project>_shots.md`)
One row per shot:

| # | Beat | Location card | Camera line | Keys (poses) | Moves (sec + motion) | Holds | Voice / SFX | Transition |

Rules:
- A **new camera angle is a new shot.** Inside one shot, every key uses the same camera line and the same seed.
- **Transitions between shots:**
  - **Push-in:** H3 first-and-last-frame from the wide shot's last key to the next shot's first key. Use it for zooms like establishing → closer.
  - **Match-cut:** the end pose of one shot equals the start pose of the next.
  - **Impact cut:** cut on a flash or smear frame.
  - Never hard-cut between two locations that are supposed to be the same place.
- Fast moves get an extra in-between key. One move should not exceed about 0.9 s without one.
- No repeated beats. The signature move is used once, in the ult.
- The intro card comes last: the card pose plus a name overlay.

## Step 4: Storyboard gate (always stop here for approval)
1. Draw every key with 2–3 seeds each.
2. Make one contact sheet per shot, labelled with shot number, key number and seed.
3. Pick a seed per key. Check each against the bible:
   - the right location?
   - the right standing/crouching state?
   - no forbidden weapon?
   - hands armoured?
   - no tongue or face markings?
   - framing consistent within the shot?
4. Send the sheets to Rafael **before animating**. Animation costs 5–10 min per move; a key redraw costs 25 s.

## Step 5: Render
- Each shot becomes a scene workflow: the scene JSON holds `camera`, `keys` (with `file` set for approved keys), `segs`, `holds`, `voice_line` and `ambience`. One Run per shot.
- A final **sequence workflow** joins the shots in ComfyUI (LoadVideo → trims → ConcatenateVideo), lays the voice lines and music over the top, adds the name card overlay at the end, and saves one mp4.
- Never run CPU voice jobs while video is rendering. The PC runs out of RAM and everything slows down about 10×.

## Step 6: Revise by note (don't rebuild)
Map each note to the smallest change:

| Note | Change |
|---|---|
| "she should be standing" | Redraw that one key, re-run only the moves touching it |
| "wrong place / looks like somewhere else" | Fix the location card, redraw that shot's keys |
| "it has swords" | Fix the weapon rule and negative, redraw only the keys with weapons in them |
| "too slow / floaty" | Shorter move or an extra key |
| "repeated beat" | Replace one shot's move |
| "voice" | Change the voice preset or delivery; no re-render needed |

Record every note and its fix in the bible's **Revision log**, so the next project starts from the corrected rules.

## Output checklist (report honestly)
- Every shot obeys the bible (location, state, weapon, wardrobe).
- The joins between shots are push-ins, match-cuts or impact cuts, not accidental jumps.
- Exactly one voice, on the right beats. Ambience under every hold. Music under everything once available.
- The ult length matches the rarity.
- The name card is at the end.
