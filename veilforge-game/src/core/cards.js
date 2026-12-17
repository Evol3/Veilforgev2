// Ability cards. A fighter holds up to four, one in each slot:
//   tech   a new move, which joins their hand in battle
//   skill  makes their first attacking skill stronger (or their first skill, if none of them attack)
//   ult    makes their ultimate stronger
//   pas    one more passive
// Numbers are for level 1. Every level above that adds STEP to the strength, to the chances and to the healing. x is the effect that is drawn on top of the move
import {byId} from './data.js';
import {kitOf,tell,tellP} from './kits.js';
export const SLOTS={tech:['Technique','A new move'],skill:['Skill','Stronger skill'],ult:['Ultimate','Stronger ultimate'],pas:['Passive','Always on']};
export const SLOT_LV={skill:1,pas:5,tech:10,ult:15},CMAX=5,STEP=.08;
const cmv=(n,o)=>({n,on:'one',hits:1,m:0,cd:3,...o});
// mod: m is extra strength, hits are extra hits, the rest is added as it is. help is used instead when the skill doesn't attack
const CARDL=[
['quick-draw','tech','R','Quick Draw','sword-slash-arc',{mv:{m:1.7}}],
['field-dressing','tech','R','Field Dressing','heal-sparkle',{mv:{on:'none',heal:.11}}],
['ember-wake','tech','SR','Ember Wake','fire-burst',{mv:{on:'all',m:1,fx:[['burn',2,.7]],cd:4}}],
['rime-lance','tech','SR','Rime Lance','ice-shard-burst',{mv:{m:1.75,pierce:.3,fx:[['slow',2,1]]}}],
['skyfall','tech','SR','Skyfall','lightning-strike',{mv:{on:'all',m:1,fx:[['stun',1,.2]],cd:4}}],
['verdict-ray','tech','SSR','Verdict Ray','radiant-beam',{mv:{m:3,pierce:.5,cd:4}}],
['sanctuary','tech','SSR','Sanctuary','holy-pillar',{mv:{on:'none',heal:.16,sqShield:.12,clean:1,cd:4}}],
['rift-devourer','tech','UR','Rift Devourer','void-rift',{mv:{on:'all',m:1.5,drain:.3,fx:[['mark',2,.7]],cd:4}}],
['sharp-edge','skill','R','Sharp Edge','double-x-slash',{mod:{m:.15},help:{heal:.02}}],
['kindling','skill','R','Kindling','fire-burst',{mod:{m:.05,fx:[['burn',2,.6]]},help:{self:[['power',1]]}}],
['cold-grip','skill','R','Cold Grip','ice-shard-burst',{mod:{m:.05,fx:[['slow',2,.7]]},help:{sqShield:.03}}],
['thornbound','skill','SR','Thornbound','nature-thorn-bloom',{mod:{m:.08,fx:[['poison',2,.9]]},help:{sq:[['regen',1]]}}],
['echoing-strike','skill','SR','Echoing Strike','heavy-crescent-slash',{mod:{m:-.28,hits:1},help:{heal:.04}}],
['thunderclap','skill','SSR','Thunderclap','lightning-strike',{mod:{m:.15,fx:[['stun',1,.3]]},help:{sq:[['haste',2]]}}],
['thirst','skill','SSR','Thirst','debuff-curse',{mod:{m:.2,drain:.35},help:{heal:.06}}],
['heavens-judgement','skill','UR','Heaven’s Judgement','holy-pillar',{mod:{m:.35,pierce:.3,fx:[['crack',2,.6]]},help:{heal:.05,sqShield:.08,sq:[['guard',1]]}}],
['lingering-flame','ult','R','Lingering Flame','fire-burst',{mod:{m:.05,fx:[['burn',3,1]]}}],
['kind-ending','ult','SR','Kind Ending','heal-sparkle',{mod:{m:.05,heal:.1}}],
['winters-mark','ult','SR','Winter’s Mark','ice-shard-burst',{mod:{m:.1,fx:[['slow',2,1]]}}],
['second-sun','ult','SSR','Second Sun','holy-pillar',{mod:{m:.22}}],
['storm-crown','ult','SSR','Storm Crown','lightning-strike',{mod:{m:.12,fx:[['stun',1,.3]]}}],
['worlds-end','ult','UR','World’s End','void-rift',{mod:{m:.3,pierce:.2,fx:[['mark',2,1]]}}],
['steady-breath','pas','R','Steady Breath','buff-power-up',{p:{on:'start',shield:.08}}],
['keen-eye','pas','R','Keen Eye','critical-hit-flash',{p:{on:'crit',up:.06}}],
['second-wind','pas','SR','Second Wind','heal-sparkle',{p:{on:'low',self:[['regen',3]]}}],
['battle-rhythm','pas','SR','Battle Rhythm','hit-spark',{p:{on:'perfect',en:7}}],
['hunters-patience','pas','SSR','Hunter’s Patience','double-x-slash',{p:{on:'fresh',up:.2}}],
['spite','pas','SSR','Spite','guard-break',{p:{on:'counter',m:.6}}],
['phoenix-feather','pas','UR','Phoenix Feather','fire-burst',{p:{on:'last',hp:.25}}]];
export const CARDS=CARDL.map(([id,k,r,n,x,o])=>({id,k,r,n,x,...o})),cardById=Object.fromEntries(CARDS.map(c=>[c.id,c]));
// the first four, so that every player can try each slot
export const STARTER=['quick-draw','kindling','lingering-flame','steady-breath'];
const upc=(v,q)=>v==null?v:v*q,capc=c=>Math.min(1,Math.round(c*100)/100),finec=v=>Math.round(v*1000)/1000;
const fxs=(a=[],b=[],q=1)=>{const o=a.map(f=>[...f]);for(const[s,t,c]of b){const h=o.find(f=>f[0]===s),n=capc(c*q);if(h){h[1]=Math.max(h[1],t);h[2]=capc(1-(1-(h[2]??1))*(1-n))}else o.push([s,t,n])}return o};
const sts=(a=[],b=[])=>{const o=a.map(f=>[...f]);for(const[s,t]of b){const h=o.find(f=>f[0]===s);if(h)h[1]+=t;else o.push([s,t])}return o};
// a move with a card on it
export function boost(o,c,lv=1){const q=1+STEP*(lv-1),d=o.m||!c.help?c.mod:c.help,n={...o};if(d.m&&n.m)n.m=finec(n.m*(1+(d.m>0?d.m*q:d.m*(2-q))));if(d.hits&&n.m)n.hits=(n.hits||1)+d.hits;if(d.fx&&n.m)n.fx=fxs(n.fx,d.fx,q);for(const k of['drain','pierce','heal','shield','sqShield'])if(d[k])n[k]=finec((n[k]||0)+upc(d[k],q));if(n.pierce)n.pierce=Math.min(.9,n.pierce);for(const k of['self','sq'])if(d[k])n[k]=sts(n[k],d[k]);return n}
const techMv=(c,lv)=>{const q=1+STEP*(lv-1),o=cmv(c.n,c.mv);return{...o,m:finec(o.m*q),...(o.heal?{heal:finec(o.heal*q)}:{}),...(o.sqShield?{sqShield:finec(o.sqShield*q)}:{}),...(o.drain?{drain:finec(o.drain*q)}:{}),...(o.fx?{fx:o.fx.map(([s,t,k])=>[s,t,capc(k*q)])}:{})}};
const pasOf=(c,lv)=>{const q=1+STEP*(lv-1),p={n:c.n,...c.p};for(const k of['up','shield','m','hp','en'])if(p[k])p[k]=k==='en'?Math.round(p[k]*q):finec(p[k]*q);return p};
export const firstHit=k=>Math.max(0,k.s.findIndex(o=>o.m));
// a fighter's kit with their cards on it. on says which card changed which move: {s0:id, ult:id, s2:id}
export function kitWith(id,cards){const base=kitOf(id);if(!cards?.length)return base;const k={...base,s:base.s.slice(),p:base.p.slice(),u:base.u,on:{}};for(const{id:cid,lv}of cards){const c=cardById[cid];if(!c)continue;if(c.k==='skill'){const i=firstHit(base);k.s[i]=boost(k.s[i],c,lv);k.on['s'+i]=cid}else if(c.k==='ult'){k.u=boost(k.u,c,lv);k.on.ult=cid}else if(c.k==='pas')k.p.push(pasOf(c,lv));else{k.on['s'+k.s.length]=cid;k.s.push(techMv(c,lv))}}return k}
// ---------- what a player owns ----------
export const cardLv=(s,id)=>s.cards[id]?.lv||0;
export const openSlot=(s,u,k)=>(s.units[u]?.lv||0)>=SLOT_LV[k];
// the cards a fighter has on: [{id, lv}]
export const deckOf=(s,u)=>Object.keys(SLOTS).filter(k=>openSlot(s,u,k)&&s.deck[u]?.[k]&&cardLv(s,s.deck[u][k])).map(k=>({id:s.deck[u][k],lv:cardLv(s,s.deck[u][k])}));
export const holderOf=(s,id)=>Object.keys(s.deck).find(u=>Object.values(s.deck[u]).includes(id))||null;
// one card serves one fighter. Putting it on somebody takes it from whoever had it. null takes the slot's card off
export function setCard(s,u,k,id){if(!s.units[u]||!openSlot(s,u,k)||id&&(!cardLv(s,id)||cardById[id].k!==k))return null;const deck={};for(const x in s.deck){const d={...s.deck[x]};if(id)for(const y in d)if(d[y]===id)delete d[y];if(Object.keys(d).length)deck[x]=d}const d={...deck[u]};if(id)d[k]=id;else delete d[k];if(Object.keys(d).length)deck[u]=d;else delete deck[u];return{...s,deck}}
// every copy after the first is a level. Copies of a full card turn into ore
export const CARD_ORE={R:10,SR:25,SSR:70,UR:160};
export function addCard(s,id){const h=s.cards[id],n=(h?.n||0)+1;if(h?.lv>=CMAX)return{save:{...s,ore:s.ore+CARD_ORE[cardById[id].r],cards:{...s.cards,[id]:{lv:CMAX,n}}},lv:CMAX,isNew:false,ore:CARD_ORE[cardById[id].r]};const lv=(h?.lv||0)+1;return{save:{...s,cards:{...s.cards,[id]:{lv,n}}},lv,isNew:!h,ore:0}}
export const CRATES={R:.55,SR:.32,SSR:.11,UR:.02};
export function drawCard(rng,rates=CRATES){let x=rng(),r='R';for(const k of['UR','SSR','SR'])if((x-=rates[k])<0){r=k;break}const l=CARDS.filter(c=>c.r===r);return l[Math.floor(rng()*l.length)].id}
// cards come on top of the fighters of a summon and never instead of one: two with ten, and one in five singles
export const bonusCards=(n,rng)=>n>=10?[drawCard(rng),drawCard(rng)]:rng()<.2?[drawCard(rng)]:[];
export function cleanCards(s,o){const c={},d={};if(o.cards&&typeof o.cards==='object')for(const id in o.cards)if(cardById[id]){const n=Math.max(1,Math.floor(+o.cards[id]?.n||1)),lv=Math.max(1,Math.min(CMAX,Math.floor(+o.cards[id]?.lv||1)));c[id]={lv,n}}s.cards=o.cards&&typeof o.cards==='object'?c:Object.fromEntries(STARTER.map(id=>[id,{lv:1,n:1}]));const used=new Set();for(const u in o.deck||{})if(s.units[u])for(const k in SLOTS){const id=o.deck[u]?.[k];if(id&&s.cards[id]&&cardById[id].k===k&&!used.has(id)){used.add(id);(d[u]||={})[k]=id}}s.deck=d}
// in words, from the same numbers
export function tellCard(id,lv=1,unit=null){const c=cardById[id];if(c.k==='tech')return tell(techMv(c,lv));if(c.k==='pas')return tellP(pasOf(c,lv));const q=1+STEP*(lv-1),d=unit&&c.k==='skill'&&!kitOf(unit).s[firstHit(kitOf(unit))].m?c.help:c.mod,a=[];if(d.hits)a.push(`One more hit, each ${Math.round(-d.m*(2-q)*100)}% lighter`);else if(d.m)a.push(`${Math.round(d.m*q*100)}% more damage`);const r={...d};delete r.m;delete r.hits;if(r.fx)r.fx=r.fx.map(([s,t,k])=>[s,t,capc(k*q)]);for(const k of['drain','pierce','heal','sqShield'])if(r[k])r[k]=finec(r[k]*q);if(Object.keys(r).length){if(r.pierce){a.push(`ignores ${Math.round(r.pierce*100)}% of defence`);delete r.pierce}if(Object.keys(r).length)a.push(tell(r).replace(/^./,x=>a.length?x.toLowerCase():x))}const t=a.join(', ');return t[0].toUpperCase()+t.slice(1)}
export const cardPower=l=>l.reduce((a,{id,lv})=>a+({R:60,SR:110,SSR:180,UR:280})[cardById[id].r]*(1+.12*(lv-1)),0);
