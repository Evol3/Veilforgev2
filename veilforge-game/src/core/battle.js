// Turn-based squad fights. Each fighter acts once a round, fastest first.
// Sparks: the squad shares one pool. A strike earns one, a skill spends one or two (cost). Enemies have no sparks and use cooldowns instead.
// Ultimates and joint ultimates belong to nobody's turn: a charged ally can use theirs whenever the player says, see act(..., who).
// Parry: a perfect block takes almost nothing, hits back, earns a spark and bites the attacker's break bar.
// Clash: when an enemy lets go of its ultimate, a charged ally may throw theirs against it, see clash(). How hard the player pushes decides it.
// Asks: with opts.ask, fighters sometimes speak up with a wish of their own, see asks.js, wish() and answer().
// opts.mind, 0 to 4, is how clever the enemy is, see mind.js.
// Rush: when an enemy breaks, up to three allies may follow up, one tap each, see rush().
export const SPARK_MAX=5,SPARK_START=3,RUSH_M=.6,RUSH_N=3,PARRY_M=.5;
// a move that only readies the squad is cheap, a heal or a big attack is not
export const cost=o=>o.cd>=4&&!(o.on==='none'&&!o.heal)?2:1;
// What each role does for the squad, on top of its own kit. Only the player's side has these
export const ROLES={Bulwark:'Enemies attack them three times as often',Vanguard:'Takes one more off an enemy’s break bar with every attack',Duelist:'20% more damage with attacks on one enemy, and hits back twice as hard after a perfect block',Skirmisher:'A perfect tap earns one more spark, once a round',Marksman:'10% higher critical chance',Finisher:'25% more damage to Broken enemies',Warden:'Their skills also heal the weakest ally by 6%'};
// the last two places of a squad are its back row
export const BACK_ROW=.6;
const AGGRO={Bulwark:3,Vanguard:1.4,Warden:.8};
import {byId,ELEMENTS} from './data.js';
import {kitOf,STATUS} from './kits.js';
import {kitWith} from './cards.js';
import {wById,wAtk} from './weapons.js';
import {synById,activeSyn,ACTIVE_CD} from './synergy.js';
import {withGear} from './gear.js';
import {SJOBS,jobOf,nextSeam,cutsSeam,SEAM_UP,SEAM_OFF,SEAM_BITE,SEAM_SOFT} from './seams.js';
import {think,FOCUS,READ_AT,READ_OFF} from './mind.js';
import {wishes,ASK_GAP} from './asks.js';
import {BTURNS,turnsDue,shiftEl,THORN_M,FRENZY_UP,SHELL,DRAIN,CALL_HP} from './turns.js';
// Levels matter: for each level an enemy stands above a fighter, the fighter deals 5.5% less to it and takes 5.5% more from it, up to 13 levels. Being above an enemy gives nothing extra
export const GAP=.055,GAP_MAX=13;
// Armour: the strongest enemy of a hard fight takes 35% less until you Break it, so the winning element and the right moment matter more than raw power
export const WARD=.4;
// The big blow: an armoured leader with full energy spends a turn gathering power, in plain sight. Their next ultimate then also takes this share of everyone's full health, so no squad is too strong to care.
// Their Break bar recovers to 70% as they begin, so it takes the whole squad. Break them first and it is lost. A perfect block takes a third of it, Guard halves it, shields soak it up
export const BLOW=.34;const BLOWB={perfect:.34,good:.66,none:1};
const WIND={n:'Gathers power',on:'none',hits:0,m:0};
// what a squad's chances look like, for the screens: its power and level against what a fight asks for
export const threat=(mine,need,lv,foe)=>{const r=mine/need*(1-GAP*.7*Math.min(GAP_MAX,Math.max(0,foe-lv)));return r<.55?3:r<.85?2:r<1.25?1:0};
// w is the weapon in hand: {id, lv}. g is what their gear adds up to, from gearFor()
export const statsOf=(id,lv,star=0,w=null,g=null)=>{const u=byId[id],k=(1+(lv-1)*.05)*(1+star*.08);return withGear({hp:Math.round(u.hp*k),atk:Math.round(u.atk*k*(1+(w?wAtk(w.id,w.lv,id):0))),def:Math.round(u.def*k),spd:u.spd},g)};
export const power=(id,lv,star,w,g)=>{const s=statsOf(id,lv,star,w,g);return Math.round(s.hp*.25+s.atk*2.5+s.def*1.2)};
export const edge=(a,d)=>ELEMENTS[a].beats===d?1.4:ELEMENTS[d].beats===a&&ELEMENTS[a].beats!==d?.75:1;
// a clash from CLASH_WIN upwards turns the enemy's ultimate back. Below that it still takes a good part out of it
export const CLASH_WIN=.8,CLASH_M=.45,FREE_M=1.35;
const HIT={perfect:1.3,good:1.12,none:1},BLOCK={perfect:.15,good:.65,none:1};
// Break: every enemy has a bar. Each action against them takes some off, twice as much with the winning element, and a perfect tap takes one more.
// Empty, they are Broken: they lose their next turn and take 30% more until it has passed. Then the bar is full again, and 40% longer each time so nobody can be held down for a whole fight.
// An enemy above your level has a longer bar. From round 20 on the enemy hits 15% harder each round (Fury), so a battle can never stall for ever
export const BREAK={R:7,SR:10,SSR:14,UR:18,LR:22},BREAK_BOSS=6,TIRE=1.4,FURY=20,SK_STEP=.03,BROKEN=1.3,CHAIN_UP=.04,CHAIN_MAX=5;
const bite=type=>type==='strike'?1:type==='ult'?4:type[0]==='j'?6:2;
export class Battle{
  // opts: hp multiplies enemy health, acts is enemy turns a round, rounds is a round limit, boss shrugs off stuns
  constructor(squad,foes,rng,opts={}){this.rng=rng;this.opts=opts;const avg=squad.reduce((x,u)=>x+u.lv,0)/(squad.length||1),bar=(id,lv)=>Math.round((BREAK[byId[id].rarity]+(opts.boss?BREAK_BOSS:0))*(1+.05*Math.max(0,lv-avg-2)));const mk=(id,lv,star,side,i,w,c,g,sk)=>{const kit=kitWith(id,c);const s=statsOf(id,lv,star,w,g);if(side){s.hp=Math.round(s.hp*2.1*(opts.hp||1));s.atk=Math.round(s.atk*(opts.atk||1))}return{k:side?'e'+i:'p'+i,id,side,i,lv,el:byId[id].el,...s,max:s.hp,en:side?0:20,...(side?{br:bar(id,lv),brMax:bar(id,lv),broken:0}:{}),kit,cds:kit.s.map(()=>0),sk:sk||[1,1,1],st:{},sh:0,used:{},w,x:[...(w?[{n:wById[w.id].name,...wById[w.id].trait}]:[]),...(g?.x||[])]}};
    this.all=[...squad.map((u,i)=>mk(u.id,u.lv,u.star,0,i,u.w,u.c,u.g,u.sk)),...foes.map(([id,lv],i)=>mk(id,lv,0,1,i))];if(opts.ward||opts.turns){const l=this.all.filter(u=>u.side),q=x=>BREAK[byId[x.id].rarity]*100+x.lv,m=l.reduce((x,y)=>q(y)>q(x)?y:x);if(opts.ward){m.ward=1;m.en=50}if(opts.turns){this.boss=m;m.phase=0}}this.round=0;this.queue=[];this.over=null;this.actor=null;this.chain=0;this.sp=SPARK_START;this.rushed=null;this.st={cuts:0,parry:0,breaks:0,perfect:0,turns:0,dmg:0,clash:0,asks:0};this.mind=opts.mind||0;this.habit={kind:'',n:0};this.asked=new Set;this.askAt=1;this.wishing=null;this.cover=null;this.heard={};this.ev=[];
    if(opts.run)this.bless(opts.run);this.syn=activeSyn(squad.map(u=>u.id),opts.wild).map(y=>({...y,def:synById[y.id],mem:y.who.map(id=>this.all.find(u=>!u.side&&u.id===id).k),cd:0}));for(const y of this.syn)for(const k of y.mem)this.all.find(u=>u.k===k).x.push(y.def.p);
    for(const u of this.all)for(const p of this.pas(u,'start')){this.give(u,p);this.ev.push({t:'passive',k:u.k,n:p.n})}this.opening=this.ev;this.ev=[];if(opts.seams)for(const u of this.side(1))this.reseam(u)}
  // Rift Runs: wounds, energy and blessings a squad brings in from the road, see runMods() in run.js
  bless(r){this.sp=Math.min(SPARK_MAX,Math.max(0,this.sp+r.sparks));for(const u of this.all){const m=!u.side&&r.mem[u.id];if(!m)continue;u.max=Math.round(u.max*m.hp);u.hp=Math.max(1,Math.round(u.max*m.at));u.atk=Math.round(u.atk*m.atk);u.def=Math.round(u.def*m.def);u.en=m.en;u.x.push(...m.x)}}
  // Seam Sight and what each soldier does, both in seams.js
  reseam(u){u.hid=u.turn==='mist'?1:0;u.seam=nextSeam(this.rng,this.side(0).map(a=>a.el),u.seam)}
  // The boss takes up its next rule, see turns.js. Returns what happened, for the screen, or null
  change(){const u=this.boss;if(!u||u.hp<=0||u.broken)return null;const n=turnsDue(u,this.round,this.opts);if(n<=u.phase)return null;u.phase=n;let r=this.opts.turns[n-1];const back=r==='call'?this.all.filter(x=>x.side&&x.hp<=0):[];if(r==='call'&&!back.length)r='shell';
    u.el=byId[u.id].el;u.hid=0;u.turn=r;for(const s in u.st)if(!STATUS[s].good)delete u.st[s];if(r==='shift')u.el=shiftEl(u.el);if(r==='mist')u.hid=1;if(r==='shell'&&!u.wind)u.br=u.brMax;for(const x of back){x.hp=Math.round(x.max*CALL_HP);x.st={};x.en=0;x.broken=0;x.br=x.brMax;x.loose=0;if(this.opts.seams){this.reseam(x);this.takeAim(x)}}if(r==='call')u.turn='';return{k:u.k,r,el:u.el,back:back.map(x=>x.k)}}
  // a soldier's job counts only while they stand, unbroken and awake
  job(u){return this.opts.seams&&u.side&&u.hp>0&&!u.broken&&!u.st.stun?jobOf(byId[u.id]):null}
  // somebody else on this side who does that job right now
  helper(u,j){return this.opts.seams&&this.side(u.side).find(x=>x!==u&&byId[x.id].job===j&&this.job(x))}
  edge(a,d){return edge(a,d)}
  // each enemy settles on somebody at the start of a round and shows it
  takeAim(u){const l=this.side(1-u.side),J=byId[u.id].job;if(this.mind>1&&this.focus&&J!=='skulk'&&J!=='bolt'&&l.some(f=>f.k===this.focus)&&this.rng()<FOCUS[this.mind]){u.aim=this.focus;return}u.aim=!l.length?null:byId[u.id].job==='skulk'&&this.job(u)?l.slice().sort((x,y)=>x.hp-y.hp)[0].k:this.prey(l,f=>edge(u.el,f.el)/(f.hp/f.max+.35)*(f.st.mark?1.2:1)).k}
  // from cunning 2 the enemies agree on somebody before each round. Whoever is nearly down draws them, and so does a Bulwark
  agree(){const l=this.side(0);this.focus=this.mind>1&&this.side(1).length>1&&l.length>1?this.prey(l,f=>1/(f.hp/f.max+.25)*(f.st.guard?.7:1)*(f.st.mark?1.25:1)).k:null}
  // whom an enemy's single blow will really land on: a friend may have stepped in front
  lands(k){const c=this.cover;return c&&c.to===k&&this.side(0).some(u=>u.k===c.from)?c.from:k}
  pas(u,on){return[...u.kit.p,...u.x].filter(p=>p.on===on)}
  sum(u,on,k='up'){return this.pas(u,on).reduce((x,p)=>x+(p[k]||0),0)}
  side(s){return this.all.filter(u=>u.side===s&&u.hp>0)}
  speed(u){return u.spd*(u.st.haste?1.3:1)*(u.st.slow?.7:1)}
  order(l){return l.sort((a,b)=>this.speed(b)-this.speed(a)||a.side-b.side||a.i-b.i)}
  // who is coming up, for the turn bar
  ahead(n){const l=[...this.queue.filter(u=>u.hp>0)];if(!(this.opts.rounds&&this.round>=this.opts.rounds))while(l.length<n&&this.all.some(u=>u.hp>0)){l.push(...this.lineup());}return l.slice(0,n)}
  lineup(){const l=this.order(this.all.filter(u=>u.hp>0));for(let i=1;i<(this.opts.acts||1);i++)l.push(...this.side(1));const f=this.boss;if(f?.turn==='frenzy'&&f.hp>0)l.push(f);return l}
  add(u,s,t,src){if(u.hp<=0)return false;if(s==='stun'&&(this.opts.boss&&u.side||u.used.stun===this.round)){s='weak'}const o=u.st[s]||{n:0};if(s==='stun')u.used.stun=this.round+1;u.st[s]={t:Math.max(o.t||0,t),n:s==='poison'?Math.min(3,o.n+1):1,v:Math.max(o.v||0,src?src.atk:0)};this.ev.push({t:'status',k:u.k,s});return true}
  heal(u,p){if(u.hp<=0)return;const n=Math.min(u.max-u.hp,Math.round(u.max*p*(u.side?.6:1)));if(n>0){u.hp+=n;this.ev.push({t:'heal',k:u.k,n})}}
  shield(u,p){if(u.hp<=0)return;const n=Math.round(u.max*p);u.sh=Math.max(u.sh,n);this.ev.push({t:'shield',k:u.k,n})}
  give(a,o){const q=this.side(a.side);if(o.clean)for(const u of q)for(const s in u.st)if(!STATUS[s].good)delete u.st[s];if(o.heal)for(const u of q)this.heal(u,o.heal);if(o.shield)this.shield(a,o.shield);if(o.sqShield)for(const u of q)this.shield(u,o.sqShield);for(const[s,t]of o.self||[])this.add(a,s,t);for(const[s,t]of o.sq||[])for(const u of q)this.add(u,s,t);if(o.en)a.en=Math.min(100,a.en+o.en)}
  hurt(d,n){const s=Math.min(d.sh,n);d.sh-=s;n-=s;const real=Math.min(n,d.hp);d.hp-=real;if(d.side)this.st.dmg+=real+s;
    if(d.hp<=0){const l=this.pas(d,'last')[0],sv=this.all.find(u=>u.side===d.side&&u!==d&&u.hp>0&&!u.used.save&&this.pas(u,'save')[0]);if(l&&!d.used.last){d.used.last=1;d.hp=Math.round(d.max*l.hp);this.ev.push({t:'passive',k:d.k,n:l.n})}else if(sv){sv.used.save=1;const p=this.pas(sv,'save')[0];d.hp=Math.round(d.max*p.hp);d.st={};this.ev.push({t:'passive',k:sv.k,n:p.n})}}
    if(d.hp>0&&d.hp<d.max/2){const a=d.kit.a;if(a&&!d.used.wake){d.used.wake=1;this.give(d,a);this.ev.push({t:'awaken',k:d.k,n:a.n})}for(const p of this.pas(d,'low'))if(!d.used.low){d.used.low=1;this.give(d,p);this.ev.push({t:'passive',k:d.k,n:p.n})}}
    if(d.hp<=0){d.st={};if(!d.side)this.fell=d.k}return{real,s}}
  // Starts the next turn. Poison and burn bite first, then a stunned fighter loses the turn. `open` says what happened.
  next(){if(this.over)return null;this.queue=this.queue.filter(u=>u.hp>0);if(!this.queue.length){if(this.opts.rounds&&this.round>=this.opts.rounds){this.over=this.opts.survive?'win':'time';return null}this.round++;for(const y of this.syn)y.cd=Math.max(0,y.cd-1);this.queue=this.lineup();this.cover=null;if(this.mind)this.agree();if(this.opts.seams||this.mind)for(const u of this.side(1)){this.takeAim(u);const j=this.opts.seams&&this.job(u);if(j?.en&&this.round>1)for(const x of this.side(1))if(x!==u)x.en=Math.min(100,x.en+j.en)}}else this.queue=this.round?[...this.order(this.queue.filter((u,i,l)=>l.indexOf(u)===i)),...this.queue.filter((u,i,l)=>l.indexOf(u)!==i)]:this.queue;
    const turn=this.change(),a=this.actor=this.queue.shift(),o=this.open={ticks:[],skip:false,turn};this.ev=[];a.cds=a.cds.map(c=>Math.max(0,c-1));const big=a.side&&this.opts.boss?.35:1;
    for(const s of['burn','poison'])if(a.st[s]&&a.hp>0){const n=Math.max(1,Math.round(s==='burn'?a.st[s].v*.35:a.st[s].v*.16*a.st[s].n+Math.min(a.max*.02,a.st[s].v*.12)*a.st[s].n*big));this.hurt(a,n);o.ticks.push({k:a.k,s,n,down:a.hp<=0})}
    if(a.st.regen)this.heal(a,.07);if(a.hp>0)for(const p of this.pas(a,'turn')){const w=this.side(a.side).sort((x,y)=>x.hp/x.max-y.hp/y.max)[0];if(w.hp<w.max)this.heal(w,p.low)}if(a.hp>0)for(const p of this.pas(a,'ward')){const w=this.side(a.side).sort((x,y)=>x.hp/x.max-y.hp/y.max)[0];this.shield(w,p.p)}
    this.wishing=null;if(a.rest&&a.hp>0&&!a.st.stun){a.rest=0;o.skip=o.rest=true;this.close(a)}else if(a.hp<=0||a.st.stun||a.broken){o.skip=true;o.stun=a.hp>0;o.broken=!!a.broken;if(a.hp>0){if(a.broken){a.broken=0;a.br=a.brMax=Math.round(a.brMax*TIRE)}this.close(a)}}o.ev=this.ev;this.end();return a}
  close(a){for(const s in a.st)if(--a.st[s].t<=0)delete a.st[s]}
  end(){if(!this.side(1).length)this.over='win';else if(!this.side(0).length)this.over='lose'}
  // c0, c1 are synergy actives. j0, j1 are joint ultimates
  partner(a,i){const y=this.syn[i];return y&&y.mem.includes(a.k)?y.mem.map(k=>this.all.find(u=>u.k===k)).find(u=>u!==a&&u.hp>0&&u.en>=100&&!u.st.mute):null}
  move(a,t){const k=a.kit;if(t==='wind')return WIND;if(t[0]==='c')return this.syn[+t[1]]?.def.a;if(t[0]==='j')return this.syn[+t[1]]?.def.j;return t==='strike'?{n:'Strike',on:'one',hits:1,m:1}:t==='ult'?k.u:k.s[+t[1]]}
  can(a,t){if(t==='wind')return!!a.ward&&a.turn!=='frenzy'&&!a.wind&&a.en>=100&&!a.st.mute;if(t[0]==='c'){const y=this.syn[+t[1]];return!!y&&y.cd===0&&y.mem.includes(a.k)&&!a.st.mute&&y.mem.some(k=>k!==a.k&&this.all.find(u=>u.k===k).hp>0)}if(t[0]==='j')return a.en>=100&&!a.st.mute&&!!this.partner(a,+t[1]);return t==='strike'||(t==='ult'?a.en>=100:!!this.move(a,t)&&(a.side?a.cds[+t[1]]===0:this.sp>=cost(this.move(a,t))))&&!a.st.mute}
  role(u){return u.side?'':byId[u.id].role}
  spark(n){this.sp=Math.max(0,Math.min(SPARK_MAX,this.sp+n))}
  // charged allies who could use an ultimate right now
  charged(){return this.over?[]:this.side(0).filter(u=>u.en>=100&&!u.st.mute)}
  hit(a,d,m,pierce=0){const K=this.pas(a,'vs'),df=d.def*(1-pierce)*(d.st.crack?.6:1),e=edge(a.el,d.el),cr=.12+this.pas(a,'crit').reduce((x,p)=>x+p.up,0)+(this.role(a)==='Marksman'?.1:0),crit=this.rng()<cr;let up=1;if(d.broken&&this.role(a)==='Finisher')up+=.25;for(const p of K)if(d.st[p.st])up+=p.up;if(d.hp>d.max*.8)for(const p of this.pas(a,'fresh'))up+=p.up;if(d.hp<d.max*.35)up+=this.sum(a,'execute');if(a.st.power)up*=1.25;if(a.st.weak)up*=.75;if(d.st.mark)up*=1.2;if(d.st.guard)up*=.65;if(d.broken)up*=BROKEN;if(a.side&&this.round>FURY)up*=1+(this.round-FURY)*.15;const gap=Math.min(GAP_MAX,a.side?a.lv-d.lv:d.lv-a.lv);if(gap>0)up*=a.side?1+GAP*gap:1-GAP*gap;if(d.turn==='frenzy')up*=FRENZY_UP;if(d.turn==='shell'&&!d.broken)up*=SHELL;else if(d.ward&&!d.broken)up*=1-WARD;if(this.opts.seams){if(a.side){if(a.loose)up*=SEAM_SOFT;if(this.helper(a,'serg'))up*=SJOBS.serg.up;if(byId[a.id].job==='bolt'&&this.job(a))up*=SJOBS.bolt.up}else if(this.cutting){const c=this.cutting;up*=c.set.has(d.k)?SEAM_UP:SEAM_OFF;if(c.on!=='all'&&c.on!=='rand'&&!c.big&&byId[d.id].job!=='wall'&&this.helper(d,'wall'))up*=SJOBS.wall.up;if(c.on==='all'&&byId[d.id].job==='brute'&&this.job(d))up*=SJOBS.brute.up}}const read=!a.side&&this.expected&&!this.cutting?.set.has(d.k);if(read)up*=READ_OFF;if(!a.side&&this.chain)up*=1+CHAIN_UP*Math.min(CHAIN_MAX,this.chain);
    const n=Math.max(1,Math.round(a.atk*m*e*up*(100/(100+df*.6))*(.95+this.rng()*.1)*(crit?1.5:1)*(a.side?1.1:1))),r=this.hurt(d,n);d.en=Math.min(100,d.en+10);
    if(d.hp>0)for(const p of this.pas(d,'hurt')){if(p.en)d.en=Math.min(100,d.en+p.en);if(p.back&&this.rng()<p.chance)this.add(a,...p.back,d)}if(d.hp>0)for(const p of this.pas(a,'hit'))if(this.rng()<p.chance)this.add(d,...p.fx,a);if(d.hp<=0)for(const p of this.pas(a,'kill'))a.en=Math.min(100,a.en+p.en);
    return{k:d.k,n,crit,e,block:r.s>0&&!r.real,down:d.hp<=0,took:r.real+r.s,read}}
  // a clever enemy expects the kind of attack it has just seen three times running
  guards(type){return this.mind>2&&this.habit.n>=READ_AT&&(type==='strike'?'strike':'skill')===this.habit.kind}
  // skill levels, bought with coins: a little more from every strike, skill or ultimate
  skill(a,type){return 1+SK_STEP*(a.sk[type==='strike'?0:type==='ult'||type[0]==='j'?2:1]-1)}
  // timing is the tap on the ring. charge, 0 to 1, is how full the player pressed an ultimate
  act(type,target,timing='none',charge=null,who=null){const free=!!who&&!who.side&&(type==='ult'||type[0]==='j'),a=free?who:this.actor;if(!a||a.hp<=0||this.over||!free&&this.open.skip||!this.can(a,type))return null;this.rushed=null;const foes=this.side(1-a.side),t=foes.find(u=>u.k===target)||foes[0],o=this.move(a,type),big=type==='ult'||type[0]==='j',mate=type[0]==='j'?this.partner(a,+type[1]):null,sl=this.skill(a,type),met=a.side&&big?1-.75*(a.met||0):1,q0=(big&&!a.side?.8+.45*(charge??.5):(a.side?BLOCK:HIT)[timing])*sl*met,hits=[];let q=q0;this.ev=[];this.expected=!a.side&&!!o.m&&!big&&this.guards(type);if(!a.side&&o.m&&!big){const k=type==='strike'?type:'skill';this.habit=this.habit.kind===k?{kind:k,n:this.habit.n+1}:{kind:k,n:1}}if(!a.side&&o.m&&!big)this.chain=timing==='perfect'?this.chain+1:timing==='good'||this.opts.run?.safe?this.chain:0;if(timing==='perfect'){this.st.perfect++;const w=a.side?t:a;w.en=Math.min(100,w.en+(a.side?15:5)+this.sum(w,'perfect','en'));if(!a.side&&a.used.quick!==this.round){const n=(this.pas(a,'quick').length?1:0)+(this.role(a)==='Skirmisher'?1:0);if(n){a.used.quick=this.round;this.spark(n)}}}this.st.turns++;
    // which seams this attack cuts is settled before the first hit
    const cut=new Set(this.opts.seams&&!a.side&&o.m?(o.on==='one'?[t]:foes).filter(f=>cutsSeam(f.seam,type,a.el)).map(f=>f.k):[]);this.cutting=this.opts.seams&&!a.side&&o.m?{set:cut,on:o.on,big}:null;
    if(type==='wind'){a.wind=1;a.en=100;a.br=Math.max(a.br,Math.ceil(a.brMax*.7))}else if(big){a.en=this.sum(a,'keep','en');if(mate)mate.en=this.sum(mate,'keep','en')}else a.en=Math.min(100,a.en+(a.side?type==='strike'?30:20:type==='strike'?18:24));if(type[0]==='c')this.syn[+type[1]].cd=ACTIVE_CD;if(type==='strike')for(const p of this.pas(a,'link'))for(const u of this.side(a.side))if(u!==a)u.en=Math.min(100,u.en+p.en);if(!a.side&&type==='strike')this.spark(1);if(type[0]==='s'&&type!=='strike'&&type!=='wind'){if(a.side)a.cds[+type[1]]=o.cd;else{this.spark(-cost(o));if(this.role(a)==='Warden'){const w=this.side(0).sort((x,y)=>x.hp/x.max-y.hp/y.max)[0];this.heal(w,.06)}}}
    // what a card's rule adds before the blow: sparks thrown in, or the anger of the wounded
    const tw=a.side?null:o.twist;if(tw&&o.m&&(tw.allin||tw.rage)){let up=1;if(tw.allin&&this.sp){up+=tw.allin*this.sp;this.spark(-this.sp)}if(tw.rage&&a.hp<a.max/2)up+=tw.rage;q=q0*up}
    if(o.m){if(o.on==='rand')for(let i=0;i<o.hits;i++){const l=this.side(1-a.side);if(l.length)hits.push(this.hit(a,l[Math.floor(this.rng()*l.length)],o.m*q,o.pierce))}
      else for(const f of o.on==='all'?foes:[t])for(let i=0;i<o.hits;i++)if(f.hp>0)hits.push(this.hit(a,f,o.m*q*(o.on==='one'&&this.role(a)==='Duelist'?1.2:1)*(mate?(1+mate.atk/a.atk)/2:1)*(big&&o.on==='all'&&foes.length===1?1.35:1),o.pierce));
      for(const k of new Set(hits.map(h=>h.k)))for(const[s,n,c]of o.fx||[])if(this.rng()<c)this.add(this.all.find(u=>u.k===k),s,n,a);
      if(type==='strike'){for(const p of this.pas(a,'echo'))if(t.hp>0)hits.push({...this.hit(a,t,p.m*q),extra:1});for(const p of this.pas(a,'cleave'))for(const f of foes)if(f!==t&&f.hp>0)hits.push({...this.hit(a,f,p.m*q),extra:1})}
      if(!a.side&&type==='strike'&&t.hp>0&&a.hp>0&&byId[t.id].job==='pike'&&this.job(t))hits.push({...this.hit(t,a,SJOBS.pike.m),back:1});
      if(!a.side&&!big)for(const f of foes)if(f.turn==='thorn'&&f.hp>0&&a.hp>0&&!f.broken&&!cut.has(f.k)&&hits.some(h=>h.k===f.k))hits.push({...this.hit(f,a,THORN_M),back:1});
      if(a.side&&timing==='perfect')for(const p of this.pas(t,'counter'))if(t.hp>0&&a.hp>0)hits.push({...this.hit(t,a,p.m),back:1});
      if(a.side&&timing==='perfect'&&t.hp>0){this.st.parry++;this.spark(1);if(a.hp>0){hits.push({...this.hit(t,a,PARRY_M*(this.role(t)==='Duelist'?2:1)),back:1,parry:1});this.chip(a,2,t)}}}
    if(a.side&&a.wind&&type==='ult'){a.wind=0;for(const f of foes)if(f.hp>0){const n=Math.round(f.max*BLOW*met*BLOWB[timing]*(f.st.guard?.5:1)),r=this.hurt(f,n);hits.push({k:f.k,n,crit:true,e:1,down:f.hp<=0,took:r.real+r.s,extra:1})}}
    a.met=0;if(a.side&&big)a.held=0;if(tw)this.twist(a,tw,foes,hits,q,o,t,timing);
    if(!a.side)for(const k of new Set(hits.filter(h=>!h.back).map(h=>h.k)))this.chip(this.all.find(u=>u.k===k),(tw?.bite||0)+bite(type)+(timing==='perfect'?1:0)+(this.role(a)==='Vanguard'?1:0)+(this.opts.run?.bite||0)+(cut.has(k)?SEAM_BITE:0),a);
    this.cutting=null;this.expected=false;if(!a.side&&timing==='perfect')for(const h of hits)if(!h.back){const f=this.all.find(u=>u.k===h.k);if(f.hid&&!cut.has(f.k))f.hid=0}let cutN=0;for(const h of hits)if(cut.delete(h.k)){cutN++;const f=this.all.find(u=>u.k===h.k);this.ev.unshift({t:'cut',k:f.k,s:f.seam});if(f.hp>0){f.loose=1;this.reseam(f)}}if(a.side&&o.m)a.loose=0;if(cutN){this.st.cuts+=cutN;if(!big)this.spark(1)}
    const sum=hits.reduce((x,h)=>x+(h.back?0:h.took),0),dr=(o.drain||0)+this.pas(a,'leech').reduce((x,p)=>x+p.up,0);if(dr&&sum&&a.hp>0)this.heal(a,sum*dr/a.max);if(a.turn==='drain'&&sum&&timing!=='perfect'&&a.hp>0)this.heal(a,sum*DRAIN/a.max);
    this.give(a,{heal:o.heal&&o.heal*sl,clean:o.clean,shield:o.shield,sqShield:o.sqShield,self:(o.self||[]).map(([s,n])=>[s,n+1]),sq:o.sq});if(!free)this.close(a);this.end();return{a,type,o,hits,ev:this.ev,target:t.k,timing,mate}}
  // what a card's rule adds after the move has landed. o is the move, t its target. The words are in TWIST in cards.js
  twist(a,w,foes,hits,q,o,t,timing){const left=()=>foes.filter(f=>f.hp>0),struck=new Set(hits.filter(h=>!h.back).map(h=>h.k)),low=l=>l.reduce((x,y)=>y.hp/y.max<x.hp/x.max?y:x);
    if(w.ace&&timing==='perfect'&&t.hp>0)hits.push({...this.hit(a,t,o.m*w.ace*q,o.pierce),sig:1});
    if(w.tip&&timing==='perfect')this.spark(w.tip);
    if(w.spread)for(const s in t.st)if(!STATUS[s].good&&s!=='stun')for(const f of left())if(f!==t)this.add(f,s,w.spread,a);
    if(w.leap){const l=left().filter(f=>!struck.has(f.k)),go=(l.length?l:left()).slice(0,2);for(const f of go)hits.push({...this.hit(a,f,o.m*w.leap*q,o.pierce),sig:1})}
    if(w.sap)for(const f of left())if(struck.has(f.k)&&!f.wind){const n=Math.min(f.en,w.sap);f.en-=n;a.en=Math.min(100,a.en+Math.round(n/3))}
    if(w.cheer)for(const u of this.side(a.side))if(u!==a)u.en=Math.min(100,u.en+w.cheer);
    if(w.tend)this.heal(low(this.side(a.side)),w.tend);
    if(w.raise&&!a.used.raise){const u=this.all.find(x=>x.side===a.side&&x.hp<=0);if(u){a.used.raise=1;u.hp=Math.round(u.max*w.raise);u.st={};u.en=0;this.ev.push({t:'heal',k:u.k,n:u.hp},{t:'passive',k:u.k,n:'Stands up'})}}
    if(w.again)for(const f of left())hits.push({...this.hit(a,f,o.m*w.again*q*(f.st.mark?1.3:1),o.pierce),sig:1});
    if(w.detonate)for(const f of left())if(f.st.burn){hits.push({...this.hit(a,f,w.detonate*q,.3),sig:1})}
    if(w.cull)for(const f of left()){const c=f.max*(this.opts.boss?w.cull/2:w.cull);if(f.hp<=c){if(this.opts.boss)hits.push({...this.hit(a,f,w.cull*4*q,.5),sig:1});else{const n=f.hp;f.sh=0;f.used.last=f.used.save=1;f.hp=0;f.st={};this.st.dmg+=n;hits.push({k:f.k,n,crit:true,e:1,down:true,took:n,sig:1})}}}
    if(w.encore){const n=foes.filter(f=>f.hp<=0).length;if(n)a.en=Math.min(90,a.en+w.encore*n)}
    if(w.sparks&&!a.side)this.spark(w.sparks);
    if(w.revive)for(const u of this.all)if(u.side===a.side&&u.hp<=0){u.hp=Math.round(u.max*w.revive);u.st={};u.en=0;this.ev.push({t:'heal',k:u.k,n:u.hp},{t:'passive',k:u.k,n:'Stands up'})}}
  // takes n off an enemy's break bar, double with the winning element
  chip(f,n,by){if(f.hp<=0||f.broken||!f.side)return;f.br=Math.max(0,f.br-Math.round(n*(edge(by.el,f.el)>1?2:1)));if(!f.br){f.broken=1;if(f.turn==='shell')f.turn='';if(f.wind){f.wind=0;f.en=0;this.ev.push({t:'passive',k:f.k,n:'Interrupted!'})}by.en=Math.min(100,by.en+15);this.st.breaks++;this.rushed={k:f.k,by:by.k};this.ev.push({t:'break',k:f.k})}}
  // who may follow up on the enemy that just broke: the three hardest hitters, without the one who broke it
  rushers(){const r=this.rushed,f=r&&this.all.find(u=>u.k===r.k);return f&&f.hp>0&&!this.over?this.side(0).filter(u=>u.k!==r.by&&!u.st.stun).sort((x,y)=>y.atk-x.atk).slice(0,RUSH_N):[]}
  // one ally of the rush. A missed tap does nothing
  rush(u,timing){const f=this.all.find(x=>x.k===this.rushed?.k);if(!f||f.hp<=0||timing==='none')return null;this.ev=[];const h=this.hit(u,f,RUSH_M*HIT[timing]);u.en=Math.min(100,u.en+6);if(timing==='perfect')this.st.perfect++;this.end();return{a:u,hits:[h],ev:this.ev}}
  // the allies who could meet an enemy's ultimate with their own
  clashers(){return this.charged().filter(u=>!u.st.stun)}
  // u throws an ultimate against the one foe is letting go of. v, 0 to 1, is how hard the player pushed. A win turns it back and takes the enemy's turn;
  // otherwise the blow still comes, weaker the harder they pushed
  clash(u,foe,v){if(!u||u.hp<=0||u.en<100||foe.hp<=0)return null;this.ev=[];this.rushed=null;u.en=this.sum(u,'keep','en');this.st.clash++;const win=v>=CLASH_WIN,hits=[];if(!win){foe.met=v;return{a:u,win,hits,ev:this.ev}}
    const o=u.kit.u,m=Math.max(1.6,(o.m||1.6)*Math.min(3,o.hits||1)*CLASH_M*(o.on==='one'?1:1.25));foe.en=0;foe.wind=0;hits.push(this.hit(u,foe,m*(.8+.45*v),o.pierce));this.chip(foe,5,u);this.close(foe);this.end();return{a:u,win,hits,ev:this.ev}}
  // a fighter speaks up, or null. Only asked at the start of one of the player's turns
  wish(){if(!this.opts.ask||this.over||this.round<2||this.round<this.askAt||this.wishing)return this.wishing;const l=wishes(this);if(!l.length)return null;const[u,kind,to]=l[Math.floor(this.rng()*l.length)];this.asked.add(u.id+kind);this.askAt=this.round+ASK_GAP;return this.wishing={k:u.k,kind,to:to.k}}
  // the player's answer. Both are worth something, and both are remembered
  answer(yes){const w=this.wishing;this.wishing=null;const u=w&&this.all.find(x=>x.k===w.k),t=w&&this.all.find(x=>x.k===w.to);if(!u||u.hp<=0||this.over)return null;this.ev=[];this.rushed=null;this.st.asks++;this.heard[u.id]=(this.heard[u.id]||0)+1;const r={u,t,kind:w.kind,yes,hits:[],ev:this.ev};
    if(!yes)this.spark(1);
    else if(w.kind==='cover'){this.cover={from:u.k,to:t.k};this.add(u,'guard',2)}
    else if(w.kind==='finish'){if(t.hp>0){r.hits.push(this.hit(u,t,FREE_M));if(t.hp<=0)u.en=Math.min(100,u.en+25);else this.chip(t,2,u)}}
    else if(w.kind==='risk'){u.hp=Math.max(1,u.hp-Math.round(u.max*.15));u.en=Math.min(100,u.en+45)}
    else if(w.kind==='rest'){u.rest=1;this.heal(u,.25);this.add(u,'guard',2)}
    else if(w.kind==='anger'){this.fell=null;u.en=Math.min(100,u.en+50);this.add(u,'power',3);this.add(u,'crack',2,u)}
    else if(w.kind==='give'){u.en=Math.max(0,u.en-30);this.spark(2)}
    this.end();return r}
  // what an enemy means to do on its next turn, so the player can plan: strike, skill, help or ult. Broken and stunned enemies do nothing
  intent(u){if(u.hp<=0)return null;if(u.broken||u.st.stun)return'none';if(u.wind&&!u.st.mute)return'blow';if(u.st.mute)return'strike';if(u.en>=100){if(!this.mind||think(this,u,false).type==='ult'||u.ward)return u.ward&&u.turn!=='frenzy'?'wind':'ult'}if(this.mind){const t=think(this,u,false).type;return t==='strike'?t:this.move(u,t).m?'skill':'help'}const hurt=this.side(u.side).some(x=>x.hp<x.max*.7),l=u.kit.s.filter((o,i)=>u.cds[i]<=1&&!(o.heal&&!hurt)).reverse();return l.length?l[0].m?'skill':'help':'strike'}
  // the move behind that badge
  nextMove(u){if(this.mind)return this.move(u,think(this,u,false).type);const i=this.intent(u);return i==='strike'?this.move(u,'strike'):u.kit.s.filter((o,k)=>u.cds[k]<=1&&o.m).at(-1)}
  // whom an enemy goes for: a weighted draw, so twice the weight really is twice as often
  prey(foes,score){const w=foes.map(f=>score(f)**2*(AGGRO[byId[f.id].role]||1)*(f.i>2?BACK_ROW:1));let x=this.rng()*w.reduce((p,q)=>p+q,0);return foes[w.findIndex(q=>(x-=q)<0)]||foes.at(-1)}
  // a sensible use of a charged ally, for suggestions and for the robots: {who, type} or null
  burst(){for(const u of this.charged()){const j=this.syn.findIndex((y,i)=>this.can(u,'j'+i));if(j>=0)return{who:u,type:'j'+j};return{who:u,type:'ult'}}return null}
  // the best use of a turn when there are seams: weighs every move against every enemy
  read(a){const mine=this.side(0),foes=this.side(1),low=Math.min(...mine.map(u=>u.hp/u.max)),el=a.el;let best=null;for(const type of['strike',...a.kit.s.map((o,i)=>'s'+i)]){if(!this.can(a,type))continue;const o=this.move(a,type),pay=type==='strike'?.35:-.3*cost(o);if(!o.m){const v=pay+(o.heal?(low<.45?3:low<.65?1.2:-1):this.round<3?.9:.3);if(!best||v>best.v)best={v,type,target:foes[0].k};continue}for(const t of o.on==='one'?foes:[foes[0]]){let v=pay;for(const f of o.on==='one'?[t]:foes){const c=!f.hid&&cutsSeam(f.seam,type,el),j=byId[f.id].job;let x=o.m*o.hits*(o.on==='rand'?1/foes.length:1)*edge(el,f.el)*(c?SEAM_UP:f.hid?1:SEAM_OFF)*(f.broken?BROKEN:1)*(f.ward&&!f.broken?1-WARD:1);if(o.on==='one'&&j!=='wall'&&this.helper(f,'wall'))x*=.55;if(o.on==='all'&&j==='brute'&&this.job(f))x*=.5;x+=(c?.5:0)+(c&&!f.loose&&o.on==='one'&&this.queue.includes(f)?.45:0)+(f.hp<f.max*.35?.4:0)+(f.wind||f.br&&f.br<5?.5:0)*(c?1.5:.6)+(['wall','serg','bolt'].includes(j)?.25:0);if(j==='pike'&&type==='strike'||f.turn==='thorn'&&!c)x-=.3;v+=x}if(!best||v>best.v)best={v,type,target:t.k}}}return best}
  plan(a){const p=this.choose(a);if(a.side)p.target=this.lands(p.target);return p}
  choose(a){if(a.side&&this.mind){const p=think(this,a);if(p.type!=='ult'&&a.en>=100)a.held=1;return p}if(this.opts.seams&&!a.side&&this.actor===a){const co=this.syn.findIndex((y,i)=>this.can(a,'c'+i)),r=this.read(a);if(r)return{type:co>=0&&this.round%4===2?'c'+co:r.type,target:r.target}}const foes=this.side(1-a.side),mine=this.side(a.side),score=f=>edge(a.el,f.el)/(f.hp/f.max+.35)*(f.st.mark?1.2:1)*(this.sharp&&f.side&&f.wind?6:1),t=a.side?(this.opts.seams&&foes.find(f=>f.k===a.aim))||this.prey(foes,score):foes.slice().sort((x,y)=>score(y)-score(x))[0],hurt=mine.some(u=>u.hp<u.max*.7);let type='strike';const co=a.side?-1:this.syn.findIndex((y,i)=>this.can(a,'c'+i));if(a.side&&this.can(a,'wind'))type='wind';else if(a.side&&this.can(a,'ult'))type='ult';else{const l=a.kit.s.map((o,i)=>['s'+i,o]).filter(([k,o])=>this.can(a,k)&&!(o.heal&&!hurt)).reverse();if(l.length)type=l[0][0];if(co>=0&&this.round%4===2)type='c'+co}return{type,target:t.k}}
}
