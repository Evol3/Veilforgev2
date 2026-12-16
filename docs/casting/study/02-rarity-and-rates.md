# Rarity signalling, rates and pity

## Rates and pity
| Game | Top rarity rate | Featured | Pity / spark | Source |
|---|---|---|---|---|
| Honkai Star Rail / Genshin | 5★ 0.6% base | 50/50 on the first 5★, guaranteed featured on the next | Hard pity 90, so 180 worst case. Pity carries across limited banners. | [HoYoverse help centre](https://support.hoyoverse.com/hc/en-us/articles/50913710696217-How-does-the-pity-system-work-for-different-banners-and-reruns) |
| Fate/Grand Order | SSR 1% | Featured 0.8% | 330-pull guarantee, per banner, no carry-over | [FGO wiki: Summoning](https://fategrandorder.fandom.com/wiki/Summoning) |
| Blue Archive | 3★ 3% | Pickup 0.7% | Spark (exchange) at 200 pulls *(general knowledge)* | |
| NIKKE | SSR 4% | Pickup 2% | Mileage exchange at 200 pulls *(general knowledge)* | |
| Arknights | 6★ 2% | 50% of 6★ on the banner | +2% per pull after 50 without a 6★; 300-pull spark on limited banners *(general knowledge)* | |
| Granblue Fantasy | SSR 3% (6% during Flash/Legend Fest) | | 300-draw spark *(general knowledge)* | |

Veilforge already has an Eclipse festival banner with pity that carries over from Moonhunt to Dragonheat, and a Standard Veil with its own pity (see `src/game/data.ts` BANNERS). That matches the HSR/Genshin model.

## What the rates mean for casting
- The top rarity is rare and chased, so it gets the **strongest visual and story appeal**. When a player fails a 50/50 they should still be happy with the standard SSR+ they got ("spook" quality matters).
- Limited units carry the marketing. Give the most striking and most fanservice-heavy designs to limited and seasonal slots. Give the standard pool solid, likeable designs so it never feels like a punishment.
- Low rarities are your first party. They need charm and clear jobs (tank, healer), and they are good candidates for later seasonal alts (Azur Lane and Granblue both give popular low-rarity characters premium skins and versions).

## Rarity signalling (how you can tell the rarity by looking)
- **Outfit complexity**: R wears practical gear. SR adds one flourish (cape, glow). SSR gets layered costume, a signature weapon and gold trim. SSR+/LR gets a unique silhouette element (wings, halo, crown, floating weapons). *(general knowledge, consistent with Arknights notes above)*
- **Effects and animation budget**: Spark/R gets 2-frame idle and a simple slash. Blaze/SR adds a weapon trail. Nova/SSR gets particles in idle and a skill flash. Eclipse/SSR+ gets an aura, a unique hit effect and a cinematic ult (we already have ult cinematics). LR adds a summon entrance and a screen tint.
- **Card art**: dramatic lighting, an atmospheric background and a signature pose scale with rarity. That is already the style in `art/character-designs/style-reference/`.

## Veilforge rarity ladder (used in the casting docs)
| Casting tier | In-game rarity (`data.ts`) | Older design docs |
|---|---|---|
| R | spark | R |
| SR | blaze | SR |
| SSR | nova | SSR |
| SSR+ | eclipse | UR |
| LR | eclipse, festival-limited headliner | LR |
