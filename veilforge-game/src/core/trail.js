// The story map. Every chapter is a road of fifteen story nodes, with ten side nodes on lanes beside it: caches, supplies, guards, a trader, a meeting and a hidden hoard.
// Story nodes are passed once. Side nodes fill up again every day, and that is what stamina and coins are for. This file holds the rules and every number; src/view/trail.js draws it.
import {ARMIES} from './data.js';
import {CHAPTERS,SCENES,CH_ARMY} from './story.js';
import {payIn,giveAll} from './life.js';
import {byId} from './data.js';
import {makeRng} from './gacha.js';
export const TR_ST=3,TR_FIGHT=5,TR_FREE=1,TR_GEMS=[60,25],TR_MEET=30;
export const TR_KIND={coin:'Coin cache',item:'Supplies',guard:'Guard post',gem:'Hidden hoard',shop:'Travelling trader',meet:'Someone is waiting'};
// side nodes sit beside these story nodes. 6 is only reached past a guard
const LANE=[1,2,3,5,6,7,9,10,11,13],TOP=[1,2,3,9,10,11];
const rot=(l,n)=>l.map((_,i)=>l[(i+n)%l.length]);
const maps_={};
// {id,k,kind,x,y,to:[ids]} for each node of a chapter. s0 to s14 are the story, x1 to x13 the side nodes. x is in steps along the road, y from -1 (top lane) to 1
export function trailOf(ch){if(maps_[ch])return maps_[ch];const c=CHAPTERS[ch-1],up=ch%2?1:-1,l=[],free=rot(['coin','item','meet','coin','shop','item','coin'],(ch-1)*2%7),at={5:'guard',6:'gem',7:'guard'};let q=0;for(const k of LANE)at[k]??=free[q++];
  for(let k=0;k<c.size;k++){const side=LANE.includes(k)?(TOP.includes(k)?1:-1)*up:0;l.push({id:'s'+k,k,i:c.from+k,kind:'story',x:k,y:side?side*.22:Math.sin(k*1.3+ch)*.2,to:[]})}
  for(const k of LANE)if(k<c.size)l.push({id:'x'+k,k,kind:at[k],x:k,y:(TOP.includes(k)?-1:1)*up,to:[]});
  const N=Object.fromEntries(l.map(n=>[n.id,n])),tie=(a,b)=>{if(N[a]&&N[b]){N[a].to.push(b);N[b].to.push(a)}};
  for(let k=0;k<c.size-1;k++)tie('s'+k,'s'+(k+1));for(const[a,b]of[['x1','x2'],['x2','x3'],['x5','x6'],['x6','x7'],['x9','x10'],['x10','x11']])tie(a,b);
  for(const[k,a]of[[1,0],[3,4],[5,4],[7,8],[9,8],[11,12],[13,12],[13,14]])tie('x'+k,'s'+a);
  return maps_[ch]=N}
export const freshTrail=()=>({coins:0,sk:{},trail:{day:0,at:{},done:[],roam:{},tea:0,met:[],gem:[],swept:[]}});
const key=(ch,id)=>ch+id;
// a new day fills the side nodes again
export const rollTrail=(s,day)=>s.trail.day>=day?s:{...s,trail:{...s.trail,day,done:[],roam:{},tea:0,swept:[]}};
export const trailOpen=(s,ch)=>CHAPTERS[ch-1]?.from<=s.story.at;
export const passed=(s,ch,id)=>{const n=trailOf(ch)[id];return n.kind==='story'?n.i<s.story.at:n.kind==='shop'||s.trail.done.includes(key(ch,id))};
export function trailAt(s,ch){const N=trailOf(ch),a=s.trail.at[ch];if(N[a]&&(passed(s,ch,a)||N[a].i===s.story.at||N[a].kind!=='story'))return a;const c=CHAPTERS[ch-1];return's'+Math.max(0,Math.min(c.size-1,s.story.at-c.from))}
// the shortest way to a node, walking only over nodes that are already passed. null when there is none
export function pathTo(s,ch,to){const N=trailOf(ch),from=trailAt(s,ch);if(!N[to]||N[to].kind==='story'&&N[to].i>s.story.at)return null;if(from===to)return[];const was={[from]:null},q=[from];while(q.length){const a=q.shift();for(const b of N[a].to){if(b in was)continue;was[b]=a;if(b===to){const l=[];for(let x=b;x!==from;x=was[x])l.unshift(x);return l}if(passed(s,ch,b))q.push(b)}}return null}
export const moveTo=(s,ch,id)=>({...s,trail:{...s.trail,at:{...s.trail.at,[ch]:id}}});
export const nodeCost=(s,ch,id)=>{const k=trailOf(ch)[id]?.kind;return passed(s,ch,id)||k==='story'||k==='shop'||k==='meet'&&!s.trail.met.includes(ch)?0:ch<=TR_FREE?0:k==='guard'?TR_FIGHT:TR_ST};
// ---------- what a node gives ----------
const first=(s,ch)=>!s.trail.gem.includes(ch);
export function nodeGift(s,ch,id,day){const n=trailOf(ch)[id],r=makeRng(day*97+ch*13+n.k),up=1+ch*.2,c=v=>Math.round(v*up*(.9+r()*.2)/5)*5;
  if(n.kind==='coin'||n.kind==='meet')return{coins:c(70)};if(n.kind==='guard')return{coins:c(120)};
  if(n.kind==='item'){const x=r();return x<.45?{dust:c(45)}:x<.85?{ore:c(18)}:{shards:c(8)}}
  if(n.kind==='gem')return first(s,ch)?{gems:TR_GEMS[0],coins:c(100)}:(day+ch)%3===0?{gems:TR_GEMS[1],coins:c(100)}:{coins:c(160)};return{}}
export const SWEEP=ch=>({coins:150+ch*30,dust:40+ch*8,gems:10});
export const sideNodes=ch=>Object.values(trailOf(ch)).filter(n=>n.kind!=='story'&&n.kind!=='shop');
export const sideDone=(s,ch)=>sideNodes(ch).filter(n=>passed(s,ch,n.id)).length;
// marks a side node as done and hands over what is in it. The last one of the day also pays the sweep
export function clearNode(s,ch,id,day,extra){if(passed(s,ch,id))return null;const n=trailOf(ch)[id],g=extra||nodeGift(s,ch,id,day);let o=giveAll(s,g),t={...o.trail,done:[...o.trail.done,key(ch,id)]};if(n.kind==='gem'&&first(s,ch))t.gem=[...t.gem,ch];if(n.kind==='meet'&&!t.met.includes(ch))t.met=[...t.met,ch];o={...o,trail:t};
  let sweep=null;if(!t.swept.includes(ch)&&sideDone(o,ch)===sideNodes(ch).length){sweep=SWEEP(ch);o=giveAll(o,sweep);o={...o,trail:{...o.trail,swept:[...o.trail.swept,ch]}}}return{save:o,g,sweep}}
// opening a cache takes stamina, and counts for the week and the festival like a fight does
export function openNode(s,ch,id,now,day){const n=trailOf(ch)[id];if(!['coin','item','gem','meet'].includes(n?.kind)||n.kind==='meet'&&!s.trail.met.includes(ch))return null;const c=nodeCost(s,ch,id),p=payIn(s,c,now);if(!p)return null;const r=clearNode({...p,hold:0,wk:{...p.wk,st:p.wk.st+c},fest:{...p.fest,p:p.fest.p+c}},ch,id,day);return r&&{...r,cost:c}}
// a meeting pays its gift once, with gems on top. After that somebody just leaves coins there
export const meetGift=(ch,pick)=>({gems:TR_MEET,...(pick==='1'?{coins:200+ch*40}:{dust:100+ch*20})});
// ---------- fights ----------
const lvOf=ch=>{const c=CHAPTERS[ch-1],l=SCENES.slice(c.from,c.from+c.size).filter(b=>b.foes.length).map(b=>b.foes[0][1]);return Math.max(1,Math.round(l.reduce((a,b)=>a+b,0)/l.length))};
const SETS=[['foot','bolt','acol'],['wall','bolt','foot'],['serg','pike','skulk'],['pike','acol','wall']];
// id is a guard's node, or r for the patrol that walks the road
export function trailFight(ch,id,day){const a=ARMIES.find(x=>x.id===CH_ARMY[ch][(day+ch)%CH_ARMY[ch].length]),r=id==='r',n=r?0:trailOf(ch)[id].k,lv=lvOf(ch)+(r?1:0),set=r?['serg','brute','skulk']:SETS[(day+ch+n)%SETS.length];return{army:a.id,foes:set.map(j=>[byId[a.p+j]?a.p+j:a.p+'foot',lv]),opts:{seams:1,hp:(ch===1?.8:1.1+ch*.02)*(r?.68:1)}}}
export const patrolPay=ch=>({coins:Math.round(180*(1+ch*.2)/5)*5});
export const winPatrol=(s,ch)=>({...giveAll(s,patrolPay(ch)),trail:{...s.trail,roam:{...s.trail.roam,[ch]:'x'}}});
// ---------- the patrol: one enemy band that takes a step whenever you do ----------
// it comes out once there is some road to walk on, and goes home for the day when beaten
export function roamAt(s,ch){const r=s.trail.roam[ch],c=CHAPTERS[ch-1];if(r==='x'||s.story.at<c.from+5)return null;if(trailOf(ch)[r])return r;const top=Math.min(c.size-1,s.story.at-c.from-1),mid='s'+Math.floor(top/2);return trailAt(s,ch)===mid?'s'+top:mid}
// Writes down where the patrol stands. Until then its place depends on where you are, so pin it before anything moves
export function pinRoam(s,ch){const r=roamAt(s,ch);return!r||s.trail.roam[ch]===r?s:{...s,trail:{...s.trail,roam:{...s.trail.roam,[ch]:r}}}}
export function roamStep(s,ch,rng){const at=roamAt(s,ch);if(!at)return s;const l=trailOf(ch)[at].to.filter(b=>passed(s,ch,b));if(!l.length)return s;return{...s,trail:{...s.trail,roam:{...s.trail.roam,[ch]:l[Math.floor(rng()*l.length)]}}}}
// slipping past costs a few coins, and sends them to the far end of the road
export const slipCost=s=>Math.min(100,Math.floor(s.coins*.1));
// After you slip past, the patrol walks on for up to three places, never through you
export function awayPath(s,ch){const N=trailOf(ch),me=trailAt(s,ch),out=[];let at=roamAt(s,ch);const seen=new Set([me,at]);while(at&&out.length<3){const l=N[at].to.filter(b=>passed(s,ch,b)&&!seen.has(b));if(!l.length)break;const far=b=>Math.abs(N[b].x-N[me].x);at=l.reduce((a,b)=>far(b)>far(a)?b:a);seen.add(at);out.push(at)}return out}
export function slip(s,ch){const l=awayPath(s,ch);return{...s,coins:s.coins-slipCost(s),trail:{...s.trail,roam:{...s.trail.roam,[ch]:l.length?l[l.length-1]:roamAt(s,ch)}}}}
// ---------- the trader ----------
export const WARES=[{id:'tea',g:{tea:1},p:900,one:1},{id:'dust',g:{dust:150},p:300},{id:'ore',g:{ore:50},p:300},{id:'shards',g:{shards:20},p:700}];
export function buyWare(s,id){const w=WARES.find(x=>x.id===id);if(!w||s.coins<w.p||w.one&&s.trail.tea)return null;const o=giveAll({...s,coins:s.coins-w.p},w.g);return w.one?{...o,trail:{...o.trail,tea:1}}:o}
// ---------- skill levels: what coins are for ----------
export const SK_MAX=10,SK_NAMES=['Strike','Skills','Ultimate'];
const SK_RANK={R:1,SR:1.2,SSR:1.5,UR:1.8,LR:2.2};
export const skillsOf=(s,id)=>s.sk[id]||[1,1,1];
export const skillCap=lv=>Math.min(SK_MAX,1+Math.floor(lv/4));
export const skillCost=(id,lv)=>Math.round(60*lv*SK_RANK[byId[id].rarity]/5)*5;
export function raiseSkill(s,id,k){const u=s.units[id],l=skillsOf(s,id),c=skillCost(id,l[k]);if(!u||!(k in l)||l[k]>=skillCap(u.lv)||s.coins<c)return null;return{...s,coins:s.coins-c,sk:{...s.sk,[id]:l.map((v,i)=>v+(i===+k?1:0))}}}
// ---------- saving ----------
export function cleanTrail(s,o){const n=(v,d,a,b)=>Number.isFinite(v)?Math.min(b,Math.max(a,Math.floor(v))):d,chs=l=>(Array.isArray(l)?l:[]).filter((c,i,a)=>CHAPTERS[c-1]&&a.indexOf(c)===i),t=o.trail||{};s.coins=n(o.coins,0,0,1e9);
  for(const id in o.sk||{})if(s.units[id]&&Array.isArray(o.sk[id]))s.sk[id]=[0,1,2].map(i=>n(o.sk[id][i],1,1,SK_MAX));
  s.trail.day=n(t.day,0,0,1e6);s.trail.tea=t.tea?1:0;for(const k of['met','gem','swept'])s.trail[k]=chs(t[k]);for(const c of CHAPTERS){const N=trailOf(c.n);if(N[t.at?.[c.n]])s.trail.at[c.n]=t.at[c.n];const r=t.roam?.[c.n];if(r==='x'||N[r])s.trail.roam[c.n]=r}
  const ok=new Set(CHAPTERS.flatMap(c=>Object.keys(trailOf(c.n)).filter(i=>i[0]==='x').map(i=>key(c.n,i))));s.trail.done=(Array.isArray(t.done)?t.done:[]).filter((x,i,a)=>ok.has(x)&&a.indexOf(x)===i);return s}
