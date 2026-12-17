// Summoning rules. Pure functions: no screen, no clock, no hidden randomness.
import {HOLD,POOL,RARITIES,byId} from './data.js';
// One table for each kind of banner. SSR or better is always 6.5%, so pity works the same everywhere
export const RATES={standard:{LR:0,UR:.01,SSR:.055,SR:.405,R:.53},UR:{LR:0,UR:.02,SSR:.045,SR:.405,R:.53},LR:{LR:.01,UR:0,SSR:.055,SR:.405,R:.53}};
// HEAD: the banner's own fighter never takes more pulls than this
export const SOFT=30,HARD=60,HEAD=120,COST={1:100,10:1000};
export const DUPE={R:5,SR:15,SSR:60,UR:200,LR:500},PRICE={R:20,SR:60,SSR:300,UR:1000,LR:3000};
// Limited banners take turns, a week each. `head` can only ever be summoned there. `up` is the SSR whose odds are raised.
// They share one pity, so nothing is lost when the week ends
const lim=(id,name,head,up)=>({id,name,head,up,pity:'limited',rates:RATES[byId[head].rarity]});
export const BANNERS={moonhunt:lim('moonhunt','Moonhunt','nyxara','mira'),throne:lim('throne','Ember Throne','kael','jin'),deaths:lim('deaths','Unwritten Deaths','seraphine','lunette'),chain:lim('chain','Star Chain','vorr','rook'),dawn:lim('dawn','Last Morning','asahi','suzuha'),
// the villains have a banner of their own beside the heroes'
cantor:lim('cantor','Ash Hymnal','kagari','mugi'),regent:lim('regent','Winter Court','reika','tsurara'),thicket:lim('thicket','Thornwild Debt','iori','kohana'),redchain:lim('redchain','Red Chain','akemi','rin'),beyond:lim('beyond','Behind the Door','yomi','sayo'),standard:{id:'standard',name:'Standard Veil',pity:'standard',rates:RATES.standard}};
for(const k in BANNERS)if(HOLD.includes(BANNERS[k].head))delete BANNERS[k];
export const TURNS=['moonhunt','throne','deaths','chain','dawn'].filter(k=>BANNERS[k]),FOES=['cantor','regent','thicket','redchain','beyond'].filter(k=>BANNERS[k]),LIMITED=[...TURNS,...FOES].map(k=>BANNERS[k].head);
// weeks start on Monday. W0 is the week both lists begin, so adding a banner at the end never changes which one is open today
const W0=2972,week=day=>Math.floor((day+3)/7),turn=(day,l=TURNS)=>((week(day)-W0)%l.length+l.length)%l.length;
export const liveBanner=day=>TURNS[turn(day)];
export const liveFoe=day=>FOES.length?FOES[turn(day,FOES)]:null;
export const isLive=(id,day)=>id==='standard'||id===liveBanner(day)||id===liveFoe(day);
export const daysLeft=day=>7-((day+3)%7+7)%7;
export const opensIn=(id,day)=>{const l=FOES.includes(id)?FOES:TURNS,n=(l.indexOf(id)-turn(day,l)+l.length)%l.length;return n?daysLeft(day)+(n-1)*7:0};
export const bannerOf=id=>[...TURNS,...FOES].find(k=>BANNERS[k].head===id)||null;
export const poolOf=(b,rarity)=>b.head&&rarity===byId[b.head].rarity?[byId[b.head]]:POOL.filter(u=>u.rarity===rarity&&!LIMITED.includes(u.id));
export const rank=r=>RARITIES.indexOf(r),isHigh=r=>rank(r)>=2;
// mulberry32: tiny, seedable, and its whole state is one number
export function makeRng(seed){let s=seed>>>0;const f=()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296};f.state=()=>s;return f}
export function hashSeed(x){if(typeof x==='number')return x>>>0;let h=2166136261;for(const c of String(x))h=Math.imul(h^c.charCodeAt(0),16777619);return h>>>0}
// `pity` is how many pulls have passed since the last SSR or better
export function ratesAt(pity,RT=RATES.UR){const n=pity+1,base=RT.LR+RT.UR+RT.SSR;if(n<SOFT)return{...RT};
  const extra=n>=HARD?1-base:(1-base)*(n-SOFT+1)/(HARD-SOFT+1),low=1-base,k=(low-extra)/low;
  return{LR:RT.LR,UR:RT.UR,SSR:RT.SSR+extra,SR:RT.SR*k,R:RT.R*k}}
export function pickRarity(rates,x){for(const r of['LR','UR','SSR','SR']){if(x<rates[r])return r;x-=rates[r]}return rates.R>0?'R':'SSR'}
export const freshPity=()=>({pity:0,head:0,sure:false});
export function pullOne(st,banner,rng){const top=banner.head&&byId[banner.head].rarity,due=!!top&&st.head+1>=HEAD,rarity=due?top:pickRarity(ratesAt(st.pity,banner.rates),rng()),pool=poolOf(banner,rarity);let id,flip=due?'sure':null,sure=st.sure,head=top?st.head+1:st.head;
  if(rarity===top){id=banner.head;head=0}
  else if(rarity==='SSR'&&banner.up){const won=sure||rng()<.5;flip=sure?'sure':won?'won':'lost';if(won)id=banner.up;else{const o=pool.filter(u=>u.id!==banner.up);id=o[Math.floor(rng()*o.length)].id}sure=!won}
  else id=pool[Math.floor(rng()*pool.length)].id;
  return{card:{id,rarity,flip,at:st.pity+1},st:{pity:isHigh(rarity)?0:st.pity+1,head,sure}}}
export function pull(st,banner,n,rng){const cards=[];for(let i=0;i<n;i++){const r=pullOne(st,banner,rng);cards.push(r.card);st=r.st}return{cards,st}}
// ---------- hints: each strike on the veil shows one. They are drawn after the result and never change it ----------
export const VEIL=['blue','gold','crimson','prism'];
// rows: the true best card (SR or lower, SSR, UR, LR). columns: chance of showing blue, gold, crimson, prism
export const VEIL_ODDS=[[.8,.17,.03,0],[.2,.65,.15,0],[.1,.3,.45,.15],[.05,.15,.4,.4]];
export const OMEN_TRUE=.7,SHADOW_TRUE=.55;
const other=(list,not,rng)=>{const l=list.filter(x=>x!==not);return l[Math.floor(rng()*l.length)]};
export const bestOf=cards=>cards.reduce((a,b)=>rank(b.rarity)>rank(a.rarity)?b:a);
export function hints(cards,rng,banner=BANNERS.standard){const b=bestOf(cards),lv=Math.max(0,rank(b.rarity)-1);let x=rng(),v=0;while(v<3&&x>=VEIL_ODDS[lv][v]){x-=VEIL_ODDS[lv][v];v++}
  if(v===3&&VEIL_ODDS[lv][3]===0)v=0;const el=byId[b.id].el,omen=rng()<OMEN_TRUE?el:other(['fire','water','grass','storm','void'],el,rng),shadow=rng()<SHADOW_TRUE?b.id:other(POOL.map(u=>u.id).filter(x=>!LIMITED.includes(x)||x===banner.head),b.id,rng);
  return{veil:VEIL[v],level:v,truth:lv,omen,shadow,honest:{veil:v===lv,omen:omen===el,shadow:shadow===b.id}}}

// the chance of each fighter in one pull, before pity: [{id, p, up}], rarest first
export function oddsOf(b){const l=[];for(const r of[...RARITIES].reverse()){const p=b.rates[r];if(!p)continue;const pool=poolOf(b,r),up=r==='SSR'&&b.up;for(const u of pool)l.push({id:u.id,p:up?u.id===b.up?p/2:p/2/(pool.length-1):p/pool.length,up:u.id===b.up||u.id===b.head})}return l.sort((x,y)=>rank(byId[y.id].rarity)-rank(byId[x.id].rarity)||y.up-x.up)}
