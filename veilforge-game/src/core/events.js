// Daily trials, the weekly raid boss and daily missions. The day number is passed in, so tests can move time.
import {NPCS,UNITS,ELEMENTS,byId} from './data.js';
import {makeRng,rank} from './gacha.js';
import {RAID_TURNS} from './turns.js';
export const dayOf=(ms,offsetMin=0)=>Math.floor((ms-offsetMin*6e4)/864e5),weekOf=day=>Math.floor((day+3)/7); // weeks start on Monday
const ORDER=['fire','water','grass','storm','void'];
export const TRIAL_RUNS=3,RAID_RUNS=3,RAID_ROUNDS=6;
export const TIERS=[{n:'Easy',lv:1,dust:200,gems:40,ore:50},{n:'Hard',lv:14,dust:450,gems:80,ore:110},{n:'Brutal',lv:26,dust:850,gems:140,ore:190}];
export const trialEl=day=>ORDER[((day%5)+5)%5];
export const counterTo=el=>Object.keys(ELEMENTS).find(k=>ELEMENTS[k].beats===el);
// the same three fighters for everyone, all day. Where an element has too few, soldiers of that element fill in
export function trialFoes(day,tier){const r=makeRng(day*7+tier),l=UNITS.filter(u=>u.el===trialEl(day)&&rank(u.rarity)<=[2,3,3][tier]).map(u=>[r(),u.id]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);if(l.length<3)l.push(...NPCS.filter(u=>u.army&&u.el===trialEl(day)).map(u=>[r(),u.id]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]));return[0,1,2].map(i=>[l[i%l.length],TIERS[tier].lv])}
export const RAIDERS=UNITS.filter(u=>u.raid).map(u=>u.id);
export const raidBoss=day=>RAIDERS[weekOf(day)%RAIDERS.length];
export const RAID_FOE=day=>[[raidBoss(day),byId[raidBoss(day)].rarity==='UR'?8:12]],RAID_OPTS={seams:1,mind:3,hp:14,acts:2,boss:true,rounds:RAID_ROUNDS},raidOpts=day=>({...RAID_OPTS,turns:RAID_TURNS[RAIDERS.indexOf(raidBoss(day))%RAID_TURNS.length]});
export const MILES=[{at:3000,gems:200},{at:12000,dust:200},{at:30000,gems:500},{at:60000,shards:150},{at:100000,fighter:true}];
export const MISSIONS=[{id:'win',t:'Win 3 battles of any kind',n:3,gems:60},{id:'perfect',t:'Land 10 perfect taps',n:10,gems:60},{id:'trial',t:'Win an element trial',n:1,gems:60},{id:'raid',t:'Fight the raid boss',n:1,gems:60},{id:'all',t:'Finish all four',n:4,gems:160,dust:100,tea:1}];
const M=MISSIONS.filter(m=>m.id!=='all');
export const freshEv=()=>({day:0,week:0,trial:0,raid:0,dmg:0,got:0,m:{win:0,perfect:0,trial:0,raid:0},c:[]});
const whole=(v,b=1e9)=>Number.isFinite(v)?Math.min(b,Math.max(0,Math.floor(v))):0;
export function cleanEv(o){const e=freshEv();if(!o||typeof o!=='object')return e;for(const k of['day','week','trial','raid','dmg'])e[k]=whole(o[k]);e.got=whole(o.got,MILES.length);for(const k in e.m)e.m[k]=whole(o.m?.[k]);e.c=(Array.isArray(o.c)?o.c:[]).filter((x,i,a)=>MISSIONS.some(m=>m.id===x)&&a.indexOf(x)===i);return e}
// Start a new day or week. A clock moved backwards changes nothing.
export function tick(s,day){const e=s.ev,w=weekOf(day);if(day<=e.day)return s;const n={...freshEv(),day,week:w,dmg:e.dmg,got:e.got};if(w!==e.week)n.dmg=n.got=0;return{...s,ev:n}}
export const bump=(s,k,n=1)=>n?{...s,ev:{...s.ev,m:{...s.ev.m,[k]:s.ev.m[k]+n}}}:s;
export const progress=(s,m)=>m.id==='all'?M.filter(x=>s.ev.m[x.id]>=x.n).length:Math.min(m.n,s.ev.m[m.id]);
export const ready=(s,m)=>progress(s,m)>=m.n&&!s.ev.c.includes(m.id);
export const anyReady=s=>MISSIONS.some(m=>ready(s,m));
export function claim(s,id){const m=MISSIONS.find(x=>x.id===id);if(!m||!ready(s,m))return null;return{...s,gems:s.gems+m.gems,dust:s.dust+(m.dust||0),tea:(s.tea||0)+(m.tea||0),ev:{...s.ev,c:[...s.ev.c,id]}}}
// Trials can be replayed without limit for practice; only the first wins of the day pay.
export function winTrial(s,tier){const t=TIERS[tier],pay=s.ev.trial<TRIAL_RUNS,n=bump(s,'trial');return{pay,save:pay?{...n,gems:n.gems+t.gems,dust:n.dust+t.dust,ore:n.ore+t.ore,ev:{...n.ev,trial:n.ev.trial+1}}:n,gems:pay?t.gems:0,dust:pay?t.dust:0,ore:pay?t.ore:0}}
export const canRaid=s=>s.ev.raid<RAID_RUNS;
// Damage adds up all week. Milestones pay out as soon as they are passed, so none can be missed.
export function endRaid(s,dmg,boss){const ev={...s.ev,raid:s.ev.raid+1,dmg:s.ev.dmg+dmg};let n=bump({...s,ev},'raid');const won=[];
  while(n.ev.got<MILES.length&&n.ev.dmg>=MILES[n.ev.got].at){const m=MILES[n.ev.got];n={...n,gems:n.gems+(m.gems||0),dust:n.dust+(m.dust||0),shards:n.shards+(m.shards||0),ev:{...n.ev,got:n.ev.got+1}};if(m.fighter){if(n.units[boss]){n.shards+=200;won.push({shards:200})}else{n.units={...n.units,[boss]:{lv:1,xp:0,star:0,n:1}};won.push({fighter:boss})}}else won.push(m)}
  return{save:n,won}}
