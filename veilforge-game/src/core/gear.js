// Gear: four pieces for each fighter. Two pieces of a set give a bonus, four give a trait. It drops in the Reliquary, which costs stamina, and is never sold.
// Everything that shapes its strength is at the top. Fights are tuned without gear, so nothing in the story needs it.
import {ARMIES} from './data.js';
import {floorOf} from './tower.js';
export const GSLOT={crest:['Crest',['hp']],band:['Band',['atk']],cloak:['Cloak',['def']],sigil:['Sigil',['hp','atk','def','spd']]};
export const GSTAT={hp:'Health',atk:'Attack',def:'Defence',spd:'Speed'};
// main stat at level 0 and for each level, as a share of the fighter's own stat, and how many extra stats a piece carries. Speed counts for a third
export const GRAR={SR:{a:.04,b:.004,x:1,melt:12},SSR:{a:.05,b:.006,x:2,melt:35},UR:{a:.06,b:.008,x:3,melt:90}};
export const GMAX=12,GCAP=150,GSTEP=4,GEXTRA=[.015,.035],GUP=.012;
export const GSETS={
vow:{n:'Cinder Vow',c:'#ff9a5c',two:{atk:.08},four:{on:'fresh',up:.2}},
water:{n:'Still Water',c:'#6fc8ff',two:{hp:.1},four:{on:'turn',low:.04}},
grove:{n:'Old Grove',c:'#8fe07a',two:{def:.12},four:{on:'start',shield:.15}},
sky:{n:'Quick Sky',c:'#ffe066',two:{spd:.06},four:{on:'start',en:25}},
moon:{n:'Hollow Moon',c:'#c79bff',two:{atk:.05,spd:.03},four:{on:'execute',up:.25}},
star:{n:'Paper Star',c:'#ffb3d1',two:{hp:.06,def:.06},four:{on:'kill',en:25}}};
const SETK=Object.keys(GSETS),SLOTK=Object.keys(GSLOT),STATK=Object.keys(GSTAT),r3=x=>Math.round(x*1000)/1000,third=(k,v)=>k==='spd'?v/3:v;
export const freshGear=()=>({n:1,l:[]});
export const mainOf=g=>r3(third(g.m,GRAR[g.r].a+GRAR[g.r].b*g.lv));
// one new piece. sets: the sets it can belong to
export function rollGear(rng,odds,sets=SETK){const pick=l=>l[Math.floor(rng()*l.length)];let x=rng(),r='SR';for(const k of['UR','SSR'])if(x<odds[k]){r=k;break}else x-=odds[k];const slot=pick(SLOTK),m=pick(GSLOT[slot][1]),rest=STATK.filter(k=>k!==m),e=[];
  while(e.length<GRAR[r].x)e.push([rest.splice(Math.floor(rng()*rest.length),1)[0],0]);for(const y of e)y[1]=r3(third(y[0],GEXTRA[0]+rng()*(GEXTRA[1]-GEXTRA[0])));return{set:pick(sets),slot,r,lv:0,m,x:e,u:null}}
// a full bag never loses a piece: it becomes ore
export function addGear(s,g){if(s.gear.l.length>=GCAP)return{save:{...s,ore:s.ore+GRAR[g.r].melt},ore:GRAR[g.r].melt,g:null};const it={...g,id:s.gear.n};return{save:{...s,gear:{n:s.gear.n+1,l:[...s.gear.l,it]}},g:it,ore:0}}
export const gearOf=(s,u)=>s.gear.l.filter(g=>g.u===u);
export const setsOn=l=>SETK.map(k=>({id:k,n:l.filter(g=>g.set===k).length})).filter(x=>x.n>1);
// what the pieces add up to: shares of each stat, and the traits of full sets
export function gearSum(l){const b={hp:0,atk:0,def:0,spd:0},x=[];for(const g of l){b[g.m]+=mainOf(g);for(const[k,v]of g.x)b[k]+=v}for(const y of setsOn(l)){const q=GSETS[y.id];for(const k in q.two)b[k]+=q.two[k];if(y.n>=4)x.push({n:q.n,...q.four})}for(const k in b)b[k]=r3(b[k]);return{b,x}}
export const gearFor=(s,u)=>{const l=gearOf(s,u);return l.length?gearSum(l):null};
export const withGear=(st,g)=>g?{hp:Math.round(st.hp*(1+g.b.hp)),atk:Math.round(st.atk*(1+g.b.atk)),def:Math.round(st.def*(1+g.b.def)),spd:Math.round(st.spd*(1+g.b.spd))}:st;
const gset=(s,f)=>({...s,gear:{...s.gear,l:s.gear.l.map(f)}});
// one piece in each slot, and one owner for each piece
export function wear(s,u,id){const g=s.gear.l.find(x=>x.id===id);if(!g||!s.units[u])return null;return gset(s,x=>x.id===id?{...x,u}:x.u===u&&x.slot===g.slot?{...x,u:null}:x)}
export const takeOff=(s,id)=>s.gear.l.some(g=>g.id===id&&g.u)?gset(s,g=>g.id===id?{...g,u:null}:g):null;
export const gearCost=g=>({ore:Math.round((6+g.lv*4)*(1+SETR(g)*.5)),dust:Math.round((8+g.lv*5)*(1+SETR(g)*.5))});
const SETR=g=>['SR','SSR','UR'].indexOf(g.r);
// every fourth level one of the extra stats grows
export function hone(s,id,rng){const g=s.gear.l.find(x=>x.id===id);if(!g||g.lv>=GMAX)return null;const c=gearCost(g);if(s.ore<c.ore||s.dust<c.dust)return null;const lv=g.lv+1,i=lv%GSTEP?-1:Math.floor(rng()*g.x.length),n=gset(s,x=>x.id===id?{...x,lv,x:x.x.map((e,k)=>k===i?[e[0],r3(e[1]+third(e[0],GUP))]:e)}:x);return{...n,ore:n.ore-c.ore,dust:n.dust-c.dust}}
// melting gives back the piece's worth and half of the ore put into it
export const meltOre=g=>{let o=0;for(let lv=0;lv<g.lv;lv++)o+=gearCost({...g,lv}).ore;return GRAR[g.r].melt+Math.floor(o/2)};
export function melt(s,ids){const l=s.gear.l.filter(g=>ids.includes(g.id)&&!g.u);if(!l.length)return null;const ore=l.reduce((a,g)=>a+meltOre(g),0),out=l.map(g=>g.id);return{ore,n:l.length,save:{...s,ore:s.ore+ore,gear:{...s.gear,l:s.gear.l.filter(g=>!out.includes(g.id))}}}}
// how good a piece is for anyone, to sort by and to suggest with. Attack counts most because damage wins fights
const WORTH={atk:1.5,hp:1,def:.7,spd:3};
export const gearScore=g=>Math.round(1000*(WORTH[g.m]*mainOf(g)+g.x.reduce((a,[k,v])=>a+WORTH[k]*v,0)));
// the best free pieces for a fighter, never taken from someone else. Each set is tried with four and with two
export function bestGear(s,u){const free=s.gear.l.filter(g=>!g.u||g.u===u),top=(sl,set)=>free.filter(g=>g.slot===sl&&(!set||g.set===set)).sort((a,b)=>gearScore(b)-gearScore(a))[0],val=l=>{const q=gearSum(l);return STATK.reduce((a,k)=>a+WORTH[k]*q.b[k],0)+q.x.length*.12};
  const any=SLOTK.map(k=>top(k)).filter(Boolean),tries=[any,...SETK.map(st=>SLOTK.map(k=>top(k,st)||top(k)).filter(Boolean))],b=tries.reduce((a,l)=>val(l)>val(a)+1e-9?l:a);let n=s;for(const g of b)n=wear(n,u,g.id)||n;return b.length?n:null}
// ---------- the Reliquary ----------
export const RELIC_ST=10;
// floor: how hard it is, on the scale of the Rift Tower. n: pieces for a win
export const RELICS=[{n:'Antechamber',floor:3,take:1,odds:{SSR:.12,UR:0},ore:15,dust:30},{n:'Hall of Names',floor:14,take:1,odds:{SSR:.35,UR:.03},ore:25,dust:50},{n:'Sunken Shelf',floor:27,take:2,odds:{SSR:.45,UR:.08},ore:40,dust:80},{n:'Last Drawer',floor:41,take:2,odds:{SSR:.55,UR:.2},ore:60,dust:120}];
const mod=(a,n)=>((a%n)+n)%n;
// two sets a day, so all six come round in three days
export const relicSets=day=>{const k=mod(day,3)*2;return SETK.slice(k,k+2)};
export function relicFight(day,t){const r=RELICS[t],a=ARMIES[mod(day+t,ARMIES.length)],f=floorOf(r.floor),own=ARMIES[Math.floor(r.floor/10)].p;return{tier:t,army:a.id,foes:f.foes.map(([id,lv])=>[a.p+id.slice(own.length),lv]),opts:f.opts}}
export const relicOpen=(s,t)=>t<=s.relic;
export function winRelic(s,t,day,rng){const r=RELICS[t],got=[];let n={...s,ore:s.ore+r.ore,dust:s.dust+r.dust,relic:Math.max(s.relic,Math.min(RELICS.length-1,t+1))},ore=r.ore;for(let i=0;i<r.take;i++){const a=addGear(n,rollGear(rng,r.odds,relicSets(day)));n=a.save;ore+=a.ore;if(a.g)got.push(a.g)}return{save:n,got,ore,dust:r.dust,opened:n.relic>s.relic}}
// ---------- saving ----------
const g01=(v,a,b,d)=>Number.isFinite(v)?Math.min(b,Math.max(a,v)):d;
export function cleanGear(s,o){s.relic=Math.floor(g01(o.relic,0,RELICS.length-1,0));const used={},ids=new Set(),l=[];for(const g of(Array.isArray(o.gear?.l)?o.gear.l:[]).slice(0,GCAP)){if(!g||!GSETS[g.set]||!GSLOT[g.slot]||!GRAR[g.r]||!GSLOT[g.slot][1].includes(g.m)||!Number.isInteger(g.id)||g.id<1||g.id>1e9||ids.has(g.id))continue;ids.add(g.id);const seen=[g.m],x=[];for(const e of Array.isArray(g.x)?g.x:[])if(Array.isArray(e)&&GSTAT[e[0]]&&!seen.includes(e[0])&&x.length<GRAR[g.r].x){seen.push(e[0]);x.push([e[0],r3(third(e[0],g01(e[0]==='spd'?e[1]*3:e[1],0,GEXTRA[1]+GUP*3,GEXTRA[0])))])}
    const u=typeof g.u==='string'&&s.units[g.u]&&!used[g.u+g.slot]?g.u:null;if(u)used[u+g.slot]=1;l.push({id:g.id,set:g.set,slot:g.slot,r:g.r,lv:Math.floor(g01(g.lv,0,GMAX,0)),m:g.m,x,u})}
  s.gear={n:Math.max(Math.floor(g01(o.gear?.n,1,1e9,1)),...l.map(g=>g.id+1)),l};return s}
