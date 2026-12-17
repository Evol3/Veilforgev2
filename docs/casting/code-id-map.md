# Code id map: veilforge-game ids to casting numbers, names and folders

From Kasting, 17 Dec 2026. Maps every fighter id in the live game (`veilforge-game/src/core/data.js`, `ALL`; `veilforge-game/src/core/extra.js` is empty and `veilforge-game/cast/cast.csv` has only a header) to the casting number, the casting name with kanji, and the art folder. Casting does not edit `veilforge-game/`.

Rules used:
- **Ids never change** (HANDOFF: "Never rename an id; change only the display name"). Folders are never renamed either (START-HERE rule 1).
- **Names:** Kasting's names in `docs/casting/` win. The placeholder names in the code (for example `asahi` "Asahi Kinugasa") get changed to the casting names when each fighter comes in.
- **Rarity scales:** the code uses R, SR, SSR, UR, LR. The tracker uses R, SR, SSR, SSR+, LR. **UR in the code = SSR+ in the tracker**, so that is treated as a match.
- **Element names:** code fire = flame, water = tide, grass = bloom; storm and void are the same.
- Where rarity or element still differs, the row says **Raf decides**.
- The 16 fighters marked "on hold" are in `HOLD` in data.js: finished in the code but switched off until they have battle sprites.

## Fighters in the live game (49 ids)
Folder paths are under `art/character-designs/`.

| Code id | Name in code | Casting no. | Casting name | Kanji / meaning | Code rarity / element | Tracker rarity / element | Folder | Rarity / element check |
|---|---|---|---|---|---|---|---|---|
| `nyxara` | Nyxara Mikazuki | nyxara | Nyxara Mikazuki | 三日月 (family) | LR / void | LR / void | `cast-revamp/nyxara/` | match |
| `kael` | Homura Infernum | kael | Homura Infernum | 焔 + Latin infernum | UR / fire | SSR+ / flame | `cast-revamp/kael/` | match |
| `seraphine` | Seraphine Shion | seraphine | Seraphine Shion | 紫苑 (family) | UR / grass | SSR+ / bloom | `cast-revamp/seraphine/` | match |
| `vorr` | Vorr | vorr | Vorr | (none, the Unnamed) | UR / storm | SSR+ / storm | `cast-revamp/vorr/` | match |
| `mira` | Mizuki | mira | Mizuki | 水月 | SSR / water | SSR / tide | `cast-revamp/mira/` | match |
| `rook` | Shiden | rook | Shiden | 紫電 | SSR / storm | SSR / storm | `cast-revamp/rook/` | match |
| `lunette` | Kohaku | lunette | Kohaku | 琥珀 | SSR / grass | SSR / bloom | `cast-revamp/lunette/` | match |
| `jin` | Jin Kurogane | jin | Jin Kurogane | 仁 鉄 | SSR / fire | SSR / flame | `cast-revamp/jin/` | match |
| `halden` | Garan | halden | Garan | 伽藍 | SSR / grass | SSR / bloom | `cast-revamp/halden/` | match |
| `brine` | Kairi | brine | Kairi | 海里 | SR / water | SR / tide | `cast-revamp/brine/` | match |
| `ylva` | Fuyuka | ylva | Fuyuka | 冬華 | SR / water | SR / tide | `cast-revamp/ylva/` | match |
| `ivyne` | Seiran | ivyne | Seiran | 青嵐 | SR / void | SR / void | `cast-revamp/ivyne/` | match |
| `puck` | Tetsu | puck | Tetsu | 鉄 | SR / fire | SR / flame | `cast-revamp/puck/` | match |
| `wynn` | Akari | wynn | Akari | 灯 | SR / grass | SR / bloom | `cast-revamp/wynn/` | match |
| `aoi` | Aoi Ren | aoi | Aoi Ren | 葵 蓮 | R / fire | R / flame | `cast-revamp/aoi/` | match |
| `pell` | Tsubame | pell | Tsubame | 燕 | R / storm | R / storm | `cast-revamp/pell/` | match |
| `toma` | Toma Arata | toma | Toma Arata | 斗真 新 | R / storm | R / storm | `cast-revamp/toma/` | match |
| `shirase` | Shirase Kuren | W04 | Shirase Kuren | 白瀬 紅蓮 | UR / fire | SSR+ / void | `cast-revamp/shirase-kuren/` | **Raf decides**: element fire vs void |
| `renka` | Renka Kuro | W11 | Renka Kuro | 恋華 黒 | UR / void | SSR+ / flame | `cast-revamp/renka-kuro/` | **Raf decides**: element void vs flame |
| `emiri` | Emiri Hisui | W03 | Emiri Hisui | 恵美里 翡翠 | SSR / grass | SSR / bloom | `cast-revamp/emiri-hisui/` | match |
| `mao` | Mao Enka | W05 | Mao Enka | 真央 炎華 | SSR / void | SSR / void | `cast-revamp/mao-enka/` | match |
| `hotaru` | Hotaru Ame | W10 | Hotaru Ame | 蛍 雨 | SSR / storm | SSR / flame | `cast-revamp/hotaru-ame/` | **Raf decides**: element storm vs flame |
| `mio` | Mio Aoba | W13 | Mio Aoba | 澪 青葉 | SSR / water | SSR / bloom | `cast-revamp/mio-aoba/` | **Raf decides**: element water vs bloom |
| `beniko` | Beniko Ran | W14 | Beniko Ran | 紅子 蘭 | SSR / fire | SSR / flame | `cast-revamp/beniko-ran/` | match |
| `suzume` | Suzume Kogane | W01 | Suzume Kogane | 雀 黄金 | SR / fire | SR / storm | `cast-revamp/suzume-kogane/` | **Raf decides**: element fire vs storm |
| `kotone` | Kotone Kin | W06 | Kotone Kin | 琴音 金 | SR / storm | SR / flame | `cast-revamp/kotone-kin/` | **Raf decides**: element storm vs flame |
| `yoru` | Yoru Shiro | W07 | Yoru Shiro | 夜 白 | SR / void | SR / storm | `cast-revamp/yoru-shiro/` | **Raf decides**: element void vs storm |
| `himari` | Himari Rosa | W08 | Himari Rosa | 陽葵 + Spanish/Latin rosa | SR / grass | SR / bloom | `cast-revamp/himari-rosa/` | match |
| `shizuku` | Shizuku Rei | W09 | Shizuku Rei | 雫 零 | SR / water | SR / tide | `cast-revamp/shizuku-rei/` | match |
| `sora` | Sora Ao | W15 | Sora Ao | 空 青 | SR / storm | SR / storm | `cast-revamp/sora-ao/` | match |
| `hinata` | Hinata Ori | W02 | Hinata Ori | 日向 織 | R / grass | R / bloom | `cast-revamp/hinata-ori/` | match |
| `asahi` | Asahi Kinugasa (on hold, no battle sprite) | V03 | Amane Kiyomiya | 天音 清宮 | LR / storm | SR / bloom | `concepts/v03-amane-kiyomiya/` (concept only) | **Raf decides**: rarity LR vs SR; element storm vs bloom |
| `yomi` | Yomi Kurayami (on hold, no battle sprite) | V04 | Miya Veneficia | 魅夜 + Latin veneficia | LR / void | SSR / void | `concepts/v04-miya-veneficia/` (concept only) | **Raf decides**: rarity LR vs SSR |
| `kagari` | Kagari Enjo (on hold, no battle sprite) | V02 | Hiiro Favilla | 緋色 + Latin favilla | UR / fire | SSR / flame | `variety-sprites/hiiro-favilla/` | **Raf decides**: rarity UR vs SSR |
| `reika` | Reika Shimogami (on hold, no battle sprite) | V01 | Ruri Caelestis | 瑠璃 + Latin caelestis | UR / water | SSR+ / tide | `variety-sprites/ruri-caelestis/` | match |
| `iori` | Iori Fukamori (on hold, no battle sprite) | V13 | Wakaba Espina | 若葉 + Spanish espina | UR / grass | SSR / bloom | `variety-sprites/wakaba-espina/` | **Raf decides**: rarity UR vs SSR |
| `akemi` | Akemi Tsuruga (on hold, no battle sprite) | V06 | Tsubaki Catenata | 椿 + Latin catenata | UR / fire | SSR+ / void | `variety-sprites/tsubaki-catenata/` | **Raf decides**: element fire vs void |
| `ginka` | Ginka Oogami (on hold, no battle sprite) | V15 | Saeka de Colmillo | 冴華 + Spanish de colmillo | UR / storm | SSR / tide | `variety-sprites/saeka-de-colmillo/` | **Raf decides**: rarity UR vs SSR; element storm vs tide |
| `tsurara` | Tsurara Yukimi (on hold, no battle sprite) | V14 | Raika de Ventisca | 雷華 + Spanish de ventisca | SSR / water | SR / storm | `variety-sprites/raika-de-ventisca/` | **Raf decides**: rarity SSR vs SR; element water vs storm |
| `suzuha` | Suzuha Yonaka (on hold, no battle sprite) | V10 | Rin Campana | 鈴 + Spanish campana | SSR / water | SSR / storm | `variety-sprites/rin-campana/` | **Raf decides**: element water vs storm |
| `mikan` | Mikan Nekozuka (on hold, no battle sprite) | V09 | Tamao Zarpa | 珠緒 + Spanish zarpa | SSR / storm | SR / flame | `variety-sprites/tamao-zarpa/` | **Raf decides**: rarity SSR vs SR; element storm vs flame |
| `kohana` | Kohana Inukai (on hold, no battle sprite) | V11 | Koume Lealtad | 小梅 + Spanish lealtad | SSR / grass | R / bloom | `concepts/v11-koume-lealtad/` (concept only) | **Raf decides**: rarity SSR vs R |
| `mugi` | Mugi Komahara (on hold, no battle sprite) | V12 | Inaho Dorada | 稲穂 + Spanish dorada | SSR / fire | SR / flame | `variety-sprites/inaho-dorada/` | **Raf decides**: rarity SSR vs SR |
| `rin` | Rin Hagane (on hold, no battle sprite) | V05 | Otoha Sagiri | 音羽 狭霧 | SSR / void | SR / void | `concepts/v05-otoha-sagiri/` (concept only) | **Raf decides**: rarity SSR vs SR |
| `toki` | Toki Aosagi (on hold, no battle sprite) | V07 | Kozue Shiokaze | 梢 潮風 | SSR / water | SR / storm | `concepts/v07-kozue-shiokaze/` (concept only) | **Raf decides**: rarity SSR vs SR; element water vs storm |
| `sayo` | Sayo Kasugai (on hold, no battle sprite) | V08 | Urara Shirobara | 麗 白薔薇 | SSR / void | SSR / tide | `concepts/v08-urara-shirobara/` (concept only) | **Raf decides**: element void vs tide |
| `kaede` | Kaede Oogami (on hold, no battle sprite) | V16 | Momiji Aullido | 紅葉 + Spanish aullido | SSR / fire | SR / bloom | `concepts/v16-momiji-aullido/` (concept only) | **Raf decides**: rarity SSR vs SR; element fire vs bloom |
| `dren` | Kaien | dren | Kaien | 海燕 | SSR / water | SSR / tide | `cast-revamp/dren/` | match |
| `sable` | Kuroha | sable | Kuroha | 黒羽 | UR / void | SSR+ / void | `cast-revamp/sable/` | match |

## Casting characters with no code id yet
| Code id | Name in code | Casting no. | Casting name | Kanji / meaning | Code rarity / element | Tracker rarity / element | Folder | Check |
|---|---|---|---|---|---|---|---|---|
| (none) | not in game | W12 | Sumire Hai | 菫 灰 | — | R / tide | `cast-revamp/sumire-hai/` | — |
| (none) | not in game | W16 | Gin Nekomata | 銀 猫又 | — | SR / void | `cast-revamp/gin-nekomata/` | — |
| (none yet) | not in game | N01 | Yaeko Kitō | 八重子 鬼頭 | — | SSR+ / flame | `concepts/n01-yaeko-kito/` | — |
| (none yet) | not in game | N02 | Ageha Sumizome | 揚羽 墨染 | — | SR / void | `concepts/n02-ageha-sumizome/` | — |
| (none yet) | not in game | N03 | Ryōka Draconia | 燎華 + Latin draconia | — | SSR+ / flame | `concepts/n03-ryoka-draconia/` | — |
| (none yet) | not in game | N04 | Gekka Sanguina | 月華 + Latin sanguina | — | LR / void | `concepts/n04-gekka-sanguina/` | — |
| (none yet) | not in game | N05 | Sachi Usami | 幸 宇佐美 | — | SSR / storm | `concepts/n05-sachi-usami/` | — |
| (none yet) | not in game | N06 | Kiyora Mochizuki | 清良 望月 | — | SSR / bloom | `concepts/n06-kiyora-mochizuki/` | — |
| (none yet) | not in game | N07 | Tachikawa Mineko | 立川 峰子 | — | SSR / storm | `concepts/n07-tachikawa-mineko/` | — |
| (none yet) | not in game | N08 | Hazuki Tamaru | 葉月 玉丸 | — | SR / tide | `concepts/n08-hazuki-tamaru/` | — |
| (none yet) | not in game | N09 | Chikage Hacha | 千景 + Spanish hacha | — | SSR / flame | `concepts/n09-chikage-hacha/` | — |
| (none yet) | not in game | N10 | Hisame de Invierno | 氷雨 + Spanish de invierno | — | SSR+ / tide | `concepts/n10-hisame-de-invierno/` | — |
| (none yet) | not in game | N11 | Neiro Utashiro | 音色 歌城 | — | SSR / tide | `concepts/n11-neiro-utashiro/` | — |
| (none yet) | not in game | N12 | Akira Desertrix | 晶 + Latin desertrix | — | SSR / void | `concepts/n12-akira-desertrix/` | — |
| (none yet) | not in game | N13 | Tsumugi Haguruma | 紬 歯車 | — | SR / storm | `concepts/n13-tsumugi-haguruma/` | — |
| (none yet) | not in game | N14 | Madoromi Somnia | 微睡 + Latin somnia | — | SSR / void | `concepts/n14-madoromi-somnia/` | — |
| (none yet) | not in game | N15 | Torako Garra | 寅子 + Spanish garra | — | SR / storm | `concepts/n15-torako-garra/` | — |
| (none yet) | not in game | N16 | Watako Lana | 綿子 + Spanish lana | — | SR / bloom | `concepts/n16-watako-lana/` | — |
| (none yet) | not in game | N17 | Mayumi Ceiba | 檀 + Spanish ceiba | — | SSR+ / bloom | `concepts/n17-mayumi-ceiba/` | — |
| (none yet) | not in game | S01 | Itsuki Hayase (default; renamable) | 樹 早瀬 (tree + swift current; kanji proposed) | — | story-only / — | `concepts/s01-itsuki-hayase/` | — |
| (none yet) | not in game | S02 | Headmaster Gensai Amakura | not given in bible | — | story-only / — | `concepts/s02-gensai-amakura/` | — |
| (none yet) | not in game | S03 | Lord Shirobara | 白薔薇 (white rose) | — | story-only / — | `concepts/s03-lord-shirobara/` | — |

Sumire Hai (W12) and Gin Nekomata (W16) have revamp sprites but no id in the live game data. ART-REQUESTS section 1 also asks for both sheets to be redone (both came out as Nyxara).

## Rarity and element mismatches (Raf decides)
Rarity (code vs tracker):
- `asahi` Amane Kiyomiya (V03): LR vs SR
- `yomi` Miya Veneficia (V04): LR vs SSR
- `kagari` Hiiro Favilla (V02): UR vs SSR
- `iori` Wakaba Espina (V13): UR vs SSR
- `ginka` Saeka de Colmillo (V15): UR vs SSR
- `tsurara` Raika de Ventisca (V14): SSR vs SR
- `mikan` Tamao Zarpa (V09): SSR vs SR
- `kohana` Koume Lealtad (V11): SSR vs R
- `mugi` Inaho Dorada (V12): SSR vs SR
- `rin` Otoha Sagiri (V05): SSR vs SR
- `toki` Kozue Shiokaze (V07): SSR vs SR
- `kaede` Momiji Aullido (V16): SSR vs SR

Element (code vs tracker):
- `shirase` Shirase Kuren (W04): fire vs void
- `renka` Renka Kuro (W11): void vs flame
- `hotaru` Hotaru Ame (W10): storm vs flame
- `mio` Mio Aoba (W13): water vs bloom
- `suzume` Suzume Kogane (W01): fire vs storm
- `kotone` Kotone Kin (W06): storm vs flame
- `yoru` Yoru Shiro (W07): void vs storm
- `asahi` Amane Kiyomiya (V03): storm vs bloom
- `akemi` Tsubaki Catenata (V06): fire vs void
- `ginka` Saeka de Colmillo (V15): storm vs tide
- `tsurara` Raika de Ventisca (V14): water vs storm
- `suzuha` Rin Campana (V10): water vs storm
- `mikan` Tamao Zarpa (V09): storm vs flame
- `toki` Kozue Shiokaze (V07): water vs storm
- `sayo` Urara Shirobara (V08): void vs tide
- `kaede` Momiji Aullido (V16): fire vs bloom

Name differences: every one of the 16 held variety/mage fighters (`asahi` … `kaede`) has a placeholder name in the code that differs from the casting name. The casting name wins.

## Pending renames (proposals awaiting Raf)
None of these are applied. Ids and folders stay as they are.

| Code id / casting no. | Current name | Proposed name | Kanji / meaning | Why |
|---|---|---|---|---|
| `jin` | Jin Kurogane | **Jin Amaya** | 仁 雨夜: benevolence + rainy night | Exact full name is a Square Enix character |
| `dren` | Kaien | **Wataru Hōsen** | 渡 縫線: to cross over + seam line | Kaien is a well-known character from another anime franchise |
| `aoi` | Aoi Ren | **Aoi Hibiki** | 葵 響: hollyhock + echo | Exact full name of the heroine of the visual novel Akiba Girls |
| W16 (no code id) | Gin Nekomata | **Hagane Ceniza** | 鋼 steel + Spanish *ceniza*, ash | Gin is a well-known name from another anime franchise |
| `renka` / W11 | Renka Kuro | **Renka Sekiyō** | 恋華 赤陽: love flower + red sun | Kuro- name cluster |
| `sora` / W15 | Sora Ao | **Sora Ikazuchi** | 空 雷: sky + thunder | Ao- name cluster |
| `kael` | Homura Infernum | Raf's call: keep, or **Haruma Infernum** | 焔 flame; Haruma 陽真 "true sun" | Open question for Raf |
