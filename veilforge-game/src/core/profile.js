// The player's profile: time played, days in a row, what happened in every fight, favourites and titles.
// Counting began in 0.23.0. Fights before that were never written down, so they are not guessed at.
import {UNITS,STAGES,byId} from './data.js';
import {STORY_LEN,CHAPTERS} from './story.js';
import {TOWER_LEN} from './tower.js';
import {WEAPONS} from './weapons.js';
import {CARDS} from './cards.js';
import {playerLv} from './life.js';
import {starsOf,STAR_MAXES} from './marks.js';
import {RELICS} from './gear.js';
import {bondLv} from './bond.js';
export const FAVS=3,IDLE=300;
export const FIGHTK={story:'Story',stage:'Roads',tower:'Rift Tower',trial:'Trials',raid:'Raids',relic:'Reliquary',map:'Story roads',fair:'Events',run:'Rift Runs'};
const SUMS=['sec','days','streak','top','last','since','perfect','parry','breaks','dmg','best'];
// since and last are day numbers. fav: up to three, the first is the main one. hub: the main favourite stands on the hub instead of the squad's leader
export const freshMe=()=>({me:{sec:0,days:0,streak:0,top:0,last:0,since:0,perfect:0,parry:0,breaks:0,dmg:0,best:0,k:{},who:{},fav:[],hub:false,title:'new'}});
// the first screen of a day. A clock turned back changes nothing
export function visit(s,day){const m=s.me;if(day<=m.last)return s;const streak=m.last===day-1?m.streak+1:1;return{...s,me:{...m,last:day,since:m.since||day,days:m.days+1,streak,top:Math.max(m.top,streak)}}}
export const addTime=(s,sec)=>({...s,me:{...s.me,sec:s.me.sec+Math.max(0,Math.floor(sec))}});
// a finished fight. st is the battle's own count. A fight that was left isn't counted
export function noteFight(s,kind,win,who,st){const m=s.me,w={...m.who},k=m.k[kind]||[0,0],v=win?1:0;for(const id of who){const x=w[id]||[0,0];w[id]=[x[0]+1,x[1]+v]}return{...s,me:{...m,who:w,k:{...m.k,[kind]:[k[0]+1,k[1]+v]},perfect:m.perfect+st.perfect,parry:m.parry+st.parry,breaks:m.breaks+st.breaks,dmg:m.dmg+Math.round(st.dmg),best:Math.max(m.best,Math.round(st.dmg))}}}
// a raid is about damage and not about winning, so it stays out of the wins
export function fights(s){let n=0,win=0,f=0;for(const k in s.me.k){const[a,b]=s.me.k[k];n+=a;if(k!=='raid'){f+=a;win+=b}}return{n,win,rate:f?win/f:0}}
export const mostUsed=s=>Object.entries(s.me.who).map(([id,[n,w]])=>({id,n,w})).sort((a,b)=>b.n-a.n||b.w-a.w||(a.id<b.id?-1:1));
export const mainFav=s=>s.me.fav[0]||mostUsed(s)[0]?.id||s.squad[0];
export const hubWho=s=>s.me.hub&&s.me.fav[0]||s.squad[0];
// adds a favourite, or takes it away. null when there are three already
export function setFav(s,id){const f=s.me.fav;if(!s.units[id])return null;if(!f.includes(id)&&f.length>=FAVS)return null;const fav=f.includes(id)?f.filter(x=>x!==id):[...f,id];return{...s,me:{...s.me,fav,hub:s.me.hub&&fav.length>0}}}
export const firstFav=(s,id)=>s.me.fav.includes(id)?{...s,me:{...s.me,fav:[id,...s.me.fav.filter(x=>x!==id)]}}:null;
// hours and minutes, in words
export const playTime=sec=>{const h=Math.floor(sec/3600),m=Math.floor(sec%3600/60);return h?`${h}h ${m}m`:`${m}m`};
const own=s=>Object.keys(s.units).length,ch=(s,n)=>+(s.story.at>=CHAPTERS[n-1].from+CHAPTERS[n-1].size);
// titles are earned by playing. t: how, n: how much, f: how far
const T=(id,n,t,max,f)=>({id,n,t,max,f});
export const TITLES=[T('new','New Binder','Yours from the start',1,()=>1),T('school','Academy Graduate','Finish the first chapter',1,s=>ch(s,1)),T('bell','Keeper of the Fortieth Bell','Finish the story',STORY_LEN,s=>s.story.at),T('climb','Rift Climber','Reach tower floor 25',25,s=>s.tower),T('peak','Top of the Tower','Clear the whole tower',TOWER_LEN,s=>s.tower),T('stars','Stargazer','Earn every battle star',STAR_MAXES,starsOf),T('many','Collector','Own 24 fighters',24,own),T('hand','Perfect Hand','Land 300 perfect taps',300,s=>s.me.perfect),T('wall','Unbroken','Parry 100 blows',100,s=>s.me.parry),T('break','Guardbreaker','Break 200 enemies',200,s=>s.me.breaks),T('hundred','Hundred Battles','Win 100 battles',100,s=>fights(s).win),T('bond','Inseparable','Fight 100 battles with one fighter',100,s=>mostUsed(s)[0]?.n||0),T('heart','True Friend','Reach friendship 5 with a fighter',5,s=>Math.max(0,...Object.keys(s.units).map(id=>bondLv(s,id)))),T('lamps','Lamplighter','From the Longest Night event',1,s=>+!!s.fair.title),T('week','Every Single Day','Play 7 days in a row',7,s=>s.me.top),T('hours','Night Watch','Play for 20 hours',20,s=>Math.floor(s.me.sec/3600))];
export const hasTitle=(s,id)=>{const t=TITLES.find(x=>x.id===id);return!!t&&t.f(s)>=t.max};
export const titleOf=s=>TITLES.find(t=>t.id===s.me.title)||TITLES[0];
export const setTitle=(s,id)=>hasTitle(s,id)?{...s,me:{...s.me,title:id}}:null;
// how far along everything is: name, so far, all, and the screen it belongs to
export const progress4=s=>[['Story',s.story.at,STORY_LEN,'story'],['Road battles',s.cleared,STAGES.length,'stages'],['Battle stars',starsOf(s),STAR_MAXES,'stages'],['Rift Tower',s.tower,TOWER_LEN,'tower'],['Reliquary halls',s.relic+1,RELICS.length,'relic'],['Fighters',own(s),UNITS.length,'roster'],['Weapons',Object.keys(s.w).length,WEAPONS.length,'weapons'],['Ability cards',Object.keys(s.cards).length,CARDS.length,'roster'],['Titles',TITLES.filter(t=>hasTitle(s,t.id)).length,TITLES.length,'titles']];
export const allDone=s=>{const l=progress4(s);return l.reduce((a,x)=>a+Math.min(1,x[1]/x[2]),0)/l.length};
const n9=(v,b=1e12)=>Number.isFinite(v)?Math.min(b,Math.max(0,Math.floor(v))):0,pair=x=>{const n=n9(x?.[0]);return[n,Math.min(n,n9(x?.[1]))]};
export function cleanMe(s,o){const m=freshMe().me,a=o.me&&typeof o.me==='object'?o.me:{};for(const k of SUMS)m[k]=n9(a[k]);for(const k in FIGHTK)if(a.k?.[k])m.k[k]=pair(a.k[k]);for(const id in a.who||{})if(byId[id]&&!byId[id].npc)m.who[id]=pair(a.who[id]);m.fav=(Array.isArray(a.fav)?a.fav:[]).filter((x,i,l)=>s.units[x]&&l.indexOf(x)===i).slice(0,FAVS);m.hub=a.hub===true&&m.fav.length>0;s.me=m;if(TITLES.some(t=>t.id===a.title)&&hasTitle(s,a.title))m.title=a.title;return s}
