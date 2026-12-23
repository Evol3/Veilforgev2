// The small daily things: the login gift, the patrol that earns while you are away, saved squads, and phone settings.
import {byId,ELEMENTS} from './data.js';
import {giveAll} from './life.js';
import {kitOf} from './kits.js';
const cnt=(v,b=1e15)=>Number.isFinite(v)?Math.min(b,Math.max(0,Math.floor(v))):0;
// Seven gifts in a row. Missing a day never takes anything away: the next gift simply waits
export const GIFTS=[{gems:300},{gems:300,tea:1},{gems:300,ore:40},{gems:400},{gems:300,dust:160,tea:1},{gems:300,ore:90},{gems:1000,brew:1}];
export const giftNow=s=>GIFTS[s.gifts%GIFTS.length];
// day is a date number such as 20261216. A clock turned back gives nothing
export const giftReady=(s,day)=>day>s.daily;
export function takeGift(s,day){if(!giftReady(s,day))return null;const g=giftNow(s);return{gift:g,save:{...giveAll(s,g),gifts:s.gifts+1,daily:day}}}
// Patrol: fills for twelve hours, then waits. Climbing the tower makes it richer
export const PATROL_CAP=12,PATROL_MIN=.25;
export const patrolRate=s=>({dust:12+Math.floor(s.tower*.8),ore:4+Math.floor(s.tower*.25),gems:5+Math.floor(s.tower/10)});
export const patrolHours=(s,now)=>s.patrol?Math.min(PATROL_CAP,Math.max(0,(now-s.patrol)/36e5)):0;
export const patrolHaul=(s,now)=>{const h=patrolHours(s,now),r=patrolRate(s);return{h,dust:Math.floor(r.dust*h),ore:Math.floor(r.ore*h),gems:Math.floor(r.gems*h)}};
// starts the clock the first time, and puts right a clock that was turned back
export const startPatrol=(s,now)=>!s.patrol||s.patrol>now?{...s,patrol:now}:s;
export function takePatrol(s,now){const p=patrolHaul(s,now);if(p.h<PATROL_MIN)return null;return{haul:p,save:{...s,patrol:now,gems:s.gems+p.gems,dust:s.dust+p.dust,ore:s.ore+p.ore}}}
// Three saved squads. Changing to another one keeps the one you leave exactly as it is
export const TEAMS=3;
export function toTeam(s,i){if(i===s.team||i<0||i>=TEAMS)return s;const teams=s.teams.map((t,k)=>k===s.team?s.squad:t),next=(teams[i]||[]).filter(id=>s.units[id]);return{...s,teams,team:i,squad:next.length?next:s.squad}}
// The best five for a fight: strong, good against these elements, and someone who can heal
export function suggest(s,foes,power){const els=foes.map(f=>byId[f[0]].el),hit=(a,d)=>ELEMENTS[a].beats===d?1.4:ELEMENTS[d].beats===a&&ELEMENTS[a].beats!==d?.75:1,fit=id=>{const e=byId[id].el;return els.length?els.reduce((x,d)=>x+hit(e,d)/hit(d,e)**.5,0)/els.length:1};
  const l=Object.keys(s.units).map(id=>[power(id)*fit(id),id]).sort((a,b)=>b[0]-a[0]||(a[1]<b[1]?-1:1)).map(x=>x[1]),q=l.slice(0,5),heals=id=>[...kitOf(id).s,kitOf(id).u].some(o=>o.heal);
  if(q.length===5&&!q.some(heals)){const h=l.slice(5).find(heals);if(h)q[4]=h}return q}
export const OPTS={gfx:['auto','high','save'],music:[true,false],buzz:[true,false],sfx:['new','old'],view:['deep','side']};
export const freshOpt=()=>({gfx:'auto',music:true,buzz:true,sfx:'new',view:'deep'});
export function cleanHabits(s,o){s.gifts=cnt(o.gifts,1e6);s.patrol=cnt(o.patrol);s.team=Math.min(TEAMS-1,cnt(o.team));s.teams=Array.from({length:TEAMS},(_,i)=>(Array.isArray(o.teams?.[i])?o.teams[i]:[]).filter((x,k,a)=>s.units[x]&&a.indexOf(x)===k).slice(0,5));for(const k in OPTS)if(OPTS[k].includes(o.opt?.[k]))s.opt[k]=o.opt[k];return s}
