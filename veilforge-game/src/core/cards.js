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
['quick-draw','tech','R','Quick Draw','sword-slash-arc',{mv:{m:1.7,twist:{tip:1}}}],
['field-dressing','tech','R','Field Dressing','heal-sparkle',{mv:{on:'none',heal:.09,twist:{tend:.14}}}],
['ember-wake','tech','SR','Ember Wake','fire-burst',{mv:{on:'all',m:.85,fx:[['burn',2,.7]],cd:4,twist:{detonate:.45}}}],
['rime-lance','tech','SR','Rime Lance','ice-shard-burst',{mv:{m:1.75,pierce:.3,fx:[['slow',2,1]],twist:{bite:3}}}],
['skyfall','tech','SR','Skyfall','lightning-strike',{mv:{on:'rand',hits:5,m:.7,fx:[['stun',1,.12]],cd:4}}],
['verdict-ray','tech','SSR','Verdict Ray','radiant-beam',{mv:{m:2.1,pierce:.5,cd:4,twist:{allin:.35}}}],
['sanctuary','tech','SSR','Sanctuary','holy-pillar',{mv:{on:'none',heal:.14,sqShield:.1,clean:1,cd:4,twist:{raise:.25}}}],
['rift-devourer','tech','UR','Rift Devourer','void-rift',{mv:{on:'all',m:1.35,drain:.25,fx:[['mark',2,.7]],cd:4,twist:{sap:20}}}],
['sharp-edge','skill','R','Sharp Edge','double-x-slash',{mod:{m:.08},help:{heal:.02},twist:{ace:.35}}],
['kindling','skill','R','Kindling','fire-burst',{mod:{fx:[['burn',2,.6]]},help:{self:[['power',1]]},twist:{detonate:.25}}],
['cold-grip','skill','R','Cold Grip','ice-shard-burst',{mod:{m:.03,fx:[['slow',2,.7]]},help:{sqShield:.03},twist:{bite:1}}],
['thornbound','skill','SR','Thornbound','nature-thorn-bloom',{mod:{m:.04,fx:[['poison',2,.9]]},help:{sq:[['regen',1]]},twist:{spread:2}}],
['echoing-strike','skill','SR','Echoing Strike','heavy-crescent-slash',{mod:{m:-.28,hits:1},help:{heal:.04}}],
['thunderclap','skill','SSR','Thunderclap','lightning-strike',{mod:{m:.08,fx:[['stun',1,.2]]},help:{sq:[['haste',2]]},twist:{leap:.4}}],
['thirst','skill','SSR','Thirst','debuff-curse',{mod:{m:.1,drain:.35},help:{heal:.06},twist:{rage:.35}}],
['heavens-judgement','skill','UR','Heaven’s Judgement','holy-pillar',{mod:{m:.3,pierce:.3,fx:[['crack',2,.6]]},help:{heal:.05,sqShield:.08,sq:[['guard',1]]},twist:{cull:.12}}],
['lingering-flame','ult','R','Lingering Flame','fire-burst',{mod:{fx:[['burn',3,1]]},twist:{detonate:.4}}],
['kind-ending','ult','SR','Kind Ending','heal-sparkle',{mod:{heal:.06},twist:{cheer:8}}],
['winters-mark','ult','SR','Winter’s Mark','ice-shard-burst',{mod:{m:.05,fx:[['slow',2,1]]},twist:{bite:3}}],
['second-sun','ult','SSR','Second Sun','holy-pillar',{mod:{},twist:{again:.25}}],
['storm-crown','ult','SSR','Storm Crown','lightning-strike',{mod:{fx:[['stun',1,.3]]},twist:{leap:.6}}],
['worlds-end','ult','UR','World’s End','void-rift',{mod:{m:.2,pierce:.2,fx:[['mark',2,1]]},twist:{sap:20,encore:35}}],
['steady-breath','pas','R','Steady Breath','buff-power-up',{p:{on:'ward',p:.04}}],
['keen-eye','pas','R','Keen Eye','critical-hit-flash',{p:{on:'execute',up:.15}}],
['second-wind','pas','SR','Second Wind','heal-sparkle',{p:{on:'low',self:[['regen',3],['power',2]],en:40}}],
['battle-rhythm','pas','SR','Battle Rhythm','hit-spark',{p:{on:'link',en:5}}],
['hunters-patience','pas','SSR','Hunter’s Patience','double-x-slash',{p:{on:'echo',m:.4}}],
['spite','pas','SSR','Spite','guard-break',{p:{on:'counter',m:.6}}],
['phoenix-feather','pas','UR','Phoenix Feather','fire-burst',{p:{on:'last',hp:.4}}],
// signature cards: only their own fighter can hold one. They change how the ultimate looks (SIGSET in sigcards.js)
['blood-moon','ult','LR','Blood Moon','moonfall',{own:'nyxara',mod:{m:.2},twist:{again:.35}}],
['throne-of-cinders','ult','UR','Throne of Cinders','dragonwake',{own:'kael',mod:{m:.28},twist:{detonate:1.2}}],
['the-kept-page','ult','UR','The Kept Page','unwritten-end',{own:'seraphine',mod:{m:.25,heal:.08},twist:{revive:.4}}],
['my-own-name','ult','UR','My Own Name','star-chain',{own:'vorr',mod:{m:.36,fx:[['mark',2,1]],sq:[['guard',2]]},twist:{bite:6}}],
['thousand-petals','ult','UR','Thousand Petals','crimson-requiem',{own:'shirase',mod:{m:.3},twist:{cull:.2}}],
['last-parade','ult','UR','The Last Parade','ruby-lotus-severance',{own:'renka',mod:{m:.3,hits:2},twist:{encore:50}}],
['the-gate-closes','ult','UR','The Gate Closes','mute-hook',{own:'sable',mod:{m:.18,fx:[['mute',2,1]]},twist:{sparks:3}}],
['off-the-leash','ult','UR','Off the Leash','double-x-slash',{own:'ginka',mod:{m:.2,fx:[['crack',2,1]]},twist:{again:.3}}]];
// twist: the rule a card adds to its move, on top of numbers. Each one is played out in twist() and act() in battle.js, and WHOLE ones don't grow with the card's level
export const WHOLE=['sparks','bite','tip','spread'],TWIST={again:v=>`then falls again for ${pct(v)} of its strength, and 30% harder on Marked enemies`,detonate:v=>`every Burn explodes for ${pct(v)} of attack`,revive:v=>`fallen allies stand up with ${pct(v)} health`,bite:v=>`takes ${v} more off the break bar`,cull:v=>`finishes anyone left under ${pct(v)} health. Bosses lose half of that`,encore:v=>`every enemy it fells gives ${v} energy back`,sparks:v=>`the squad gains ${v} sparks`,
 tip:v=>`a perfect tap gives ${v} spark back`,ace:v=>`a perfect tap adds one more hit for ${pct(v)} of its strength`,allin:v=>`burns every spark you have left, for ${pct(v)} more damage each`,rage:v=>`${pct(v)} more damage while below half health`,leap:v=>`then jumps to two more enemies for ${pct(v)} of its strength`,spread:v=>`every bad effect on the target spreads to all other enemies for ${v} turns`,sap:v=>`steals ${v} energy from every enemy it hits`,cheer:v=>`every other ally gains ${v} energy`,tend:v=>`the weakest ally is healed ${pct(v)} more`,raise:v=>`once a battle, a fallen ally stands up with ${pct(v)} health`};
const cap1=t=>t[0].toUpperCase()+t.slice(1),pct=v=>Math.round(v*100)+'%',grow=(t,q)=>Object.fromEntries(Object.entries(t).map(([k,v])=>[k,WHOLE.includes(k)?v:v>=2?Math.round(v*q):finec(v*q)])),tellTw=(t,q=1)=>Object.entries(grow(t,q)).map(([k,v])=>TWIST[k](v));
export const CARDS=CARDL.map(([id,k,r,n,x,o])=>({id,k,r,n,x,...o})),cardById=Object.fromEntries(CARDS.map(c=>[c.id,c]));
// the first four, so that every player can try each slot
export const STARTER=['quick-draw','kindling','lingering-flame','steady-breath'];
const upc=(v,q)=>v==null?v:v*q,capc=c=>Math.min(1,Math.round(c*100)/100),finec=v=>Math.round(v*1000)/1000;
const fxs=(a=[],b=[],q=1)=>{const o=a.map(f=>[...f]);for(const[s,t,c]of b){const h=o.find(f=>f[0]===s),n=capc(c*q);if(h){h[1]=Math.max(h[1],t);h[2]=capc(1-(1-(h[2]??1))*(1-n))}else o.push([s,t,n])}return o};
const sts=(a=[],b=[])=>{const o=a.map(f=>[...f]);for(const[s,t]of b){const h=o.find(f=>f[0]===s);if(h)h[1]+=t;else o.push([s,t])}return o};
// a move with a card on it
export function boost(o,c,lv=1){const q=1+STEP*(lv-1),d=o.m||!c.help?c.mod:c.help,n={...o};if(d.m&&n.m)n.m=finec(n.m*(1+(d.m>0?d.m*q:d.m*(2-q))));if(d.hits&&n.m)n.hits=(n.hits||1)+d.hits;if(c.twist&&n.m)n.twist=grow(c.twist,q);if(d.fx&&n.m)n.fx=fxs(n.fx,d.fx,q);for(const k of['drain','pierce','heal','shield','sqShield'])if(d[k])n[k]=finec((n[k]||0)+upc(d[k],q));if(n.pierce)n.pierce=Math.min(.9,n.pierce);for(const k of['self','sq'])if(d[k])n[k]=sts(n[k],d[k]);return n}
const techMv=(c,lv)=>{const q=1+STEP*(lv-1),o=cmv(c.n,c.mv);return{...o,m:finec(o.m*q),...(o.heal?{heal:finec(o.heal*q)}:{}),...(o.sqShield?{sqShield:finec(o.sqShield*q)}:{}),...(o.drain?{drain:finec(o.drain*q)}:{}),...(o.fx?{fx:o.fx.map(([s,t,k])=>[s,t,capc(k*q)])}:{}),...(o.twist?{twist:grow(o.twist,q)}:{})}};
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
export function setCard(s,u,k,id){if(!s.units[u]||!openSlot(s,u,k)||id&&(!cardLv(s,id)||cardById[id].k!==k||cardById[id].own&&cardById[id].own!==u))return null;const deck={};for(const x in s.deck){const d={...s.deck[x]};if(id)for(const y in d)if(d[y]===id)delete d[y];if(Object.keys(d).length)deck[x]=d}const d={...deck[u]};if(id)d[k]=id;else delete d[k];if(Object.keys(d).length)deck[u]=d;else delete deck[u];return{...s,deck}}
// every copy after the first is a level. Copies of a full card turn into ore
export const CARD_ORE={R:10,SR:25,SSR:70,UR:160,LR:300};
export function addCard(s,id){const h=s.cards[id],n=(h?.n||0)+1;if(h?.lv>=CMAX)return{save:{...s,ore:s.ore+CARD_ORE[cardById[id].r],cards:{...s.cards,[id]:{lv:CMAX,n}}},lv:CMAX,isNew:false,ore:CARD_ORE[cardById[id].r]};const lv=(h?.lv||0)+1;return{save:{...s,cards:{...s.cards,[id]:{lv,n}}},lv,isNew:!h,ore:0}}
export const CRATES={R:.55,SR:.32,SSR:.11,UR:.02};
// half of the UR cards are signatures, but only of fighters the player has (units). Nobody draws a card they can't use
export function drawCard(rng,units={},rates=CRATES){let x=rng(),r='R';for(const k of['UR','SSR','SR'])if((x-=rates[k])<0){r=k;break}const sg=r==='UR'?CARDS.filter(c=>c.own&&units[c.own]):[],l=sg.length&&rng()<.5?sg:CARDS.filter(c=>c.r===r&&!c.own);return l[Math.floor(rng()*l.length)].id}
// cards come on top of the fighters of a summon and never instead of one: two with ten, and one in five singles
export const bonusCards=(n,rng,units)=>n>=10?[drawCard(rng,units),drawCard(rng,units)]:rng()<.2?[drawCard(rng,units)]:[];
// the sure way: a signature can always be made from ore, so luck and money are never the only road to one
export const SIG_ORE={UR:600,LR:900};
export const sigOf_=u=>CARDS.find(c=>c.own===u);
export function craftSig(s,u){const c=sigOf_(u);if(!c||!s.units[u]||cardLv(s,c.id)||s.ore<SIG_ORE[c.r])return null;return addCard({...s,ore:s.ore-SIG_ORE[c.r]},c.id).save}
export function cleanCards(s,o){const c={},d={};if(o.cards&&typeof o.cards==='object')for(const id in o.cards)if(cardById[id]){const n=Math.max(1,Math.floor(+o.cards[id]?.n||1)),lv=Math.max(1,Math.min(CMAX,Math.floor(+o.cards[id]?.lv||1)));c[id]={lv,n}}s.cards=o.cards&&typeof o.cards==='object'?c:Object.fromEntries(STARTER.map(id=>[id,{lv:1,n:1}]));const used=new Set();for(const u in o.deck||{})if(s.units[u])for(const k in SLOTS){const id=o.deck[u]?.[k];if(id&&s.cards[id]&&cardById[id].k===k&&(!cardById[id].own||cardById[id].own===u)&&!used.has(id)){used.add(id);(d[u]||={})[k]=id}}s.deck=d}
// in words, from the same numbers
export function tellCard(id,lv=1,unit=null){const c=cardById[id];if(c.k==='tech'){const o=techMv(c,lv);return[tell(o),...(c.mv.twist?tellTw(c.mv.twist,1+STEP*(lv-1)):[])].map(cap1).join('. ')}if(c.k==='pas')return tellP(pasOf(c,lv));const q=1+STEP*(lv-1),d=unit&&c.k==='skill'&&!kitOf(unit).s[firstHit(kitOf(unit))].m?c.help:c.mod,a=[];if(d.hits)a.push(`${['','One','Two','Three'][d.hits]} more hit${d.hits>1?'s':''}`+(d.m<0?`, each ${Math.round(-d.m*(2-q)*100)}% lighter`:''));if(d.m>0) if(d.m)a.push(`${Math.round(d.m*q*100)}% more damage`);const r={...d};delete r.m;delete r.hits;if(r.fx)r.fx=r.fx.map(([s,t,k])=>[s,t,capc(k*q)]);for(const k of['drain','pierce','heal','sqShield'])if(r[k])r[k]=finec(r[k]*q);if(Object.keys(r).length){if(r.pierce){a.push(`ignores ${Math.round(r.pierce*100)}% of defence`);delete r.pierce}if(Object.keys(r).length)a.push(tell(r).replace(/^./,x=>a.length&&!r.fx&&!r.sq&&!r.self?x.toLowerCase():x))}const t=a.length?[a.join(', ')]:[];if(c.twist&&d===c.mod)t.push(...tellTw(c.twist,q));return t.map(cap1).join('. ')}
export const cardPower=l=>l.reduce((a,{id,lv})=>a+({R:60,SR:110,SSR:180,UR:280,LR:360})[cardById[id].r]*(1+.12*(lv-1)),0);
