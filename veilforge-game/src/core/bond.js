// Friendship: every fighter you own has five levels of it. It grows by fighting together and with small treats bought with coins.
// It never makes anybody stronger. It opens short scenes (bondtalk.js, and later Gemini's) and pays a gift once for each level.
import {byId} from './data.js';
import {giveAll} from './life.js';
import {BONDTALK} from './bondtalk.js';
export const BOND_AT=[0,12,45,100,180,300],BOND_MAX=5,BOND_WIN=2,TREAT_UP=6,TREAT_FAV=12,TREAT_P=120,TREATS_DAY=3;
export const BOND_GIFT=[null,{gems:30},{coins:300,dust:120},{gems:60},{shards:20,ore:80},{gems:100,brew:1}];
export const TREATS=[{id:'tea',n:'Pot of tea'},{id:'bun',n:'Sweet buns'},{id:'book',n:'Old storybook'},{id:'oil',n:'Sword oil'}];
const LOVES={toma:'book',brine:'oil',lunette:'bun',aoi:'oil',vorr:'tea',kael:'bun',seraphine:'book',wynn:'tea',pell:'bun',nyxara:'tea',halden:'tea',puck:'oil',ylva:'tea',mira:'oil',jin:'tea',rook:'book',ivyne:'book'};
export const loves=id=>LOVES[id]||TREATS[[...id].reduce((a,c)=>a+c.charCodeAt(0),0)%TREATS.length].id;
export const freshBond=()=>({bond:{day:0,n:0,p:{},got:{},read:[]}});
export const bondPts=(s,id)=>s.bond.p[id]||0;
export const bondLv=(s,id)=>{const p=bondPts(s,id);let l=0;while(l<BOND_MAX&&p>=BOND_AT[l+1])l++;return l};
export const addBond=(s,ids,n)=>{const p={...s.bond.p};for(const id of ids)if(s.units[id])p[id]=Math.min(BOND_AT[BOND_MAX],(p[id]||0)+n);return{...s,bond:{...s.bond,p}}};
export const treatsLeft=(s,day)=>s.bond.day===day?Math.max(0,TREATS_DAY-s.bond.n):TREATS_DAY;
export function treat(s,id,t,day){if(!s.units[id]||!TREATS.some(x=>x.id===t)||!treatsLeft(s,day)||s.coins<TREAT_P||bondLv(s,id)>=BOND_MAX)return null;const fav=loves(id)===t,n=addBond({...s,coins:s.coins-TREAT_P},[id],fav?TREAT_FAV:TREAT_UP);return{fav,save:{...n,bond:{...n.bond,day,n:TREATS_DAY-treatsLeft(s,day)+1}}}}
// gifts wait until they are collected, all at once
export const bondDue=(s,id)=>bondLv(s,id)-(s.bond.got[id]||0);
export function takeBond(s,id){const a=s.bond.got[id]||0,b=bondLv(s,id);if(b<=a)return null;let n=s;const g={};for(let i=a+1;i<=b;i++){n=giveAll(n,BOND_GIFT[i]);for(const k in BOND_GIFT[i])g[k]=(g[k]||0)+BOND_GIFT[i][k]}return{g,save:{...n,bond:{...n.bond,got:{...n.bond.got,[id]:b}}}}}
// scenes open at levels 1, 3 and 5
export const BOND_SCENE=[1,3,5];
export const talksOf=(s,id)=>(BONDTALK[id]||[]).map((m,k)=>({id,k,t:m.t,lv:BOND_SCENE[k],open:bondLv(s,id)>=BOND_SCENE[k],read:s.bond.read.includes(id+k)}));
export const readTalk=(s,id,k)=>s.bond.read.includes(id+k)?s:{...s,bond:{...s.bond,read:[...s.bond.read,id+k]}};
export const bondNews=(s,id)=>bondDue(s,id)>0||talksOf(s,id).some(t=>t.open&&!t.read);
export function cleanBond(s,o){const b=s.bond,x=o.bond&&typeof o.bond==='object'?o.bond:{},n=(v,m)=>Number.isFinite(v)?Math.min(m,Math.max(0,Math.floor(v))):0;b.day=n(x.day,1e6);b.n=n(x.n,TREATS_DAY);for(const id in x.p||{})if(s.units[id])b.p[id]=n(x.p[id],BOND_AT[BOND_MAX]);for(const id in x.got||{})if(s.units[id])b.got[id]=Math.min(bondLv(s,id),n(x.got[id],BOND_MAX));b.read=(Array.isArray(x.read)?x.read:[]).filter((r,i,a)=>typeof r==='string'&&BONDTALK[r.slice(0,-1)]?.[+r.slice(-1)]&&a.indexOf(r)===i);return s}
