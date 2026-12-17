# Rarity: who is what, how strong, and how often they come

Since 0.12.0 rarities, names and roles of the 16 fighters on hold follow Kasting's casting sheet. The owner chose this on 17 December 2026. Elements are still the old ones until he confirms the change.

## How strong each rarity is
`node test/rarity.mjs` puts every fighter in the same squad, against the same five armies, 80 fights at each enemy strength, and finds how strong the enemies can get before the squad wins only half. The average SSR is 100. A fighter marked * is on hold.

| Rarity | Band to aim for | Average | Everyone |
|---|---|---|---|
| R | 75 to 87 | 83.6 | Toma 87, Tsubame 85, Aoi 84, Koume* 82, Hinata 79 |
| SR | 84 to 96 | 91.8 | Seiran 99, Raika* 97, Tetsu 95, Himari 95, Amane* 95, Kotone 93, Sora 93, Kozue* 93, Momiji* 93, Yoru 92, Fuyuka 90, Tamao* 90, Kairi 89, Suzume 89, Inaho* 89, Otoha* 89, Akari 87, Shizuku 85 |
| SSR | 94 to 107 | 100.0 | Miya* 112, Hotaru 106, Wakaba* 106, Kaien 106, Shiden 104, Beniko 102, Hiiro* 102, Kohaku 100, Emiri 100, Mio 97, Saeka* 97, Rin* 97, Urara* 97, Mizuki 95, Jin 95, Mao 93, Garan 90 |
| UR | 110 to 126 | 116.0 | Homura 120, Seraphine 120, Vorr 118, Shirase 118, Kuroha 118, Tsubaki* 114, Renka 110, Ruri* 110 |
| LR | 138 to 156 | 154.6 | Nyxara 155 |

The score is for a whole squad with that one fighter in it, so the gaps look smaller than the fighters feel on their own. Robots tap well 60% of the time.

### What the first run showed
- Seiran, an SR, scored 174 and beat the LR. Kohaku (SSR) scored 162. Renka, a UR, scored 85, below most SRs.
- Poison was the cause of the first two: it took a share of full health with no limit. It is now capped by the attacker's strength.
- Silence that always worked, and heals over 18% on SRs, caused most of the rest.
- Duelists were weakest everywhere, so the role gained 20% on attacks at one enemy.

### Rules for a new fighter
1. Give them the number of skills and passives in `TIER`.
2. Run `node test/rarity.mjs`. Outside the band by a lot: change the kit. By a little: `node test/tune.mjs 3` moves health and attack, never more than 12%.
3. SR and R must stay useful. An all SR and R squad at the advised level wins at least 97% of story fights, and stops at the tower's floor 30, 40 and 50 guardians until it is stronger.

## How often they come
20,000 simulated players for each banner, pulling until they got the banner's fighter.

| Banner | R | SR | SSR | UR | LR | Average pulls | Half have it by | 9 in 10 by | Never more than |
|---|---|---|---|---|---|---|---|---|---|
| LR banner | 52.4% | 40.1% | 6.1% | none | 1.4% | 70 | 69 | 120 | 120 |
| UR banner | 52.5% | 40.2% | 5.1% | 2.2% | none | 46 | 35 | 117 | 120 |
| Standard, any UR | 52.6% | 40.2% | 6.2% | 1.0% | none | 98 | 70 | 228 | no limit on UR |

The shares include pity, so they are higher than the base odds on the banner's page. Only URs and LRs lead a limited banner. Dawn, Cantor, Thicket and Beyond were removed for that reason: their fighters are SR or SSR now and will join the standard pool.

## Weak points
- Nyxara is the only LR, so the LR band rests on one fighter. Gekka Sanguina is planned.
- A standard player can go 400 pulls without a UR. Consider a UR guarantee there.
- Five Rs is few for half of all pulls, so duplicates come fast. More R fighters would help most.
