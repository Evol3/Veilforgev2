// Skills, passives and status effects. Descriptions are built from the same numbers the rules use, so they can't disagree.
import {UNITS,NPCS,ARMIES,byId,RARITIES} from './data.js';
// good: helps its owner. Turns count down at the end of the owner's turn.
export const STATUS={
 burn:{n:'Burn',c:'#ff7a3a',t:'loses health each turn'},poison:{n:'Poison',c:'#9be04a',t:'loses health each turn, stacks 3 times'},
 stun:{n:'Stun',c:'#ffe14a',t:'misses a turn'},slow:{n:'Chill',c:'#8fdcff',t:'acts later, 30% slower'},
 weak:{n:'Weaken',c:'#b59aa8',t:'deals 25% less damage'},crack:{n:'Break',c:'#ff9d9d',t:'loses 40% defence'},mark:{n:'Mark',c:'#ff4d7a',t:'takes 20% more damage'},mute:{n:'Silence',c:'#c08bff',t:'can only strike'},
 power:{n:'Power',c:'#ffb02e',t:'deals 25% more damage',good:1},guard:{n:'Guard',c:'#6fb4ff',t:'takes 35% less damage',good:1},regen:{n:'Regen',c:'#5fe08a',t:'heals each turn',good:1},haste:{n:'Haste',c:'#9ffff0',t:'acts sooner, 30% faster',good:1}};
// What each rarity gets
export const TIER={R:{skills:1,passives:1,ult:'One enemy'},SR:{skills:1,passives:1,ult:'All enemies, with an effect'},SSR:{skills:2,passives:1,ult:'Full scene, stronger effects'},UR:{skills:2,passives:2,ult:'Long cutscene, ultimate effects'},LR:{skills:3,passives:2,awaken:true,ult:'The biggest cutscene in the game'}};
// on: one, all, rand (hits spread at random), none. m: share of attack per hit. fx: [status, turns, chance]. to self: [status, turns]. sq: for the whole squad
const mv=(n,o)=>({n,on:'one',hits:1,m:0,cd:3,...o});
export const KITS={
nyxara:{s:[mv('Crescent Step',{m:1.5,fx:[['mark',2,1]]}),mv('Veil Cross',{on:'all',m:.95,fx:[['crack',2,.6]],cd:4}),mv('Borrowed Moon',{on:'none',self:[['power',3],['haste',3]],shield:.25,cd:5})],
 p:[{n:'Moon Debt',on:'vs',st:'mark',up:.4},{n:'Never Sets',on:'last',hp:.3}],a:{n:'Full Moon',self:[['power',4],['regen',4]],en:60},u:{on:'all',m:3.3,pierce:.4,fx:[['mark',3,1],['stun',1,.35]]}},
kael:{s:[mv('Ember Fist',{m:1.65,fx:[['burn',3,1]]}),mv('Throne’s Decree',{on:'all',m:.85,fx:[['burn',2,.7]],cd:4})],p:[{n:'Scaled Hide',on:'hurt',back:['burn',2],chance:.5},{n:'Heir of Embers',on:'vs',st:'burn',up:.3}],u:{on:'all',m:2.7,fx:[['burn',3,1],['crack',2,1]]}},
seraphine:{s:[mv('Mending Margin',{on:'none',heal:.2,sq:[['regen',2]],cd:4}),mv('Unwritten Line',{m:1.5,fx:[['mute',2,1]]})],p:[{n:'First Page',on:'start',sq:[['regen',3]]},{n:'Final Draft',on:'save',hp:.3}],u:{on:'all',m:2.1,heal:.3,clean:1,fx:[['weak',2,1]]}},
vorr:{s:[mv('Anchor',{on:'none',sq:[['guard',2]],shield:.2,cd:4}),mv('Chain Drag',{m:1.5,fx:[['stun',1,.6]]})],p:[{n:'Nameless',on:'start',shield:.25},{n:'Storm Bearer',on:'hurt',en:10}],u:{on:'all',m:2.5,fx:[['stun',1,.6],['slow',2,1]]}},
mira:{s:[mv('Low Tide',{m:.95,hits:2}),mv('Undertow',{m:1.35,fx:[['weak',2,1]]})],p:[{n:'Riptide',on:'crit',up:.15}],u:{on:'rand',m:.85,hits:6}},
rook:{s:[mv('Deadeye',{m:1.6,pierce:.7}),mv('Spotter',{m:.9,fx:[['mark',3,1]],cd:4})],p:[{n:'Cold Barrel',on:'fresh',up:.4}],u:{on:'all',m:2.1,pierce:.6}},
lunette:{s:[mv('Ribbon Snare',{m:1.4,drain:.5}),mv('Foxfire',{on:'all',m:.65,fx:[['poison',3,1]],cd:4})],p:[{n:'Light Fingers',on:'start',self:[['haste',3]]}],u:{on:'all',m:1.9,drain:.3,fx:[['weak',2,1]],self:[['power',2]]}},
jin:{s:[mv('Twin Cut',{m:.95,hits:2}),mv('Rain Stance',{on:'none',self:[['power',2],['guard',2]],cd:4})],p:[{n:'Next',on:'kill',en:50}],u:{on:'one',m:4.6,pierce:.3}},
halden:{s:[mv('Mend',{on:'none',heal:.2,cd:3}),mv('Moss Skin',{on:'none',sqShield:.14,cd:4})],p:[{n:'Slow Prayer',on:'turn',low:.06}],u:{on:'all',m:1.8,sqShield:.2,fx:[['slow',2,1]]}},
brine:{s:[mv('Broadside',{on:'all',m:.95})],p:[{n:'Sea Legs',on:'hurt',en:6}],u:{on:'all',m:1.9,fx:[['weak',2,.8]]}},
ylva:{s:[mv('Frost Arrow',{m:1.5,pierce:.4,fx:[['slow',2,1]]})],p:[{n:'Winter Hunt',on:'vs',st:'slow',up:.25}],u:{on:'all',m:1.8,fx:[['slow',3,1]]}},
ivyne:{s:[mv('Green Measure',{on:'none',heal:.18,clean:1})],p:[{n:'Coated Glass',on:'hit',fx:['poison',2],chance:.35}],u:{on:'all',m:1.5,heal:.15,fx:[['poison',3,1]]}},
puck:{s:[mv('Steam Vent',{on:'all',m:.8,fx:[['burn',2,.5]]})],p:[{n:'Overpressure',on:'low',self:[['power',3]]}],u:{on:'all',m:1.9,fx:[['crack',2,1]]}},
wynn:{s:[mv('Mend the Gate',{on:'none',heal:.2})],p:[{n:'Lantern Watch',on:'start',sqShield:.08}],u:{on:'all',m:1.4,heal:.22,clean:1}},
dren:{s:[mv('Chain Pin',{m:1.3,fx:[['stun',1,.5]]}),mv('Split Current',{on:'all',m:.85,fx:[['slow',2,.8]],cd:4})],p:[{n:'No Step Back',on:'vs',st:'slow',up:.3}],u:{on:'all',m:2,fx:[['stun',1,.4],['crack',2,1]]}},
sable:{s:[mv('Drink the Sound',{m:1.5,drain:.3,fx:[['mute',2,1]]}),mv('Hush',{on:'all',m:.85,fx:[['weak',2,.8]],cd:4})],p:[{n:'Quiet Feeds Her',on:'leech',up:.15},{n:'No Warning',on:'fresh',up:.35}],u:{on:'all',m:2.7,fx:[['mute',2,1],['weak',2,1]]}},
shirase:{s:[mv('Petal Verdict',{m:1.7,fx:[['burn',2,1]]}),mv('Red Field',{on:'all',m:.9,fx:[['mark',2,.8]],cd:4})],p:[{n:'Blood Lotus',on:'vs',st:'burn',up:.35},{n:'Sentence Passed',on:'kill',en:45}],u:{on:'all',m:2.8,pierce:.35,fx:[['burn',3,1]]}},
renka:{s:[mv('Present Arms',{m:.85,hits:2,fx:[['crack',2,.6]]}),mv('Dress the Ranks',{on:'none',self:[['power',3]],sq:[['haste',2]],cd:4})],p:[{n:'Perfect Form',on:'crit',up:.18},{n:'Last to Leave',on:'last',hp:.3}],u:{on:'rand',m:.75,hits:9}},
emiri:{s:[mv('Jade Edge',{m:1.6,fx:[['crack',2,.7]]}),mv('Green Surge',{on:'all',m:.75,drain:.25,cd:4})],p:[{n:'Cut to the Root',on:'fresh',up:.3}],u:{on:'all',m:2.2,pierce:.3,fx:[['poison',3,1]]}},
mao:{s:[mv('Cheap Shot',{m:.7,hits:2,fx:[['mute',1,.6]]}),mv('Turn It Up',{on:'none',self:[['haste',3],['power',2]],cd:4})],p:[{n:'Encore',on:'kill',en:40}],u:{on:'rand',m:.8,hits:6,fx:[['mute',1,.5]]}},
hotaru:{s:[mv('Static Coat',{on:'none',shield:.18,self:[['power',2]],cd:4}),mv('Amber Swing',{on:'all',m:.85,fx:[['stun',1,.25]]})],p:[{n:'Glows When Angry',on:'hurt',en:9}],u:{on:'all',m:2.1,fx:[['stun',1,.5],['crack',2,1]]}},
mio:{s:[mv('Riptide Feint',{m:.95,hits:2}),mv('Deep Breath',{m:1.3,drain:.5,cd:4})],p:[{n:'Pressure',on:'vs',st:'slow',up:.3}],u:{on:'all',m:2.1,fx:[['slow',2,1],['weak',2,1]]}},
beniko:{s:[mv('Hammered Guard',{on:'none',sq:[['guard',2]],shield:.15,cd:4}),mv('Sparks Fly',{m:1.3,fx:[['burn',3,1]]})],p:[{n:'Hot to Touch',on:'hurt',back:['burn',2],chance:.6}],u:{on:'all',m:1.9,sqShield:.15,fx:[['burn',3,1]]}},
suzume:{s:[mv('Hold the Road',{on:'none',sq:[['guard',2]],cd:4})],p:[{n:'Good Coat',on:'start',shield:.2}],u:{on:'all',m:1.7,sqShield:.12}},
kotone:{s:[mv('Leaf Cutter',{m:.9,hits:2})],p:[{n:'Golden Hour',on:'crit',up:.14}],u:{on:'all',m:1.9,fx:[['mark',2,1]]}},
yoru:{s:[mv('Night Shift',{m:1.6,fx:[['weak',2,.8]]})],p:[{n:'First to See It',on:'fresh',up:.25}],u:{on:'all',m:1.9,fx:[['weak',2,1]]}},
himari:{s:[mv('Shrine Song',{on:'none',heal:.16,sq:[['regen',2]]})],p:[{n:'Thorns Too',on:'hurt',back:['poison',2],chance:.45}],u:{on:'all',m:1.4,heal:.18,fx:[['poison',2,1]]}},
shizuku:{s:[mv('Ice Over',{m:1.1,shield:.15,fx:[['slow',2,1]]})],p:[{n:'Stays Cold',on:'start',shield:.18}],u:{on:'all',m:1.6,sqShield:.12,fx:[['slow',3,1]]}},
sora:{s:[mv('Ground Wire',{on:'all',m:.9,fx:[['stun',1,.2]]})],p:[{n:'Counting Seconds',on:'start',en:25}],u:{on:'all',m:1.8,fx:[['stun',1,.4]]}},
hinata:{s:[mv('Orchard Wall',{on:'none',shield:.18,sq:[['guard',1]],cd:3})],p:[{n:'Early Riser',on:'start',shield:.12}],u:{on:'one',m:2.7,fx:[['crack',2,1]]}},
asahi:{s:[mv('Morning Bell',{on:'none',heal:.2,sq:[['regen',2]],cd:3}),mv('Gold Feather',{m:1.45,fx:[['stun',1,.5]]}),mv('Long Day',{on:'none',sqShield:.16,sq:[['power',2]],cd:5})],p:[{n:'The Sun Came Up Anyway',on:'save',hp:.4},{n:'Warm Hands',on:'turn',low:.05}],a:{n:'High Noon',self:[['power',4],['guard',4]],en:60},u:{on:'all',m:2.6,heal:.3,clean:1,fx:[['stun',1,.5]]}},
yomi:{s:[mv('Say It Back',{m:1.6,fx:[['mute',2,1]]}),mv('Violet Circle',{on:'all',m:.95,fx:[['weak',2,.8]],cd:4}),mv('The Door Listens',{on:'none',self:[['power',3],['haste',2]],shield:.22,cd:5})],p:[{n:'Nobody Answers',on:'vs',st:'mute',up:.4},{n:'Already Behind You',on:'last',hp:.3}],a:{n:'Wide Open',self:[['power',4],['regen',4]],en:60},u:{on:'all',m:3.2,pierce:.4,fx:[['mute',2,1],['crack',2,.7]]}},
kagari:{s:[mv('Read Aloud',{m:1.6,fx:[['burn',3,1]]}),mv('Choir of Cinders',{on:'all',m:.9,fx:[['burn',2,.8]],cd:4})],p:[{n:'Dry Paper',on:'vs',st:'burn',up:.35},{n:'Next Verse',on:'kill',en:40}],u:{on:'all',m:2.8,fx:[['burn',3,1],['weak',2,1]]}},
reika:{s:[mv('Cold Decree',{m:1.4,fx:[['slow',2,1],['crack',2,.6]]}),mv('Frozen Court',{on:'none',sqShield:.18,sq:[['guard',2]],cd:4})],p:[{n:'Crown of Rime',on:'start',sqShield:.12},{n:'Nobody Leaves',on:'vs',st:'slow',up:.35}],u:{on:'all',m:2.3,sqShield:.22,fx:[['slow',3,1],['stun',1,.4]]}},
iori:{s:[mv('Marked Tree',{m:1.45,pierce:.4,fx:[['mark',3,1]]}),mv('Bramble Rain',{on:'rand',m:.42,hits:5,fx:[['poison',2,.6]],cd:4})],p:[{n:'Debt With Interest',on:'vs',st:'poison',up:.35},{n:'First Arrow',on:'fresh',up:.3}],u:{on:'rand',m:.72,hits:9,fx:[['poison',3,1]]}},
akemi:{s:[mv('Thread and Pull',{m:.85,hits:2,fx:[['slow',2,.6]]}),mv('Red Crossing',{on:'all',m:.85,drain:.25,fx:[['mark',2,.7]],cd:4})],p:[{n:'On a Short Chain',on:'hit',fx:['slow',1],chance:.3},{n:'Loose End',on:'crit',up:.16}],u:{on:'all',m:2.6,drain:.2,fx:[['burn',2,1],['stun',1,.4]]}},
ginka:{s:[mv('Iron Claws',{m:.6,hits:3}),mv('Call the Pack',{on:'none',sq:[['haste',2],['power',2]],cd:4})],p:[{n:'Scent of Blood',on:'execute',up:.5},{n:'Thick Fur',on:'hurt',en:8}],u:{on:'rand',m:.7,hits:9,fx:[['stun',1,.2]]}},
tsurara:{s:[mv('Hush Now',{m:1.3,fx:[['mute',2,.8]]}),mv('Cold Compress',{on:'none',heal:.16,clean:1,cd:4})],p:[{n:'Library Rules',on:'ward',p:.06}],u:{on:'all',m:1.9,heal:.15,fx:[['slow',2,1]]}},
suzuha:{s:[mv('One Bell',{on:'none',heal:.18,sq:[['haste',1]],cd:3}),mv('Late Bell',{on:'all',m:.75,fx:[['slow',2,.8]],cd:4})],p:[{n:'Always On Time',on:'start',en:25}],u:{on:'all',m:1.8,heal:.22,fx:[['stun',1,.4]]}},
mikan:{s:[mv('Scratch, Scratch',{m:.62,hits:3}),mv('Mine Now',{m:1.35,drain:.5})],p:[{n:'Lands on Her Feet',on:'last',hp:.25}],u:{on:'rand',m:.62,hits:7,fx:[['mark',1,.4]]}},
kohana:{s:[mv('Through the Hedge',{m:1.5,pierce:.35}),mv('Big Swing',{on:'all',m:.85,fx:[['weak',2,.6]],cd:4})],p:[{n:'Loyal to a Fault',on:'save',hp:.25}],u:{on:'all',m:2.1,fx:[['crack',2,1]],self:[['guard',2]]}},
mugi:{s:[mv('Catch',{m:1.5,fx:[['burn',2,.7]]}),mv('Stay Behind Me',{on:'none',sq:[['guard',2]],shield:.15,cd:4})],p:[{n:'Never Skips a Meal',on:'turn',low:.04}],u:{on:'all',m:2.1,heal:.12,fx:[['burn',2,1]]}},
rin:{s:[mv('Two at Once',{m:.95,hits:2,fx:[['poison',2,.5]]}),mv('Step Out of It',{on:'none',self:[['haste',3],['power',2]],cd:4})],p:[{n:'Nobody Saw',on:'fresh',up:.35}],u:{on:'one',m:4.4,pierce:.4}},
toki:{s:[mv('One Breath',{m:1.6,pierce:.5}),mv('Pin Them',{m:.9,fx:[['stun',1,.6]],cd:4})],p:[{n:'Heron’s Patience',on:'fresh',up:.35}],u:{on:'all',m:2,pierce:.5,fx:[['mark',2,1]]}},
sayo:{s:[mv('Thin Line',{m:1.5,fx:[['crack',2,.8]]}),mv('Mirror Guard',{on:'none',shield:.2,self:[['guard',2],['power',2]],cd:4})],p:[{n:'Exactly There',on:'crit',up:.16}],u:{on:'one',m:4.5,fx:[['crack',3,1]]}},
kaede:{s:[mv('Running Shot',{m:1.5,fx:[['burn',2,.8]]}),mv('Leaf Storm',{on:'all',m:.8,fx:[['mark',2,.6]],cd:4})],p:[{n:'Long Run',on:'vs',st:'burn',up:.3}],u:{on:'rand',m:.8,hits:6,fx:[['burn',2,1]]}},
foot:{s:[mv('March Through',{m:1.3})],p:[{n:'Next in Line',on:'hurt',en:5}],u:{on:'one',m:2.6}},
pike:{s:[mv('Brace',{m:1.25,pierce:.4})],p:[{n:'Keep Your Distance',on:'fresh',up:.15}],u:{on:'one',m:2.7,pierce:.3}},
wall:{s:[mv('Close Ranks',{on:'none',sq:[['guard',1]],shield:.12,cd:4})],p:[{n:'Plate on Plate',on:'start',shield:.15}],u:{on:'one',m:2.3,fx:[['crack',2,1]]}},
bolt:{s:[mv('Wind the String',{m:1.4})],p:[{n:'Range Marked',on:'fresh',up:.2}],u:{on:'one',m:2.7,fx:[['mark',2,1]]}},
skulk:{s:[mv('From the Side',{m:.65,hits:2,fx:[['poison',2,.5]]})],p:[{n:'Light Boots',on:'start',self:[['haste',2]]}],u:{on:'one',m:2.5,fx:[['poison',3,1]]}},
acol:{s:[mv('Red Litany',{on:'none',heal:.12})],p:[{n:'Spare Blood',on:'start',sqShield:.05}],u:{on:'all',m:1.4,fx:[['weak',2,.8]]}},
serg:{s:[mv('Sound the Horn',{on:'none',sq:[['power',2]],cd:4})],p:[{n:'Officer’s Plate',on:'start',shield:.12}],u:{on:'all',m:1.5}},
brute:{s:[mv('Flatten',{m:1.6,fx:[['crack',2,.7]]}),mv('Ground Smash',{on:'all',m:.75,fx:[['slow',1,.5]],cd:4})],p:[{n:'Slow and Certain',on:'low',self:[['power',3]]}],u:{on:'all',m:1.8,fx:[['stun',1,.25]]}},
aoi:{s:[mv('First Form',{m:.9,hits:2})],p:[{n:'Top of the Yard',on:'fresh',up:.2}],u:{on:'one',m:3.1}},
pell:{s:[mv('Talon',{m:1.45,drain:.4})],p:[{n:'Early Bird',on:'start',self:[['haste',2]]}],u:{on:'one',m:2.8,fx:[['mark',2,1]]}},
toma:{s:[mv('Ink the Edge',{m:1.2,fx:[['crack',2,1]]})],p:[{n:'Ahead of the Tear',on:'start',en:25}],u:{on:'one',m:2.6,fx:[['slow',2,1],['crack',2,1]]}}};
// The other four armies fight like the Ashen Legion, and their hits also leave something behind
for(const u of NPCS)if(u.army&&!KITS[u.id]){const a=ARMIES.find(x=>x.id===u.army),k=KITS[u.job],add=(o,c)=>o.m?{...o,fx:[...(o.fx||[]).filter(f=>f[0]!==a.fx[0]),[...a.fx,c]]}:o;KITS[u.id]={...k,s:k.s.map(o=>add(o,.5)),u:add(k.u,.8)}}
// New fighters without a hand-made kit still get a full one for their role, element and rarity
const EF={fire:'burn',water:'slow',grass:'poison',storm:'stun',void:'mute'};
function auto(u){const e=EF[u.el],ch=e==='stun'?.4:.8,r=RARITIES.indexOf(u.rarity),heals=u.role==='Warden',one={Finisher:mv('Heavy Blow',{m:1.6}),Duelist:mv('Twin Cut',{m:.95,hits:2}),Marksman:mv('Deadeye',{m:1.55,pierce:.6}),Vanguard:mv('Sweep',{on:'all',m:.9}),Skirmisher:mv('Siphon',{m:1.4,drain:.45}),Warden:mv('Mend',{on:'none',heal:.18}),Bulwark:mv('Hold the Line',{on:'none',sq:[['guard',2]],shield:.15})}[u.role],
  two=mv('Surge',{m:1.35,fx:[[e,2,ch]],cd:4}),three=mv('Gather Strength',{on:'none',self:[['power',3],['haste',2]],shield:.2,cd:5}),pas=[{Finisher:{n:'Executioner',on:'fresh',up:.2},Duelist:{n:'Keen Edge',on:'crit',up:.1},Marksman:{n:'First Shot',on:'fresh',up:.3},Vanguard:{n:'Momentum',on:'hurt',en:6},Skirmisher:{n:'Quick Start',on:'start',self:[['haste',2]]},Warden:{n:'Kind Hands',on:'start',sqShield:.08},Bulwark:{n:'Thick Skin',on:'start',shield:.2}}[u.role],{n:'Bond',on:'vs',st:e==='stun'?'mark':e,up:.3}];
  const t=TIER[u.rarity];return{s:[one,two,three].slice(0,t.skills),p:pas.slice(0,t.passives),...(t.awaken?{a:{n:'Awakening',self:[['power',4],['regen',4]],en:60}}:{}),u:{on:r?'all':'one',m:[2.8,1.8,2.1,2.6,3.2][r]*(heals?.85:1),...(heals?{heal:.15+r*.03}:{}),...(r?{fx:[[e,2,ch]]}:{})}}}
const cache={};
export const kitOf=id=>cache[id]||=((k=KITS[id]||auto(byId[id]))=>({...k,u:{n:byId[id].ult,hits:1,...k.u}}))();
// ---------- words ----------
const pc=x=>Math.round(x*100)+'%',names=l=>l.map(f=>`${STATUS[f[0]].n} ${f[1]}`).join(' and ');
export function tell(o){const a=[];if(o.m)a.push(`${o.on==='all'?'Hits every enemy':o.on==='rand'?`${o.hits} hits on random enemies`:o.hits>1?`Hits one enemy ${o.hits} times`:'Hits one enemy'} for ${pc(o.m)}${o.hits>1?' each':''}${o.pierce?`, ignoring ${pc(o.pierce)} of defence`:''}`);for(const[s,t,c]of o.fx||[])a.push(`${c<1?pc(c)+' chance of ':''}${STATUS[s].n} ${t}`);if(o.drain)a.push(`heals for ${pc(o.drain)} of the damage`);if(o.heal)a.push(`heals the squad ${pc(o.heal)}`);if(o.clean)a.push('clears the squad’s bad effects');if(o.shield)a.push(`${pc(o.shield)} shield`);if(o.sqShield)a.push(`${pc(o.sqShield)} shield for the squad`);if(o.self)a.push(names(o.self));if(o.sq)a.push(`${names(o.sq)} for the squad`);const s=a.join(', ');return s[0].toUpperCase()+s.slice(1)}
export function tellP(p){const x={vs:()=>`${pc(p.up)} more damage to enemies with ${STATUS[p.st].n}`,last:()=>`Survives one fatal blow with ${pc(p.hp)} health`,save:()=>`The first ally to fall returns with ${pc(p.hp)} health`,crit:()=>`${pc(p.up)} higher critical chance`,fresh:()=>`${pc(p.up)} more damage to enemies above 80% health`,kill:()=>`Gains ${p.en} energy when an enemy falls`,leech:()=>`Heals for ${pc(p.up)} of all damage dealt`,turn:()=>`Each turn, heals the weakest ally ${pc(p.low)}`,hit:()=>`${pc(p.chance)} chance to add ${STATUS[p.fx[0]].n} ${p.fx[1]} on every hit`,hurt:()=>p.back?`${pc(p.chance)} chance to ${STATUS[p.back[0]].n} anyone who hits them`:`Gains ${p.en} extra energy when hit`,low:()=>`Below half health, once: ${names(p.self)}`,perfect:()=>`Perfect taps give ${p.en} more energy`,counter:()=>`A perfect block strikes back for ${pc(p.m)}`,keep:()=>`Keeps ${p.en} energy after an ultimate`,echo:()=>`Strike hits a second time for ${pc(p.m)}`,cleave:()=>`Strike also hits every other enemy for ${pc(p.m)}`,quick:()=>'Perfect taps bring skills back one turn sooner',ward:()=>`Each turn, shields the weakest ally for ${pc(p.p)}`,link:()=>`Every strike gives the squad ${p.en} energy`,execute:()=>`${pc(p.up)} more damage to enemies below 35% health`,
start:()=>`Starts with ${p.en?`${p.en} extra energy`:tell(p).replace(/^./,c=>c.toLowerCase())}`}[p.on];return x()}
export const tellA=a=>`Below half health, once: ${names(a.self)} and ${a.en} energy`;
