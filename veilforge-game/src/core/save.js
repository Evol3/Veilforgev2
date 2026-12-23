// Everything the player owns, as plain JSON. Storage is passed in, so tests need no browser.
import {byId,HERO,STAGES,UNITS} from './data.js';
import {WMAX,WCOST,SPARK,wById,wPullOne,freshW,featured,addWeapon,canHold,drop,DROPS} from './weapons.js';
import {synById} from './synergy.js';
import {STORY_LEN,SCENES,STORY_V,NAME} from './story.js';
import {freshEv,cleanEv} from './events.js';
import {TOWER_LEN} from './tower.js';
import {freshLife,cleanLife} from './life.js';
import {cleanCards,addCard,bonusCards,STARTER} from './cards.js';
import {cleanHabits,freshOpt} from './habits.js';
import {freshGear,cleanGear} from './gear.js';
import {freshMarks,cleanMarks} from './marks.js';
import {freshShop,cleanShop} from './shop.js';
import {freshMe,cleanMe} from './profile.js';
import {freshTrail,cleanTrail} from './trail.js';
import {freshBond,cleanBond} from './bond.js';
import {freshFair,cleanFair} from './fair.js';
import {freshRun,cleanRun} from './run.js';
import {BANNERS,COST,DUPE,PRICE,HEAD,LIMITED,isLive,freshPity,pull,hints,makeRng} from './gacha.js';
export const KEY='veilforge.v4',OLD_KEY='veilforge.v3',LOG_MAX=200,LV_MAX=40,STAR_MAX=5;
// letters, spaces, hyphens and apostrophes of any language, up to 14 each. null means the player hasn't chosen yet
const nm_=(x,d)=>(typeof x==='string'?x:'').replace(/[^\p{L}\p{M}\p{N} .’'-]/gu,'').trim().slice(0,14)||d;
export const cleanName=n=>n&&typeof n==='object'?{g:nm_(n.g,NAME.g),f:nm_(n.f,NAME.f)}:null;
// A new player meets the menus one at a time. The number is how many story parts have to be finished first. Saves from before 0.27.1 have no gate, so nothing closes on them
export const OPENS={party:3,roster:3,shop:3,summon:4,stages:7,events:8,fair:8,rift:8,weapons:10};
export const isOpen=(s,k)=>!s.gate||!(k in OPENS)||s.story.at>=OPENS[k];
export const fresh=()=>({v:4,gate:true,gems:2000,shards:0,dust:0,ev:freshEv(),units:{[HERO]:{lv:1,xp:0,star:0,n:1}},squad:[HERO],pity:{limited:freshPity(),standard:freshPity()},log:[],pulls:0,cleared:0,daily:0,seed:null,rng:null,sound:true,ore:0,w:{},eq:{},wp:freshW(),tok:0,wlog:[],wild:null,name:null,tower:0,cards:Object.fromEntries(STARTER.map(id=>[id,{lv:1,n:1}])),deck:{},gifts:0,patrol:0,team:0,teams:[[],[],[]],opt:freshOpt(),gear:freshGear(),relic:0,...freshMarks(),...freshShop(),...freshLife(),...freshMe(),...freshTrail(),...freshBond(),...freshFair(),...freshRun(),story:{v:STORY_V,at:0,seen:0,due:null,pick:{}}});
// v3 saves keep everything. Weapons, synergies and the story start fresh on top of them
export const migrate=o=>o&&typeof o==='object'&&o.v===3?{...o,v:4}:o;
const int=(v,d,a=0,b=1e9)=>Number.isFinite(v)?Math.min(b,Math.max(a,Math.floor(v))):d;
export function clean(o){o=migrate(o);const s=fresh();if(!o||typeof o!=='object'||o.v!==4)return s;for(const k of['gems','shards','dust','pulls','daily'])s[k]=int(o[k],s[k]);s.cleared=int(o.cleared,0,0,STAGES.length);s.sound=o.sound!==false;s.ev=cleanEv(o.ev);
  for(const id in o.units||{})if(UNITS.some(u=>u.id===id)){const u=o.units[id]||{};s.units[id]={lv:int(u.lv,1,1,LV_MAX),xp:int(u.xp,0),star:int(u.star,0,0,STAR_MAX),n:int(u.n,1,1)}}
  s.squad=(Array.isArray(o.squad)?o.squad:[]).filter((x,i,a)=>s.units[x]&&a.indexOf(x)===i).slice(0,5);if(!s.squad.length)s.squad=[HERO];
  // before banners took turns there was one, called moonhunt. Its pity carries over, and a promised UR is worth half the way to the next
  for(const b of['limited','standard']){const p=o.pity?.[b]||(b==='limited'&&o.pity?.moonhunt);if(p)s.pity[b]={pity:int(p.pity,0,0,59),head:b==='limited'?int(p.head,p.sure?.UR===true?HEAD/2:int(p.pity,0,0,59),0,HEAD-1):0,sure:p.sure===true||p.sure?.SSR===true}}
  s.log=(Array.isArray(o.log)?o.log:[]).filter(l=>l&&byId[l.id]&&BANNERS[l.b]).slice(0,LOG_MAX).map(l=>({id:l.id,b:l.b,n:int(l.n,0),at:int(l.at,1,1,60),t:int(l.t,0,0,9e15),flip:['sure','won','lost'].includes(l.flip)?l.flip:null}));
  s.ore=int(o.ore,0);s.tok=int(o.tok,0);if(o.wp)s.wp={pity:int(o.wp.pity,0,0,49),sure:o.wp.sure===true};for(const id in o.w||{})if(wById[id])s.w[id]={lv:int(o.w[id]?.lv,1,1,WMAX),n:int(o.w[id]?.n,1,1)};for(const id in o.eq||{})if(s.units[id]&&canHold(s,id,o.eq[id])&&!Object.values(s.eq).includes(o.eq[id]))s.eq[id]=o.eq[id];
  s.wlog=(Array.isArray(o.wlog)?o.wlog:[]).filter(l=>l&&wById[l.id]).slice(0,LOG_MAX).map(l=>({id:l.id,n:int(l.n,0),at:int(l.at,1,1,50),t:int(l.t,0,0,9e15),flip:['sure','won','lost'].includes(l.flip)?l.flip:null}));s.wild=synById[o.wild]?o.wild:null;s.tower=int(o.tower,0,0,TOWER_LEN);cleanHabits(s,o);
  // A rewritten story gets a new STORY_V. Players start reading it from the beginning and keep everything they own
  if(o.story&&int(o.story.v,1)===STORY_V){s.story.at=int(o.story.at,0,0,STORY_LEN);s.story.seen=int(o.story.seen,s.story.at,s.story.at,STORY_LEN);if(Number.isInteger(o.story.due)&&o.story.due>=0&&o.story.due<s.story.at)s.story.due=o.story.due;for(const k of['gift',...Object.keys(o.story.pick||{}).filter(k=>/^c\d+[a-z]*$/.test(k)).slice(0,60)])if(typeof o.story.pick?.[k]==='string')s.story.pick[k]=o.story.pick[k].slice(0,12)}else if(o.story?.pick?.gift)s.story.pick.gift='1';
  s.gate=o.gate===true;s.name=cleanName(o.name)
  cleanLife(s,o);cleanCards(s,o);cleanGear(s,o);cleanMarks(s,o);cleanShop(s,o);cleanTrail(s,o);cleanBond(s,o);cleanFair(s,o);cleanRun(s,o);cleanMe(s,o);
  if(typeof o.seed==='string'&&o.seed){s.seed=o.seed.slice(0,40);s.rng=int(o.rng,0,0,4294967295)}return s}
// The old save is read once and left where it is, so nothing is lost if something goes wrong
export function load(store){const read=k=>{try{return JSON.parse(store.getItem(k)||'null')}catch{return null}};return clean(read(KEY)||read(OLD_KEY))}
export function persist(store,s){try{store.setItem(KEY,JSON.stringify(s));return true}catch{return false}}
// Takes payment, rolls, converts duplicates and writes the log in one step. The animation only plays back what this returns.
export function doPull(s,bannerId,n,now=0,entropy=()=>Math.floor(Math.random()*4294967296),day=null){const b=BANNERS[bannerId],cost=COST[n];if(!b||!cost)return{error:'unknown'};if(day!=null&&!isLive(bannerId,day))return{error:'closed'};if(s.gems<cost)return{error:'gems',need:cost-s.gems};
  const rng=makeRng(s.seed!=null?s.rng:entropy()),r=pull(s.pity[b.pity],b,n,rng),h=hints(r.cards,rng,b),next={...s,gems:s.gems-cost,units:{...s.units},pity:{...s.pity,[b.pity]:r.st},pulls:s.pulls+n};if(s.seed!=null)next.rng=rng.state();
  const cards=r.cards.map((c,i)=>{const own=next.units[c.id];let shards=0;if(own){shards=DUPE[c.rarity];next.shards+=shards;next.units[c.id]={...own,n:own.n+1}}else next.units[c.id]={lv:1,xp:0,star:0,n:1};return{...c,isNew:!own,shards,no:s.pulls+i+1}});
  next.log=[...cards.map(c=>({id:c.id,b:bannerId,n:c.no,at:c.at,t:now,flip:c.flip})).reverse(),...s.log].slice(0,LOG_MAX);
  for(const c of cards)if(c.isNew&&next.squad.length<5)next.squad=[...next.squad,c.id];let sv=next;const extra=[];for(const id of bonusCards(n,rng,sv.units)){const a=addCard(sv,id);sv=a.save;extra.push({id,lv:a.lv,isNew:a.isNew,ore:a.ore})}if(s.seed!=null)sv={...sv,rng:rng.state()};return{save:sv,cards,hints:h,extra}}
export const starCost=(id,star)=>DUPE[byId[id].rarity]*(star+1)*2;
export const trainCost=lv=>10+lv*6;
export function train(s,id){const u=s.units[id];if(!u||u.lv>=LV_MAX)return null;const c=trainCost(u.lv);if(s.dust<c)return null;return{...s,dust:s.dust-c,units:{...s.units,[id]:{...u,lv:u.lv+1}}}}
export function buyUnit(s,id){if(byId[id].raid||LIMITED.includes(id))return null;const p=PRICE[byId[id].rarity];if(s.units[id]||s.shards<p)return null;return{...s,shards:s.shards-p,units:{...s.units,[id]:{lv:1,xp:0,star:0,n:1}}}}
export function ascend(s,id){const u=s.units[id];if(!u||u.star>=STAR_MAX)return null;const c=starCost(id,u.star);if(s.shards<c)return null;return{...s,shards:s.shards-c,units:{...s.units,[id]:{...u,star:u.star+1}}}}
export const xpNext=lv=>30+lv*12;
export function addXp(u,n){let{lv,xp}=u;xp+=n;while(lv<LV_MAX&&xp>=xpNext(lv)){xp-=xpNext(lv);lv++}return{...u,lv,xp:lv>=LV_MAX?0:xp}}
// weapon pulls use their own pity and never touch the fighter banners
export function pullWeapon(s,n,now=0,entropy=()=>Math.floor(Math.random()*4294967296)){const cost=WCOST[n];if(!cost)return{error:'unknown'};if(s.gems<cost)return{error:'gems',need:cost-s.gems};const rng=makeRng(s.seed!=null?s.rng:entropy());let next={...s,gems:s.gems-cost,tok:s.tok+n},st=s.wp;const cards=[],base=s.wlog[0]?.n||0;for(let i=0;i<n;i++){const r=wPullOne(st,rng);st=r.st;const a=addWeapon(next,r.card.id);next=a.save;cards.push({...r.card,isNew:a.isNew,lv:a.lv,ore:a.ore,no:base+i+1})}next.wp=st;if(s.seed!=null)next.rng=rng.state();next.wlog=[...cards.map(c=>({id:c.id,n:c.no,at:c.at,t:now,flip:c.flip})).reverse(),...s.wlog].slice(0,LOG_MAX);return{save:next,cards}}
export function spark(s){if(s.tok<SPARK)return null;const a=addWeapon({...s,tok:s.tok-SPARK},featured());return{...a}}
// what a won fight leaves behind: ore every time, a weapon some of the time
export function loot(s,kind,rng,chance=1){const ore={easy:12,mid:26,hard:45,boss:40}[kind];let n={...s,ore:s.ore+ore},got=null;if(rng()<chance){const id=drop(kind,rng),a=addWeapon(n,id);n=a.save;got={id,...a,save:undefined}}return{save:n,ore,got}}
export function winStage(s,i){const st=STAGES[i],first=s.cleared<=i,gems=first?st.gems:st.repeat,units={...s.units};for(const id of s.squad)units[id]=addXp(units[id],st.xp);return{save:{...s,gems:s.gems+gems,units,cleared:Math.max(s.cleared,i+1)},gems,first,xp:st.xp}}
// the story: first wins pay gems and a weapon, replays pay a little experience
export const storyOpen=(s,i)=>i<=s.story.at&&i<STORY_LEN;
export function winScene(s,i,rng){const b=SCENES[i],first=i===s.story.at,units={...s.units},xp=first?b.xp:Math.round(b.xp*.4);for(const id of s.squad)units[id]=addXp(units[id],xp);const l=loot({...s,units,gems:s.gems+(first?b.gems:0),story:first?{...s.story,at:i+1,due:i,seen:Math.max(s.story.seen,i+1)}:s.story},b.boss?'boss':b.ch<4?'easy':b.ch<8?'mid':'hard',rng,first?(b.boss?1:.45):.1);return{...l,gems:first?b.gems:0,first,xp}}
// a part with no fight pays once, for reading it
export function readScene(s,i){const b=SCENES[i],first=i===s.story.at;if(!b?.read||i>s.story.at)return null;if(!first)return{save:s,first,gems:0,xp:0};const units={...s.units};for(const id of s.squad)units[id]=addXp(units[id],b.xp);return{save:{...s,units,gems:s.gems+b.gems,story:{...s.story,at:i+1,seen:Math.max(s.story.seen,i+1)}},first,gems:b.gems,xp:b.xp}}
// due is a won fight whose closing scene has not been read to its end yet
export const sceneDone=s=>({...s,story:{...s.story,due:null}});
export const pickStory=(s,key,v)=>({...s,story:{...s.story,pick:{...s.story.pick,[key]:v}}});
