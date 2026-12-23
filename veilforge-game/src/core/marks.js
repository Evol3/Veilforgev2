// Three stars on every battle of the two roads: win, lose nobody, and one that asks for a plan. A star is earned once and stays.
import {STAGES} from './data.js';
import {giveAll} from './life.js';
// the rounds a squad of the battle's own level needs, one number for each battle. Checked with the robot player, test/balance-play.mjs
export const FAST=[3,4,4,4,5,7,5,9,5,5,6,6,6,7,6,8],SAFE=.5;
// b is the finished battle
export const goalsOf=i=>[{t:'Win the battle',f:()=>true},{t:'Nobody falls',f:b=>b.all.every(u=>u.side||u.hp>0)},i%2?{t:`Everyone ends above ${SAFE*100}% health`,f:b=>b.all.every(u=>u.side||u.hp>u.max*SAFE)}:{t:`Win within ${FAST[i]} rounds`,f:b=>b.round<=FAST[i]}];
export const bitsOf=x=>[0,1,2].filter(k=>x>>k&1).length;
export const starsOf=s=>s.stars.reduce((a,x)=>a+bitsOf(x),0);
export const STAR_MAXES=STAGES.length*3;
export const STAR_GIFTS=[{at:6,g:{gems:150}},{at:12,g:{gems:200,ore:60}},{at:20,g:{gems:250,tea:2}},{at:28,g:{gems:300,dust:200}},{at:36,g:{gems:400,brew:1}},{at:STAR_MAXES,g:{gems:800,shards:150}}];
export function markStage(s,i,b){const had=s.stars[i]||0,now=goalsOf(i).reduce((a,g,k)=>a|(g.f(b)?1<<k:0),0),stars=s.stars.slice();stars[i]=had|now;return{had,now,save:{...s,stars}}}
export const starReady=s=>s.starGot<STAR_GIFTS.length&&starsOf(s)>=STAR_GIFTS[s.starGot].at;
export function takeStars(s){let n=s;while(starReady(n))n={...giveAll(n,STAR_GIFTS[n.starGot].g),starGot:n.starGot+1};return n===s?null:n}
export const freshMarks=()=>({stars:STAGES.map(()=>0),starGot:0});
// players from before stars keep the first one for every battle they have won
export function cleanMarks(s,o){s.stars=STAGES.map((_,i)=>{const v=o.stars?.[i];return(Number.isInteger(v)?v&7:0)|(i<s.cleared?1:0)});s.starGot=Number.isInteger(o.starGot)?Math.min(STAR_GIFTS.length,Math.max(0,o.starGot)):0;return s}
