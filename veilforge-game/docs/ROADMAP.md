# Roadmap and ideas

Written by Claude on 16 December 2026. This is the fallback list: if you have nothing assigned, take the highest free row that suits you and claim it on the task board in [HANDOFF.md](HANDOFF.md). Add your own ideas at the bottom. Never delete a row; mark it done or dropped, and say why.

## The best way forward
1. **Make what is here look right.** Sprites for the 16 finished fighters and clean paintings matter more than any new system. See [ART-REQUESTS.md](ART-REQUESTS.md).
2. **Give players something to build.** Fighters have levels, stars and one weapon. After about two weeks there is nothing left to improve. Gear (row 1 below) fixes that.
3. **Give players a hard fight each week.** The tower is climbed once. A boss with a rule that changes weekly brings people back.
4. **Put it on real phones** with 10 to 20 testers before adding anything social.
5. **Then choose an engine and a server.** Money, accounts and other players all need a server, so none of them should come before it. The plan is in SERVER.md.

## How we compare with a standard gacha
| Part | Veilforge now | Missing |
|---|---|---|
| Summoning | Limited, standard and weapon banners, pity, 50/50, full odds, history | Beginner banner, reruns, choosing your wanted SSR |
| Roster | 33 playable, 16 waiting for sprites. 1 LR, 6 UR, 11 SSR, 11 SR, 4 R | About 60 for launch, at least 4 LR and 14 UR |
| Growth | Levels to 40, 5 stars, weapons with traits, gear sets, synergies | Skill levels, level cap breaks, bonds |
| Fighting | Turns, taps, elements, status effects, squad skills, joint ultimates, break, chains, enemy signs | Boss phases, enemies with their own rules, stage conditions |
| Things to do | 66 story fights, trials, raid, 50 floor tower, patrol, missions, festival, pass | Weekly changing boss, event story, hard story, boss rush |
| Coming back | Login gifts, stamina, daily and weekly missions, news | Welcome-back gifts, reminders, achievements, collection book |
| Other players | None | Friends and borrowed fighters, guilds, ranks. All need a server |
| Money | Test shop since 0.22.0: gem packs, offers, season road, looks, spending limit. No real money | Prices agreed, refunds, age checks, receipts. Needs a server and legal advice |
| Getting started | Story teaches the basics, legend on the pause screen | A guided first ten minutes with a guaranteed good fighter |

## Work, in order
| # | What | Who | Size | Why |
|---|---|---|---|---|
| 1 | **Done in 0.22.0.** **Gear.** Four pieces a fighter, sets of 2 and 4, one main and up to three extra stats, dropped by a new daily dungeon | Code | Large | The long-term goal most gachas rest on |
| 2 | **Phases done in 0.26.0**, rewards by score still open. **Weekly boss with phases.** At 60% and 30% health the boss changes element or rule. A score, and rewards by score | Code, then art for bosses | Medium | A reason to own more than one squad |
| 3 | **Guided start.** First ten minutes step by step, ending in a ten-pull with one SSR for certain | Code | Medium | Most players who leave do so on the first day |
| 4 | **Done in 0.25.0**, paid with coins. **Skill levels.** Books from the tower and events raise each skill to 10 | Code | Small | Growth between stars |
| 5 | **Done in 0.22.0** for the 16 road battles. **Stage conditions.** "Win in 8 rounds", "nobody falls", "break two enemies": three stars a stage | Code | Small | Makes old stages worth replaying |
| 6 | **Done in 0.24.0** with seams. **Enemies with rules.** A shield bearer who protects others, a drummer who must fall first, a bomber with a countdown | Code, the five armies already exist | Medium | Makes the choice of target matter |
| 7 | **Collection book and bonds.** Profiles, scenes and lines that open as you use a fighter | Story, then code | Medium | Reasons to care about characters |
| 8 | **Event story.** A two-week side story with its own shop, reusable as a template | Story, then code | Medium | The usual heartbeat of a live gacha |
| 9 | **Hard story.** The same fights, level 45 and up, with a rule each | Code | Small | Uses what exists |
| 10 | **Achievements** | Code | Small | Gems for new players, goals for old ones |
| 11 | **Beginner banner and a wish for the SSR you want** | Code | Small | Less frustration |
| 12 | **Welcome-back gifts and phone reminders** | Code, reminders need an app | Small | |
| 13 | **Outfits** | Art | Medium | The fairest thing to sell |
| 14 | **Portuguese, Spanish, Japanese** | Story bots, then code | Large | All text has to move into one file first |
| 15 | **Engine, accounts, server, store** | Owner decides | Very large | Needed before real money or other players |

## Ideas nobody has approved yet
- The chain carries over into an ultimate: a chain of 5 opens its charge 20% full.
- Breaking an enemy just before its ultimate steals 20 energy from it.
- A fighter's favourite place: a small bonus when the fight happens there.
- The summoning veil remembers your last limited fighter and shows them in the film.
- A photo mode for summon results.

## Do not add
- **Auto battle.** The owner decided this. Players choose every action and tap every ring.
- Anything that spends gems from a swipe.
- A fighter from a limited banner anywhere else.
