# Naming rules per zone and world

Raf's direction: names are **Japanese by default** (kanji + meaning). Beastfolk and characters from other zones or worlds can use a **Japanese given name + Latin/Spanish epithet** (Raf's favourite example: "Haruma Infernum"). Each zone keeps one consistent style.

## Zones and worlds (worked out from the repo)
Sources: `src/game/data.ts` (stage chapters Ash Academy, Moonwell, Eclipse Festival, The Unsealed; Nyxara's dead moon; Homura's burned Ember Throne; Vorr's storm-eaten city), the five grunt factions in `art/character-designs/grunts/`, and the new story bible `docs/story/bible.md` §4.1 and `docs/story/outline.md` (regions: Tomoshibi with Ash Academy, the Moonwell and Raikō, the Drowned Reach, Shirofuyu and the Rime Throne, Cinderhold and the Ashen Crown, the Thornwild, Stormgate and the Onikage Host, and the violet citadel built from Nyxara's dead moon). These are **casting zones**; if the story renames a region, keep the naming style and just rename the zone.

| Story-bible place | Casting zone |
|---|---|
| Tomoshibi (the free city, formerly called Vesper), Ash Academy, Moonwell, Raikō | Veil Heartland (Raikō natives may take Onikage-style names) |
| Stormgate, Onikage Host | Onikage Isles |
| Cinderhold, Ashen Crown, Ashen Legion; Homura's Ember Throne | Ember Throne |
| Nyxara's dead moon, the violet moon citadel, Voidsworn | Dead Moon and the Void |
| Thornwild | Thornwild |
| Shirofuyu, Rime Throne, Rimeguard; Drowned Reach (sea crews use Heartland names) | Rimeguard North |
| Summoned people from Earth (e.g. the protagonist) | Earthborn |

| Zone / world | What it is | Name style | Pattern | Example |
|---|---|---|---|---|
| **Veil Heartland** (Ash Academy, Moonwell, Lantern Market, the gate cities) | The home realm where the Binders live | Japanese given + Japanese family name, everyday kanji | Given Family | Amane Kiyomiya 天音 清宮 |
| **Onikage Isles** | Black-lacquer-and-gold samurai and oni islands (the Onikage Host's home) | Classical Japanese: older-sounding given names + clan names with oni, shadow or ink imagery | Given Clan | Yaeko Kitō 八重子 鬼頭 |
| **Ember Throne** (the burned kingdom, dragon blood) | Fire royalty, court mages and executioners | Japanese given + **Latin** epithet of fire, ash, chains or crowns, ending in -um/-a/-is | Given Epithet | Homura Infernum 焔 + *infernum*; Hiiro Favilla 緋色 + *favilla* |
| **Dead Moon and the Void** (Nyxara's moon, the Voidsworn, dream and night beings) | Beings from beyond the rift | Japanese given + **Latin** epithet of night, stars, blood or dreams | Given Epithet | Ruri Caelestis 瑠璃 + *caelestis* |
| **Thornwild** (forests; beastfolk and wood elves) | Cat, dog, wolf, tiger, ram beastfolk, wood elves, amazons | Japanese given + one **Spanish** noun (nature, beast, weapon or virtue) | Given Noun | Tamao Zarpa 珠緒 + *zarpa* |
| **Rimeguard North** (frozen north; ice elves, northern wolves) | The Rimeguard's lands | Japanese given + **"de" + Spanish** winter or beast noun (a noble-house form) | Given de Noun | Hisame de Invierno 氷雨 + *de invierno* |
| **Earthborn** (people summoned from our world) | Isekai'd humans | Modern everyday Japanese name, **family name first**, as shown on their status screen | Family Given | Tachikawa Mineko 立川 峰子 |

## Rules
1. The Japanese part always comes with kanji and a meaning. The second part always comes with its language (Latin or Spanish) and meaning.
2. Describe the mixed style only as "Japanese given name + Latin/Spanish epithet". Never use another franchise's terms for it.
3. **No franchise names, terms or likenesses.** No character names, signature terms, trademarks or likenesses from any other anime, manga, game or franchise, and no real people's names. Borrow only the general naming pattern.
4. **Originality check**: before a name is used, run a web search for the full name plus "character". It passes when no well-known character, franchise term, trademark or real person has that full name. A common Japanese given name on its own is fine (Mizuki, Rin), but the full name must be unique, and a concept should not share a given name with a famous character of the same type (for example, no oni girl called Ayame). Record the result in the roster tracker.
5. **No duplicates or near-duplicates** in the roster: no shared given names, and no shared or rhyming family names (the Kuro/Kuren/Kurogane and Ao/Aoi/Aoba clusters are flagged in review.md).
6. Avoid Spanish words with rude slang meanings (for example *zorra*), and avoid real Spanish place or brand names as epithets.
7. **Legacy names** already live in `data.ts` (Nyxara Mikazuki, Seraphine Shion, Vorr) are kept as exceptions. Changes to them are proposals for Claude (see review.md).

## Names rejected by the originality check (do not reuse)
| Rejected | Why | Used instead |
|---|---|---|
| Reika Sakuraba | Real adult-video performer's name | Urara Shirobara |
| Shuri (fire mage) | Shuri, a famous Marvel character | Hiiro Favilla |
| Kaede Hayase | Existing AI-chat character and a real person | Kozue Hayase |
| Kozue Hayase | Shares the family name of the story protagonist, Itsuki Hayase (story bible) | Kozue Shiokaze 梢 潮風 (treetop + tide wind); checked 17 Dec, no full-name match |
| Aoi Ren (existing, aoi) | Exact full name of the main heroine of the visual novel Akiba Girls | Proposal: Aoi Hibiki 葵 響 (hollyhock + echo); checked 17 Dec, no exact match |
| Tsubaki Catena | "Catena" is the lead of an adult visual novel | Tsubaki Catenata |
| Shizuka Tsukimori | Close to Shizuku Tsukimori (Aimane), and Shizuka/Shizuku near-duplicates Shizuku Rei | Kiyora Mochizuki |
| Hibana (gunner) | Hibana is a well-known Fire Force character | Hazuki Tamaru |
| Hoshizaki (family name) | Hoshizaki-san (Sasaki and Peeps) | Tamaru |
| Sara Ceiba | Real person | Mayumi Ceiba |
| Yugiri (dark elf) | Strinova character | Mayumi Ceiba |
| Ayame (oni princess) | Nakiri Ayame is a famous oni VTuber, a likeness risk | Yaeko Kitō |
| Nuibari (family name) | A named sword in Naruto | Hōsen |
| Renka Shinku | Shinku, lead of Rozen Maiden | Renka Sekiyō |
| Wataru Hariya | Real researcher | Wataru Hōsen |
| Menka (healer) | Real TV actress's name | Watako Lana |
