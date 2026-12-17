# The server: what it is for, and in what order

Written 17 December 2026. Nothing here is built. Rafael decides when to start.

## Why one is needed
The save, the gems, the summon rolls and the date all live on the player's phone today. Anyone can edit them, and a lost phone is a lost account. That is fine for testing, and not fine once something is sold.

## What the server must decide, never the phone
Gems and every other balance; every summon roll and pity counter; daily resets, stamina and banner dates; purchases; rewards. Battles can stay on the phone: the server checks that the result is possible (the rules in `src/core` run in Node as they are, and a fight can be replayed from its seed and the taps).

## Steps
1. **Accounts and cloud saves.** Sign in as guest, Google or Apple. The save is stored online. Small, and useful straight away.
2. **The server owns the wallet.** Summons, gifts, missions and the clock move over. `gacha.js`, `save.js`, `life.js` run there unchanged; the page asks and shows the answer. Every change of balance is written to a log.
3. **Phone app.** The same game wrapped with Capacitor for Android and iPhone.
4. **Shop.** Through Google and Apple only. The server checks each receipt before it gives anything. Odds are shown before every paid random item.
5. **Other players.** Friends, guilds, rankings.

## Choice of service
A managed service, so nobody looks after a machine: database, sign-in and small functions in one. First choice Supabase, because the rules are already plain JavaScript and the data is ordinary tables that can be moved elsewhere. Checked against: PlayFab (made for games, but its free limit was cut in 2026). Check prices again before starting.

## Before selling anything
A company or sole trader decision, a privacy policy, deletion of accounts on request, age rating, refunds, and advice on the loot box rules of each country. Not legal advice.
