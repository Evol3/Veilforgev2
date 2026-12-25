// Rift Runs: a road that is different every time. Three fighters go in, others join on the way, wounds carry over, and after each fight you choose one of three blessings.
// Nobody gets stronger outside the rift by it. A run pays points, points fill a weekly track, and every run opens a new blessing for the next one. src/view/run.js draws it.
// In the rift everybody fights at least at the level of your best five, so any fighter is worth taking, also one you only know as a guest.
import {UNITS,ARMIES,byId,HOLD} from './data.js';
import {giveAll} from './life.js';
import {makeRng,BANNERS} from './gacha.js';
import {weekOf} from './events.js';
import {fairLv} from './fair.js';
import {BTURNS} from './turns.js';
import {tellP} from './kits.js';
import {noteRun,cleanBoard} from './board.js';
export const RUN_START=3,RUN_TEAM=5,RUN_DEPTH=10,RUN_LAST=9,RUN_MEND=.06,RUN_UP=.25,RUN_REST=.45;
// ---------- blessings ----------
// r: 1 common, 2 rare, 3 pact (strong, with a price). k is 1, or 1.5 once it has been sharpened. mem: what each fighter gets. all: what the whole run gets
const rpc_=x=>Math.round(x*100)+'%',bP=(id,r,n,p)=>({id,r,n,t:k=>tellP(p(k)),mem:k=>({x:[{n,...p(k)}]})}),bM=(id,r,n,t,mem)=>({id,r,n,t,mem}),bA=(id,r,n,t,all,mem)=>({id,r,n,t,all,mem});
const kinR_=(u,team)=>team.some(id=>id!==u&&byId[id].el===byId[u].el),kindsR_=team=>new Set(team.map(id=>byId[id].el)).size;
export const BLESS=[
{...bP('ember',1,'Ember Hands',k=>({on:'hit',fx:['burn',2],chance:.22*k})),t:k=>`Every hit has a ${rpc_(.22*k)} chance to set an enemy on fire for 2 turns`},{...bP('venom',1,'Green Thorn',k=>({on:'hit',fx:['poison',2],chance:.22*k})),t:k=>`Every hit has a ${rpc_(.22*k)} chance to poison for 2 turns. Poison stacks`},{...bP('frost',1,'Winter Breath',k=>({on:'hit',fx:['slow',2],chance:.22*k})),t:k=>`Every hit has a ${rpc_(.22*k)} chance to chill for 2 turns, so they act later`},
bP('keen',1,'Clear Eyes',k=>({on:'crit',up:.12*k})),bP('first',1,'First Word',k=>({on:'fresh',up:.25*k})),bP('reaper',1,'Last Word',k=>({on:'execute',up:.3*k})),
bP('beat',1,'Good Rhythm',k=>({on:'perfect',en:Math.round(6*k)})),bP('hungry',1,'Hungry Blade',k=>({on:'leech',up:.06*k})),
bM('stout',1,'Warm Supper',k=>`${rpc_(.18*k)} more health`,k=>({hp:1+.18*k})),bM('sharp',1,'Whetstone',k=>`${rpc_(.12*k)} more attack`,k=>({atk:1+.12*k})),bM('cloak',1,'Heavy Cloak',k=>`${rpc_(.3*k)} more defence`,k=>({def:1+.3*k})),
bA('oil',1,'Lamp Oil',k=>`Start each fight with ${Math.round(1*k+.5)} more sparks`,k=>({sparks:Math.round(1*k+.5)})),bA('herbs',1,'Road Herbs',k=>`Heal ${rpc_(.1*k)} more after every fight`,k=>({mend:.1*k})),
bP('answer',2,'Answer Back',k=>({on:'counter',m:.6*k})),bP('echo',2,'Second Voice',k=>({on:'echo',m:.22*k})),bP('wide',2,'Wide Arc',k=>({on:'cleave',m:.22*k})),
bP('harvest',2,'Harvest',k=>({on:'kill',en:Math.round(24*k)})),bP('oath',2,'Not Today',k=>({on:'last',hp:.12*k})),
bM('ready',2,'Bell Before Dawn',k=>`Everyone starts each fight with ${Math.round(25*k)} more energy`,k=>({en:Math.round(25*k)})),
bP('pyre',2,'Pyre',k=>({on:'vs',st:'burn',up:.3*k})),bP('rot',2,'Slow Rot',k=>({on:'vs',st:'poison',up:.3*k})),bP('ice',2,'Thin Ice',k=>({on:'vs',st:'slow',up:.3*k})),
bA('chisel',2,'Chisel',k=>`Every attack takes ${k>1?2:1} more off a Break bar`,k=>({bite:k>1?2:1})),
bM('kin',2,'Kindred',k=>`Fighters who share an element with somebody in the squad get ${rpc_(.24*k)} more attack`,(k,u,t)=>kinR_(u,t)?{atk:1+.24*k}:{}),
bM('many',2,'Many Colours',k=>`${rpc_(.06*k)} more attack for each different element in the squad`,(k,u,t)=>({atk:1+.06*k*kindsR_(t)})),
bM('few',2,'Small Band',k=>`With three fighters or fewer: ${rpc_(.35*k)} more attack and ${rpc_(.25*k)} more health`,(k,u,t)=>t.length<=3?{atk:1+.35*k,hp:1+.25*k}:{}),
bP('shelter',2,'Shelter',k=>({on:'start',sqShield:.12*k})),
bM('glass',3,'Glass Heart',k=>`${rpc_(.45*k)} more attack, but 30% less health`,k=>({atk:1+.45*k,hp:.7})),
bA('thread',3,'Unbroken Thread',k=>`A missed tap never ends your chain${k>1?', and you start with one more spark':', but you start each fight with two sparks fewer'}`,k=>({safe:1,sparks:k>1?1:-2})),
bA('forty',3,'Fortieth Bell',k=>`Everyone starts with a full ultimate, but has ${k>1?10:20}% less health`,()=>({}),k=>({en:100,hp:k>1?.9:.8})),
bA('twins',3,'Loud Echo',k=>`Strike hits a second time for ${rpc_(.5*k)}, but enemies hit 15% harder`,()=>({foeAtk:1.15}),k=>({x:[{n:'Loud Echo',on:'echo',m:.5*k}]})),
bA('greed',3,'Merchant’s Smile',k=>`${rpc_(.5*k)} more points, but enemies have 20% more health`,k=>({pts:1+.5*k,foeHp:1.2}))];
export const blessById=Object.fromEntries(BLESS.map(b=>[b.id,b]));
// open from the start. The others open in this order, one for each run and two for a win
export const BLESS_OPEN=['ember','venom','frost','keen','first','stout','sharp','cloak','oil','herbs','hungry','beat','ready','pyre','rot','kin','chisel','glass','echo'];
export const BLESS_LATER=['reaper','ice','many','harvest','answer','greed','wide','shelter','few','forty','oath','thread','twins'];
export const openBless=s=>[...BLESS_OPEN,...BLESS_LATER.slice(0,s.rift.open)];
// ---------- the road ----------
export const RKIND={start:'The way in',fight:'Fight',elite:'Hard fight',ally:'Somebody waits here',rest:'Campfire',chance:'Something odd',boss:'Rift Warden'};
const memoR_={};
// two roads that cross in the middle. Everything follows from the seed, so a reload never changes it
export function roadOf(seed){if(memoR_[seed])return memoR_[seed];const r=makeRng(seed),pick=l=>l[Math.floor(r()*l.length)],N={},add=(id,kind,x,y)=>N[id]={id,kind,x,y,to:[],...(['fight','elite','boss'].includes(kind)?{army:pick(ARMIES).id,set:Math.floor(r()*4)}:{}),...(kind==='chance'?{ev:Math.floor(r()*CHANCE.length)}:{})},two=(x,a,b)=>r()<.5?[add('a'+x,a,x,-1),add('b'+x,b,x,1)]:[add('a'+x,b,x,-1),add('b'+x,a,x,1)];
  const cols=[[add('s','start',0,0)],two(1,'fight','fight'),[add('m2','ally',2,0)],two(3,'fight','elite'),two(4,'rest','chance'),[add('m5','fight',5,0)],two(6,'ally','chance'),two(7,'elite','fight'),two(8,'rest',pick(['rest','chance'])),[add('z','boss',RUN_LAST,0)]];
  cols.slice(1).forEach((c,i)=>{const p=cols[i];for(const a of p)for(const b of c)if(p.length<2||c.length<2||a.y===b.y||i===3||i===7)a.to.push(b.id)});
  if(N.a4.ev!=null&&N.b8.ev===N.a4.ev||N.b4.ev!=null&&N.b8.ev===N.b4.ev)N.b8.ev=(N.b8.ev+1)%CHANCE.length;return memoR_[seed]=N}
// ---------- small things that happen. what: hp all heal or lose, up the fallen stand, pts, bless a choice (1 any, 2 rare, 3 pact), forge one blessing sharpened, lose one blessing, ally somebody joins, odds then good or bad ----------
export const CHANCE=[
{t:'A Kettle Nobody Owns',x:'A kettle hangs over a small fire. It’s boiling. There’s nobody here, and there are exactly enough cups.',a:['Drink it',{hp:.3},'It tastes of oranges. Whoever made it knew what they were doing.'],b:['Leave a coin and take the cups',{pts:20},'They are very good cups. You feel slightly guilty about it.']},
{t:'The Locked Chest',x:'The chest is chained shut, and something inside is knocking. Politely.',a:['Knock back',{odds:.6,good:{bless:2},bad:{hp:-.15}},'It opens at once. It was a small brass bell, and it is very pleased to meet you.','It opens at once. It was a trap. A polite one.'],b:['Break the chain and sell it',{pts:25},'It is good iron. The knocking stops, and starts again behind you.']},
{t:'An Old Whetstone',x:'A blacksmith’s stone lies in the road, still wet. The last person to use it scratched a line of names into the side.',a:['Sharpen something',{forge:1},'It takes an hour, and it’s worth it. You add your name at the bottom.'],b:['Rest beside it',{hp:.2},'Nobody says much. It’s a good quiet.']},
{t:'The Bargain',x:'A figure with no face holds out both hands. In one is a red thread. The other one is open, waiting.',a:['Take the thread',{bless:3,hp:-.15},'The thread is warm. The hand that gave it closes around something of yours.'],b:['Shake the empty hand',{pts:15,hp:.1},'It seems surprised. Then it bows, and walks into the wall.']},
{t:'Footsteps Behind You',x:'They have been following since the last bend. They stop when you stop.',a:['Wait for them',{ally:1},'They catch up, out of breath. They had been trying to say hello for an hour.'],b:['Walk faster',{pts:20},'You make good time. The footsteps sound a little sad about it.']},
{t:'The Well',x:'A well with clear water in it. Somebody has carved a warning on the rim, but the last word is missing: “Do not drink if you are”',a:['Drink anyway',{odds:.55,good:{hp:.5,up:1},bad:{hp:-.2}},'It’s only water, and the best you’ve ever had. Even your feet stop hurting.','You find out what the last word was. It was “thirsty”.'],b:['Fill a flask for later',{hp:.12},'You drink it slowly on the road. Nothing happens, which is nice.']},
{t:'A Game of Cups',x:'Three cups, one pebble, and a soldier of nobody’s army who hasn’t had company for a long time.',a:['Play for a blessing',{odds:.5,good:{bless:2},bad:{pts:-15}},'You see the seam in the trick, and tap the right cup. They applaud.','The pebble was in their sleeve. It was always in their sleeve.'],b:['Just talk for a while',{hp:.2},'They tell you about their sister. When you go, they give you a biscuit.']},
{t:'The Heavy Door',x:'It takes everyone to push it. On the other side the road is shorter, and much colder.',a:['Go through',{pts:45,hp:-.15},'You come out ahead, with ice in your hair.'],b:['Go around',{hp:.1},'The long way has flowers. You don’t regret it.']}];
// ---------- the run itself ----------
const seedofR_=(R,n)=>makeRng(R.seed*31+n*977+7),clamp01=x=>Math.min(1,Math.max(0,x)),runAll=(R,k)=>Object.entries(R.bl).map(([id,l])=>blessById[id].all?.(l>1?1.5:1)?.[k]).filter(x=>x!=null);
const limitedR_=()=>new Set(Object.values(BANNERS).map(b=>b.head).filter(Boolean));
export const freshRun=()=>({run:null,rift:{w:0,pts:0,got:0,open:0,depth:1,runs:0,wins:0,best:0,wk:null,log:[],pals:[]}});
// never a limited fighter as a guest, and nobody who isn't in the game yet
export const guests=()=>{const no=limitedR_();return UNITS.filter(u=>!u.raid&&!u.npc&&!HOLD.includes(u.id)&&!no.has(u.id)).map(u=>u.id)};
export function startRun(s,team,depth,seed){team=[...new Set(team)].filter(id=>s.units[id]).slice(0,RUN_START);if(s.run||!team.length||depth<1||depth>s.rift.depth)return null;const R={seed:seed>>>0,lv:fairLv(s),depth,at:'s',done:['s'],n:0,pts:0,team:team.map(id=>({id,hp:1,en:20})),bl:{},offer:null};R.offer=offerBless(s,R,1);return{...s,run:R}}
export const runLv=(s,id)=>Math.max(s.run.lv,s.units[id]?.lv||0);
export const runNow=s=>roadOf(s.run.seed)[s.run.at];
export const runOpen=(s,id)=>!s.run.offer&&runNow(s).to.includes(id);
const drawR_=(r,l,n)=>{l=l.slice();const o=[];while(l.length&&o.length<n)o.push(l.splice(Math.floor(r()*l.length),1)[0]);return o};
// three to choose from. Common ones come up more often, and a pact is rare unless somebody offers one
function offerBless(s,R,min){const r=seedofR_(R,R.n+1),l=openBless(s).filter(id=>!R.bl[id]&&blessById[id].r>=min),o=[];let pool=min===3?openBless(s).filter(id=>!R.bl[id]&&blessById[id].r===3):l;if(!pool.length)pool=l.length?l:openBless(s).filter(id=>!R.bl[id]);const w=id=>min>1?1:[0,5,3,1.2][blessById[id].r];while(pool.length&&o.length<3){let x=r()*pool.reduce((a,id)=>a+w(id),0);const id=pool.find(q=>(x-=w(q))<0)||pool.at(-1);o.push(id);pool=pool.filter(q=>q!==id)}return o.length?{k:'bless',l:o}:null}
function offerAlly(s,R){const r=seedofR_(R,R.n+500),has=R.team.map(u=>u.id),own=Object.keys(s.units).filter(id=>byId[id]&&!byId[id].npc&&!has.includes(id)),g=guests().filter(id=>!has.includes(id)&&!s.units[id]),a=drawR_(r,own,g.length?2:3),b=drawR_(r,g,3-a.length);return[...a,...b].length?{k:'ally',l:[...a,...b]}:null}
const hpAll=(R,x,up)=>({...R,team:R.team.map(u=>u.hp>0?{...u,hp:Math.max(.05,clamp01(u.hp+x))}:up?{...u,hp:RUN_UP}:u)});
const addPts=(R,n)=>({...R,pts:Math.max(0,R.pts+Math.round(n*(n>0?(1+.15*(R.depth-1))*runAll(R,'pts').reduce((a,b)=>a*b,1):1)))});
export const RPTS={fight:15,elite:30,boss:80};
const arriveR_=(R,id)=>({...R,at:id,n:R.n+1,done:[...R.done,id]});
// steps onto a place that isn't a fight
export function stepRun(s,id){const n=roadOf(s.run.seed)[id];if(!runOpen(s,id)||n.army)return null;let R=arriveR_(s.run,id);R.offer=n.kind==='ally'?offerAlly(s,R):n.kind==='rest'?{k:'rest'}:{k:'chance'};return{...s,run:R}}
export const FSET=[['foot','bolt'],['skulk','foot'],['pike','bolt'],['wall','acol']],ESET=[['serg','bolt','foot'],['wall','bolt','acol'],['pike','skulk','serg'],['brute','acol']],BSET=[['brute','acol'],['serg','wall','acol'],['brute','bolt'],['serg','pike','skulk']];
// how strong they are. Depth makes them tougher, and so does the length of the road, because your blessings add up
export const RTUNE={hp:.75,step:.085,atk:2.6,astep:.14,elite:1.12,boss:1.35,size:.115,deep:.16,deepA:.06};
export function runFight(s,id){const R=s.run,n=roadOf(R.seed)[id],e=n.kind,a=ARMIES.find(x=>x.id===n.army),T=RTUNE,late=n.x>4&&e==='fight',set=[...(e==='boss'?BSET:e==='elite'?ESET:FSET)[n.set],...(late?['foot']:[])],size=1+T.size*(R.team.length-3),d=R.depth-1,L=Math.min(41,R.lv+(e==='boss'?2:e==='elite'?1:0)),k=e==='boss'?T.boss:e==='elite'?T.elite:1,mul=q=>runAll(R,q).reduce((x,y)=>x*y,1),r=makeRng(R.seed+9),turns=drawR_(r,Object.keys(BTURNS).filter(t=>t!=='shift'),2);
  return{army:a.id,foes:set.map(j=>[a.p+j,L]),...(e==='boss'?{as:{[a.p+set[0]]:'Rift Warden'}}:{}),opts:{seams:1,mind:Math.min(4,d+(e==='fight'?0:1)+(n.x>5?1:0)),hp:(T.hp+T.step*n.x)*size*k*(1+T.deep*d)*mul('foeHp'),atk:(T.atk+T.astep*n.x)*(1+T.deepA*d)*mul('foeAtk'),...(e==='boss'?{boss:true,turns,...(R.depth>3?{ward:1}:{})}:{}),run:runMods(s)}}}
// what the blessings add up to, in the words battle.js knows
export function runMods(s){const R=s.run,up=standing(R).map(u=>u.id),mem={};for(const u of standing(R)){const m=mem[u.id]={x:[],hp:1,atk:1,def:1,en:u.en,at:u.hp};for(const[id,l]of Object.entries(R.bl)){const q=blessById[id].mem?.(l>1?1.5:1,u.id,up);if(!q)continue;if(q.x)m.x.push(...q.x.filter(p=>!p.sqShield||u.id===up[0]));for(const k of['hp','atk','def'])if(q[k])m[k]*=q[k];if(q.en)m.en=Math.min(100,m.en+q.en)}}return{mem,sparks:runAll(R,'sparks').reduce((a,b)=>a+b,0),bite:runAll(R,'bite').reduce((a,b)=>a+b,0),safe:runAll(R,'safe').length>0}}
export const standing=R=>R.team.filter(u=>u.hp>0);
// after a won fight: wounds and energy are kept, everybody recovers a little, the fallen come back weak
export function wonRun(s,id,left,day=0){const n=roadOf(s.run.seed)[id];if(!runOpen(s,id)||!n.army)return null;let R=arriveR_(s.run,id);const mend=RUN_MEND+runAll(R,'mend').reduce((a,b)=>a+b,0);R.team=R.team.map(u=>{const x=left[u.id];return!x?u.hp>0?u:{...u,hp:RUN_UP}:x.hp>0?{...u,hp:clamp01(x.hp+mend),en:Math.min(100,Math.round(x.en))}:{...u,hp:RUN_UP,en:0}});R=addPts(R,RPTS[n.kind]);const t={...s,run:R};if(n.kind==='boss')return endRun(t,true,day);R.offer=offerBless(s,R,n.kind==='elite'?2:1);return{save:t}}
// every choice. pick is an id, or a or b for something odd, or skip
export function chooseRun(s,pick){const R0=s.run,o=R0?.offer;if(!o)return null;let R={...R0,offer:null},say='';
  if(o.k==='bless'){if(!o.l.includes(pick))return null;R.bl={...R.bl,[pick]:1}}
  else if(o.k==='ally'){if(pick!=='skip'){const[id,out]=pick.split('>');if(!o.l.includes(id)||R.team.length>=RUN_TEAM&&!R.team.some(u=>u.id===out))return null;R.team=[...R.team.filter(u=>u.id!==out),{id,hp:1,en:20}]}else R=addPts(R,10)}
  else if(o.k==='rest'){if(pick==='heal')R=hpAll(R,RUN_REST,1);else if(R.bl[pick]===1)R.bl={...R.bl,[pick]:2};else return null}
  else if(o.k==='forge'){if(R.bl[pick]!==1)return null;R.bl={...R.bl,[pick]:2}}
  else{const c=CHANCE[runNow(s).ev],q=c[pick];if(!q)return null;let e=q[1];say=q[2];if(e.odds){const win=seedofR_(R,R.n+900)()<e.odds;if(!win)say=q[3];e=win?e.good:e.bad}if(e.hp||e.up)R=hpAll(R,e.hp||0,e.up);if(e.pts)R=addPts(R,e.pts);if(e.bless)R.offer=offerBless(s,R,e.bless);if(e.ally)R.offer=offerAlly(s,R);if(e.forge)R.offer=Object.values(R.bl).includes(1)?{k:'forge'}:null}
  return{say,save:{...s,run:R}}}
// ---------- the end of a run ----------
export const RTRACK=[{at:100,g:{gems:100}},{at:250,g:{coins:600,dust:200}},{at:450,g:{gems:200,tea:1}},{at:700,g:{ore:150,tok:4}},{at:1000,g:{gems:300,brew:1}}];
export const rollRift=(s,day)=>{const w=weekOf(day);return s.rift.w>=w?s:{...s,rift:{...s.rift,w,pts:0,got:0,wk:null}}};
export function endRun(s,win,day=0){if(day)s=rollRift(s,day);const R=s.run,f=s.rift,pts=R.pts,coins=pts*2,far=R.n>=3,news=BLESS_LATER.slice(f.open,f.open+(win?2:far?1:0));let o=giveAll(s,{coins}),q={...noteRun(f,R,win,day),pts:f.pts+pts,runs:f.runs+1,wins:f.wins+(win?1:0),best:Math.max(f.best,pts),open:f.open+news.length,depth:win?Math.min(RUN_DEPTH,Math.max(f.depth,R.depth+1)):f.depth};const got=[];while(q.got<RTRACK.length&&q.pts>=RTRACK[q.got].at){got.push(RTRACK[q.got].g);o=giveAll(o,RTRACK[q.got].g);q={...q,got:q.got+1}}return{end:{win,pts,coins,got,news,deeper:q.depth>f.depth?q.depth:0,run:R},save:{...o,run:null,rift:q}}}
// a save that was changed by hand, or a run from an older version, is dropped rather than half believed
export function cleanRun(s,o){const n=(v,m,d=0)=>Number.isFinite(v)?Math.min(m,Math.max(0,Math.floor(v))):d,x=o.rift||{},f=s.rift;f.w=n(x.w,1e6);f.pts=n(x.pts,1e6);f.got=n(x.got,RTRACK.length);f.open=n(x.open,BLESS_LATER.length);f.depth=Math.max(1,n(x.depth,RUN_DEPTH,1));f.runs=n(x.runs,1e6);f.wins=n(x.wins,1e6);f.best=n(x.best,1e6);cleanBoard(f,x);const R=o.run;s.run=null;
  try{if(R&&Number.isInteger(R.seed)&&R.seed>=0){const N=roadOf(R.seed),fr=v=>Number.isFinite(v)&&v>=0&&v<=1,ids=l=>Array.isArray(l)&&l.every(id=>typeof id==='string'),off=R.offer;if(N[R.at]&&ids(R.done)&&R.done.every(id=>N[id])&&R.done.at(-1)===R.at&&R.team.length>0&&R.team.length<=RUN_TEAM&&R.team.every(u=>byId[u.id]&&!byId[u.id].npc&&fr(u.hp)&&Number.isFinite(u.en))&&R.team.some(u=>u.hp>0)&&Object.entries(R.bl).every(([id,l])=>blessById[id]&&(l===1||l===2))&&(!off||off.k==='rest'||off.k==='forge'||off.k==='chance'&&N[R.at].ev!=null||off.k==='bless'&&ids(off.l)&&off.l.every(id=>blessById[id])||off.k==='ally'&&ids(off.l)&&off.l.every(id=>byId[id])))s.run={seed:R.seed,lv:Math.max(2,n(R.lv,40,2)),depth:Math.max(1,n(R.depth,f.depth,1)),at:R.at,done:R.done.slice(),n:n(R.n,99),pts:n(R.pts,5000),team:R.team.map(u=>({id:u.id,hp:u.hp,en:n(u.en,100)})),bl:{...R.bl},offer:off?{k:off.k,...(off.l?{l:off.l.slice()}:{})}:null}}}catch{s.run=null}return s}
