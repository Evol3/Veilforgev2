// What brings a player back: stamina and player level, the gift box, weekly and one-time missions, the Veil Pass and the banner festival.
// Nothing here takes real money. Every number that shapes the economy is at the top of its part.
import {byId} from './data.js';
import {liveBanner,BANNERS,daysLeft} from './gacha.js';
import {weekOf} from './events.js';
import {CHAPTERS,STORY_V} from './story.js';
import {RELIC_ST} from './gear.js';
const num0=(v,b=1e15)=>Number.isFinite(v)?Math.min(b,Math.max(0,Math.floor(v))):0;
// hands over any mix of rewards
export const GOODS=['gems','dust','ore','shards','tok','tea','brew','coins'];
export const giveAll=(s,g)=>{const n={...s};for(const k of GOODS)if(g[k])n[k]=(n[k]||0)+g[k];return n};
// ---------- stamina ----------
// One point every five minutes. Every fight takes five when it starts, and gives them back if you don't win. The first two story chapters are free, so a new player can settle in
export const ST_MIN=5,ST_OVER=999,WIN_COIN=6,TEA=40,BUYS=6,BUY_PRICE=[50,50,100,100,150,150];
export const COST_ST=5,TRIAL_ST=25,FREE_CH=2;
export const lvNeed=lv=>50+lv*15;
export function playerLv(x){let lv=1;while(lv<99&&x>=lvNeed(lv)){x-=lvNeed(lv);lv++}return{lv,x,need:lvNeed(lv)}}
export const CAMP_ST=6;
// the camp kitchen adds to it, see CAMP in trail.js
export const stMax=s=>Math.min(200,98+2*playerLv(s.pxp).lv)+(s.camp?.cook||0)*CAMP_ST;
export function staminaAt(s,now){const m=stMax(s);if(s.st>=m||!s.stAt)return{n:s.st,next:0};const t=ST_MIN*6e4,k=Math.max(0,Math.floor((now-s.stAt)/t)),n=Math.min(m,s.st+k);return{n,next:n>=m?0:Math.max(0,Math.min(t,s.stAt+(k+1)*t-now))}}
// writes the regrown points down, so the clock starts from here
export function settle(s,now){const a=staminaAt(s,now),t=ST_MIN*6e4;return{...s,st:a.n,stAt:s.stAt>now||!s.stAt||!a.next?now:now-(t-a.next)}}
export const costOf=g=>g.read?0:g.kind==='story'&&CHAPTERS[FREE_CH]&&g.i<CHAPTERS[FREE_CH].from?0:g.kind==='map'?g.cost:g.kind==='trial'?g.paid?0:TRIAL_ST:g.kind==='run'||g.kind==='duel'?0:g.kind==='relic'?RELIC_ST:COST_ST;
// hold remembers what the fight in progress took, so a closed app gives it back too
export function payIn(s,c,now){const n=settle(s,now);return n.st<c?null:{...n,st:n.st-c,hold:c,stAt:n.st>=stMax(n)?now:n.stAt}}
export const giveBack=s=>s.hold?{...s,st:Math.min(ST_OVER,s.st+s.hold),hold:0}:s;
// A finished fight: keeps the stamina if it was won, earns player experience and festival points. A new level fills the bar
export function played(s,cost,win,now,day){let n=rollWeek(settle(win?{...s,hold:0}:giveBack(s),now),day);const before=playerLv(n.pxp).lv;n={...n,coins:n.coins+(win?cost*WIN_COIN:0),pxp:n.pxp+(win?10:2),wk:{...n.wk,win:n.wk.win+(win?1:0),st:n.wk.st+cost},fest:{...n.fest,p:n.fest.p+cost}};const lv=playerLv(n.pxp).lv;if(lv>before)n={...n,st:Math.min(ST_OVER,n.st+stMax(n)),stAt:now};return{save:n,up:lv>before?lv:0}}
export function drink(s,k,now){if(!s[k]||!['tea','brew'].includes(k))return null;const n=settle(s,now);return{...n,[k]:n[k]-1,st:Math.min(ST_OVER,n.st+(k==='tea'?TEA:stMax(n)))}}
export const buysLeft=(s,day)=>BUYS-(s.buyDay===day?s.buys:0);
export const buyPrice=(s,day)=>BUY_PRICE[BUYS-buysLeft(s,day)];
export function buyStamina(s,now,day){const p=buyPrice(s,day);if(buysLeft(s,day)<=0||s.gems<p)return null;const n=settle(s,now);return{...n,gems:n.gems-p,st:Math.min(ST_OVER,n.st+stMax(n)),buys:BUYS-buysLeft(s,day)+1,buyDay:day}}
// ---------- weeks ----------
export const freshWk=()=>({w:0,win:0,st:0,floor:0,day:0}),freshFest=()=>({w:0,p:0,got:0});
// banners change on Monday, and the festival and weekly missions change with them
export function rollWeek(s,day){const w=weekOf(day);if(w<=s.wk.w)return s;return{...s,wk:{...freshWk(),w},fest:{...freshFest(),w},wdone:[]}}
export const WEEKLY=[{id:'win',t:'Win 20 battles',n:20,g:{gems:150}},{id:'st',t:'Use 200 stamina',n:200,g:{gems:200,tea:2}},{id:'floor',t:'Clear 5 new tower floors',n:5,g:{gems:150,ore:60}},{id:'day',t:'Finish every daily mission on 4 days',n:4,g:{gems:250,brew:1}}];
const aim=(id,t,n,f,g)=>({id,t,n,f,g}),best=s=>Math.max(...Object.values(s.units).map(u=>u.lv));
export const GOALS=[aim('team','Fill a squad with five fighters',5,s=>s.squad.length,{gems:100}),aim('ch1','Finish the first chapter',1,s=>+(s.story.at>=CHAPTERS[0].size),{gems:200,tea:1}),aim('lv10','Raise a fighter to level 10',10,best,{dust:150}),aim('pull30','Summon 30 times',30,s=>s.pulls,{gems:200}),aim('t10','Beat the first tower guardian',10,s=>s.tower,{gems:300,brew:1}),aim('own12','Own 12 fighters',12,s=>Object.keys(s.units).length,{gems:200}),aim('st8','Clear the Gate Road',8,s=>s.cleared,{gems:200,ore:80}),aim('star','Give a fighter a star',1,s=>Math.max(...Object.values(s.units).map(u=>u.star)),{shards:60}),aim('lv30','Raise a fighter to level 30',30,best,{gems:300,dust:200}),aim('st16','Beat the Ashen Legion',16,s=>s.cleared,{gems:500}),aim('t30','Reach tower floor 30',30,s=>s.tower,{gems:500,brew:2}),aim('own24','Own 24 fighters',24,s=>Object.keys(s.units).length,{gems:500}),aim('t50','Clear the whole tower',50,s=>s.tower,{gems:1000,shards:200})];
export const progOf=(s,kind,m)=>Math.min(m.n,kind==='week'?s.wk[m.id]:m.f(s));
const doneKey={week:'wdone',goal:'goals'},listOf={week:WEEKLY,goal:GOALS};
export const canTake=(s,kind,m)=>progOf(s,kind,m)>=m.n&&!s[doneKey[kind]].includes(m.id);
export const anyTake=(s,kind)=>listOf[kind].some(m=>canTake(s,kind,m));
export function takeMission(s,kind,id){const m=listOf[kind]?.find(x=>x.id===id);if(!m||!canTake(s,kind,m))return null;return{...giveAll(s,m.g),[doneKey[kind]]:[...s[doneKey[kind]],id]}}
// ---------- the festival: a week of rewards for playing while a banner is open ----------
export const FEST=[{at:20,g:{gems:100}},{at:50,g:{tea:1,dust:100}},{at:90,g:{gems:200}},{at:150,g:{gems:250,tea:1}},{at:225,g:{gems:300,ore:100}},{at:325,g:{gems:500,shards:50}}];
export const festReady=s=>s.fest.got<FEST.length&&s.fest.p>=FEST[s.fest.got].at;
export function takeFest(s){let n=s;while(festReady(n))n={...giveAll(n,FEST[n.fest.got].g),fest:{...n.fest,got:n.fest.got+1}};return n===s?null:n}
// ---------- the Veil Pass: thirty days of small daily gifts, bought with gems ----------
export const PASS={price:600,days:30,g:{gems:60,dust:40,tea:1}};
export const passLeft=(s,day)=>Math.max(0,s.pass.end-day);
export const passReady=(s,day)=>passLeft(s,day)>0&&s.pass.last<day;
export function buyPass(s,day){if(passLeft(s,day)>0||s.gems<PASS.price)return null;return{...s,gems:s.gems-PASS.price,pass:{end:day+PASS.days,last:0}}}
export function takePass(s,day){return passReady(s,day)?{...giveAll(s,PASS.g),pass:{...s.pass,last:day}}:null}
// ---------- the gift box ----------
// Gifts to everyone: add one here for a new event, an apology or a celebration. from and to are day numbers, from dayOf(Date.UTC(y,m-1,d))
export const SENT=[{id:'v08',from:20803,to:20803+30,t:'The Rift Tower is open',b:'Five armies, fifty floors. Have some stamina on us.',g:{gems:300,tea:3}}];
export function mails(s,day){const w=weekOf(day),b=BANNERS[liveBanner(day)],h=byId[b.head],l=SENT.filter(m=>day>=m.from&&day<=m.to).map(m=>({...m,left:m.to-day+1}));
  l.push({id:'ban-'+w,t:`${h.name} is here`,b:`A gift for the opening of ${b.name}.`,g:{gems:200,tea:1},left:daysLeft(day)});
  for(const c of CHAPTERS)if(s.story.at>=c.from+c.size)l.push({id:`ch${STORY_V}-${c.n}`,t:`Chapter ${c.n} finished`,b:c.title,g:{gems:150,tea:1}});
  const lv=playerLv(s.pxp).lv;for(let k=5;k<=lv;k+=5)l.push({id:'lv-'+k,t:`Player level ${k}`,b:'A reward for coming this far.',g:{gems:100,brew:1}});
  return l.filter(m=>!s.got.includes(m.id))}
export function takeMail(s,day,id){const l=mails(s,day).filter(m=>id==='all'||m.id===id);if(!l.length)return null;let n=s;for(const m of l)n=giveAll(n,m.g);const w=weekOf(day);return{n:l.length,save:{...n,got:[...n.got,...l.map(m=>m.id)].filter(x=>!x.startsWith('ban-')||+x.slice(4)>=w)}}}
export const total=l=>l.reduce((t,m)=>{for(const k in m.g)t[k]=(t[k]||0)+m.g[k];return t},{});
// ---------- saving ----------
export const freshLife=()=>({st:100,stAt:0,hold:0,pxp:0,tea:2,brew:0,buys:0,buyDay:0,pass:{end:0,last:0},got:[],wk:freshWk(),fest:freshFest(),wdone:[],goals:[],seen:{news:'',pop:0,seam:0,map:0,ask:0,mind:0}});
export function cleanLife(s,o){for(const k of['stAt','hold','buys','buyDay','brew'])s[k]=num0(o[k]);s.tea=o.tea===undefined?s.tea:num0(o.tea);
  // players from before levels start at the level their progress is worth
  s.pxp=o.pxp===undefined?s.story.at*10+s.cleared*10:num0(o.pxp,1e7);s.st=o.st===undefined?stMax(s):num0(o.st,ST_OVER);
  for(const k of['pass','wk','fest'])for(const f in s[k])s[k][f]=num0(o[k]?.[f]);s.fest.got=Math.min(FEST.length,s.fest.got);
  const ids=(l,ok)=>(Array.isArray(l)?l:[]).filter((x,i,a)=>typeof x==='string'&&x.length<24&&ok(x)&&a.indexOf(x)===i);s.got=ids(o.got,()=>true).slice(-400);s.wdone=ids(o.wdone,x=>WEEKLY.some(m=>m.id===x));s.goals=ids(o.goals,x=>GOALS.some(m=>m.id===x));
  s.seen={news:typeof o.seen?.news==='string'?o.seen.news.slice(0,24):'',pop:num0(o.seen?.pop),seam:o.seen?.seam?1:0,map:o.seen?.map?1:0,ask:o.seen?.ask?1:0,mind:Math.min(4,num0(o.seen?.mind))};return s}
