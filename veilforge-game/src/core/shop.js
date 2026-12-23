// The shop: what is for sale, for how much, how often, and what the buyer gets. Nothing here takes money.
// order() is called after a payment has gone through. Until there is a server and a store (docs/SERVER.md) the only payment is a test one, which is free.
// House rules, checked in test/shop.test.js: nothing bought with money is random, no fighter or gear is sold for money, and every offer lists exactly what is in it.
import {giveAll,GOODS} from './life.js';
import {weekOf} from './events.js';
import {playerLv} from './life.js';
import {SONGS} from './music.js';
// ---------- for money. p is in pence. These prices are a suggestion for Rafael to change ----------
export const CUR='£',money=p=>CUR+(p/100).toFixed(2);
// the first time you buy a size of gems, you get twice as many
export const PACKS=[{id:'g1',n:'A handful',gems:300,p:299},{id:'g2',n:'A pouch',gems:980,p:899},{id:'g3',n:'A box',gems:1980,p:1699},{id:'g4',n:'A chest',gems:3280,p:2699},{id:'g5',n:'A vault',gems:6480,p:4999}];
export const OFFERS=[{id:'start',n:'First Steps',t:'For new players. Once only.',g:{gems:1000,dust:400,ore:120,tea:3},p:199,once:1},{id:'grow',n:'Training Trunk',t:'Everything to raise a squad. Once only.',g:{dust:1600,ore:500,brew:2},p:499,once:1,lv:8},{id:'week',n:'Weekly Satchel',t:'Once a week.',g:{gems:500,dust:300,tea:4,tok:5},p:399,week:1}];
export const ROAD_P=799;
export const SKU=Object.fromEntries([...PACKS.map(x=>({...x,k:'gems'})),...OFFERS.map(x=>({...x,k:'offer'})),{id:'road',k:'road',n:'Traveller’s Road',p:ROAD_P}].map(x=>[x.id,x]));
export const packGives=(s,x)=>({gems:x.gems*(s.shop.first.includes(x.id)?1:2)});
// why something can't be bought now, or null
export function blocked(s,id,day,now){const x=SKU[id];if(!x)return'unknown';if(x.once&&s.shop.first.includes(id)||x.k==='road'&&roadNow(s,day).prem)return'have';if(x.lv&&playerLv(s.pxp).lv<x.lv)return'level';if(x.week&&s.shop.wk===weekOf(day)&&s.shop.wn[id])return'week';if(s.shop.cap&&spent(s,now)+x.p>s.shop.cap)return'cap';return null}
export const month=t=>{const d=new Date(t);return d.getFullYear()*12+d.getMonth()};
export const spent=(s,now)=>s.shop.log.filter(l=>month(l.t)===month(now)).reduce((a,l)=>a+l.p,0);
export const CAPS=[0,1000,2500,5000,10000];
export const RLOG=100;
export function order(s,id,day,now){if(blocked(s,id,day,now))return null;const x=SKU[id],g=x.k==='gems'?packGives(s,x):x.g||{};let n=rollShop(giveAll(s,g),day);if(x.k==='road')n={...n,road:{...roadNow(n,day),prem:1}};
  return{g,save:{...n,shop:{...n.shop,first:n.shop.first.includes(id)?n.shop.first:[...n.shop.first,id],wn:x.week?{...n.shop.wn,[id]:1}:n.shop.wn,log:[{id,p:x.p,t:now,test:1},...n.shop.log].slice(0,RLOG)}}}}
// ---------- the market: supplies for gems, shards and dust, a few a day or a week ----------
export const MARKET=[{id:'dust',n:'Star Dust',g:{dust:200},c:['gems',60],per:'day',max:3},{id:'ore',n:'Ore',g:{ore:80},c:['gems',60],per:'day',max:3},{id:'tea',n:'Veil Tea',g:{tea:1},c:['gems',40],per:'day',max:2},{id:'swap',n:'Dust to ore',g:{ore:60},c:['dust',150],per:'day',max:3},{id:'brew',n:'Star Brew',g:{brew:1},c:['gems',90],per:'week',max:3},{id:'tok',n:'Weapon tokens',g:{tok:5},c:['shards',80],per:'week',max:2}];
export const rollShop=(s,day)=>{const w=weekOf(day),h=s.shop;return h.day>=day&&h.wk>=w?s:{...s,shop:{...h,...(h.day<day?{day,dn:{}}:{}),...(h.wk<w?{wk:w,wn:{}}:{})}}};
export const stock=(s,m,day)=>{const h=rollShop(s,day).shop;return m.max-((m.per==='day'?h.dn:h.wn)[m.id]||0)};
export function barter(s,id,day){const m=MARKET.find(x=>x.id===id);if(!m||stock(s,m,day)<=0||s[m.c[0]]<m.c[1])return null;const n=rollShop(s,day),k=m.per==='day'?'dn':'wn';return giveAll({...n,[m.c[0]]:n[m.c[0]]-m.c[1],shop:{...n.shop,[k]:{...n.shop[k],[id]:(n.shop[k][id]||0)+1}}},m.g)}
// ---------- looks: they change how things look and sound, never how strong anyone is ----------
// ring: [inner, outer, glow]. cut: the colour of your cut through the veil, 0 to 1
export const RINGS={gold:{n:'Gold',p:0,c:['#ffffff','#ffcf5c','#ffb52e']},petal:{n:'Petal',p:300,c:['#ffe3ee','#ff7fb0','#ff4d8f']},tide:{n:'Tide',p:300,c:['#dff8ff','#4fd2ff','#2389d6']},ember:{n:'Ember',p:300,c:['#ffe6c2','#ff7a3a','#ff3b1f']},void:{n:'Void',p:500,c:['#efe0ff','#a86bff','#6a2bff']},road:{n:'Traveller',p:0,road:1,c:['#ffffff','#8df0c8','#2ad3a0']}};
export const CUTS_={white:{n:'Moonlight',p:0,c:[1,1,1]},rose:{n:'Rose',p:300,c:[1,.45,.65]},gold:{n:'Gold leaf',p:300,c:[1,.8,.3]},jade:{n:'Jade',p:300,c:[.35,1,.7]},violet:{n:'Violet',p:500,c:[.7,.45,1]}};
export const LOOKS={ring:['Timing ring',RINGS],cut:['Veil cut',CUTS_],song:['Hub music',SONGS]};
export const hasLook=(s,k,id)=>{const x=LOOKS[k]?.[1][id];return!!x&&(!x.p&&!x.road||s.shop.own.includes(k+':'+id))};
export const wearing=(s,k)=>s.shop.use[k];
export function buyLook(s,k,id){const x=LOOKS[k]?.[1][id];if(!x||x.road||hasLook(s,k,id)||s.gems<x.p)return null;return{...s,gems:s.gems-x.p,shop:{...s.shop,own:[...s.shop.own,k+':'+id],use:{...s.shop.use,[k]:id}}}}
export const useLook=(s,k,id)=>hasLook(s,k,id)?{...s,shop:{...s.shop,use:{...s.shop.use,[k]:id}}}:null;
// ---------- the Traveller's Road: four weeks, thirty steps, one free row and one paid row. Stamina used in won fights moves you along ----------
export const ROAD_DAYS=28,ROAD_STEP=40,ROAD_LEN=30;
const cyc=(l,i)=>l[i%l.length];
export const ROAD=Array.from({length:ROAD_LEN},(_,i)=>{const n=i+1,big=n%10===0,mid=n%5===0;return{n,at:n*ROAD_STEP,free:big?{gems:300}:mid?{gems:150}:cyc([{dust:60},{ore:25},{tea:1},{dust:80}],i),paid:n===ROAD_LEN?{gems:800,shards:200,look:'ring:road'}:big?{gems:500,brew:1}:mid?{gems:250,tok:5}:cyc([{gems:60,dust:100},{ore:80},{gems:60,tea:1},{shards:20,dust:100}],i)}});
export const seasonOf=day=>Math.floor((day+3)/ROAD_DAYS),seasonLeft=day=>ROAD_DAYS-((day+3)%ROAD_DAYS+ROAD_DAYS)%ROAD_DAYS;
const freshRoad=(w=0)=>({s:w,p:0,f:0,q:0,prem:0});
// a clock turned back never starts a season again
export const roadNow=(s,day)=>s.road.s>=seasonOf(day)?s.road:freshRoad(seasonOf(day));
export const roadStep=r=>Math.min(ROAD_LEN,Math.floor(r.p/ROAD_STEP));
export const roadWalk=(s,n,day)=>{const r=roadNow(s,day);return{...s,road:{...r,p:Math.min(ROAD_LEN*ROAD_STEP,r.p+n)}}};
export const roadReady=(s,day)=>{const r=roadNow(s,day),k=roadStep(r);return r.f<k||!!r.prem&&r.q<k};
// takes everything that is waiting. The paid row also pays for the steps walked before it was bought
export function takeRoad(s,day){if(!roadReady(s,day))return null;const r=roadNow(s,day),k=roadStep(r),l=[...ROAD.slice(r.f,k).map(x=>x.free),...(r.prem?ROAD.slice(r.q,k).map(x=>x.paid):[])],g={},looks=[];for(const x of l)for(const y in x)y==='look'?looks.push(x[y]):g[y]=(g[y]||0)+x[y];const n=giveAll(s,g);return{g,looks,save:{...n,road:{...r,f:k,q:r.prem?k:r.q},shop:{...n.shop,own:[...n.shop.own,...looks.filter(x=>!n.shop.own.includes(x))]}}}}
export const roadWorth=()=>ROAD.reduce((a,x)=>a+(x.paid.gems||0),0);
// ---------- saving ----------
export const freshShop=()=>({shop:{day:0,wk:0,dn:{},wn:{},first:[],log:[],cap:0,own:[],use:{ring:'gold',cut:'white',song:'tracks'}},road:freshRoad()});
const i0=(v,b=1e9)=>Number.isFinite(v)?Math.min(b,Math.max(0,Math.floor(v))):0;
export function cleanShop(s,o){const a=freshShop(),h=o.shop||{},c=a.shop,arr=x=>Array.isArray(x)?x:[],uniq=(l,ok)=>arr(l).filter((x,i,q)=>typeof x==='string'&&ok(x)&&q.indexOf(x)===i);c.day=i0(h.day);c.wk=i0(h.wk);for(const k of['dn','wn'])for(const id of[...MARKET.map(m=>m.id),...Object.keys(SKU)])if(i0(h[k]?.[id]))c[k][id]=i0(h[k][id],99);c.first=uniq(h.first,x=>!!SKU[x]);c.cap=CAPS.includes(h.cap)?h.cap:0;c.own=uniq(h.own,x=>{const[k,id]=x.split(':');return!!LOOKS[k]?.[1][id]});
  c.log=arr(h.log).filter(l=>l&&SKU[l.id]).slice(0,RLOG).map(l=>({id:l.id,p:i0(l.p,1e6),t:i0(l.t,9e15),test:1}));s.shop=c;for(const k in LOOKS)if(typeof h.use?.[k]==='string'&&hasLook(s,k,h.use[k]))c.use[k]=h.use[k];
  const r=o.road||{};s.road={s:i0(r.s),p:i0(r.p,ROAD_LEN*ROAD_STEP),f:i0(r.f,ROAD_LEN),q:i0(r.q,ROAD_LEN),prem:r.prem?1:0};return s}
export const sellable=g=>Object.keys(g).every(k=>GOODS.includes(k));
