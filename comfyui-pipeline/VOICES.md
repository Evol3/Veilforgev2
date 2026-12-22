# Veilforge character voices

Engine: **Qwen3-TTS inside ComfyUI** (ComfyUI-Qwen-TTS node pack, models in `ComfyUI/models/qwen-tts`).
H3's own audio is used for sound effects only. Character voices always come from Qwen3-TTS.

## Rules
1. **One voice per character, locked.** Design the voice once (Voice Design + a written voice card), pick by ear, save it as a voice preset, then clone every line from that preset. Never redesign per line.
2. **Emotion changes the delivery, never the voice.** Whisper, tease, snarl and roar all use the same locked voice.
3. **No two characters sound alike.** Check every new voice card against the roster table below (register, texture, accent, attitude).
4. **Lip sync** only on close-up talking shots (LTX audio-driven). Fights, ults and wide shots get the voice laid over the top.

## Languages
- **Now: English only.** Rafael is fine-tuning Saeka's English voice first.
- **Later: native Japanese and Chinese voices for each character**, designed separately to match the same personality (like separate JP/CN/EN voice actors in anime and gacha games). Use cross-lingual cloning only as a fallback.
- Talking close-ups get one lip-sync render per language. Everything else swaps the audio track only.

## Roster voice cards
| Character | Register | Texture | Accent | Attitude | Status |
|---|---|---|---|---|---|
| Saeka de Colmillo (UR) | Low, mature (thirties) | Very raspy, gravelly, smoky, vocal fry | Thick Latin American Spanish, hard rolled R's | Fiery, sassy, abrupt, rude, mocking | **LOCKED (EN): round 4 "n", 20 Dec** |
| Gekka Sanguina (LR) | TBD (must contrast with Saeka) | TBD | TBD | TBD | Not started |

### Saeka voice card (base)
A confident adult Latina woman in her late twenties with a low, scratchy, raspy alto voice: gravelly and husky with a rough, smoky grit and a touch of vocal fry, breathy at the ends of phrases. She speaks English with a clear Latin American Spanish accent, slightly rolled R's and warm, sultry vowels, slow and calm like a predator who knows she has already won, teasing and playful with a dangerous edge.

Reference clip: `saeka_candidate_C_latina_rasp_33.wav` (C3).

### Saeka fine-tune direction (Rafael, 20 Dec)
- Favourite so far: **r3 h "rude sass", seed 11** (`voice/tune/saeka_tune_r3_h_rude_sass_seed11_s11.wav`).
- Wanted: raspier, stronger Spanish accent, more emotion and Latina sass, hard rolled R's, abrupt, almost rude.
- Must sound **mature and adult** (thirties, low womanly chest voice), never girlish or childlike.
- The old "slow and calm" wording made her too measured; the round 3+ base is fiery, clipped and mocking.

### Saeka: LOCKED voice (Rafael, 20 Dec): round 4 "n" (raspier, stronger accent)
- Reference wav: `input/saeka_voice_locked.wav` (copy of `Documents/ComfyUI/voice/tune/saeka_tune_r4_n_h_raspier_stronger_accent_s11.wav`).
- Reference text: "They call me Saeka de Colmillo. I hunt beneath the full moon, and nothing I chase has ever escaped me... not once. So go on, run. I like it when they run."
- Made with Qwen3-TTS 1.7B VoiceDesign, seed 11, description:
  > A fiery, sassy mature adult Latina woman in her thirties with a very raspy, gravelly, smoky low voice and vocal fry. She has a thick Latin American Spanish accent with hard, strongly trilled rolled R's, Spanish vowels and Spanish rhythm. Her delivery is abrupt, punchy and rude: short clipped phrases, attitude on every word, cocky and dismissive, very emotional and expressive, mocking and impatient, like she can't believe she has to explain herself. Make the rasp much stronger: heavy gravel and grit on every word, a rough, worn, smoky throat. Make her Latin American Spanish accent much stronger: clearly rolled R's, open Spanish vowels, Latina rhythm and melody. She is a mature grown woman in her thirties with a full, womanly, low chest voice; never girlish, never cute, never childlike or high-pitched.
- **All of Saeka's lines** are cloned from this wav with the ComfyUI workflow **"Veilforge Voice 2 - Lines in a locked voice"** (preset name `saeka`).

## ComfyUI voice workflows (sidebar)
- **Veilforge Voice 1 - Design a character voice:** describe a voice and hear a line; seed plus description gives a repeatable voice.
- **Veilforge Voice 2 - Lines in a locked voice:** reference wav + its text → any new line in that voice; also saves a preset.
