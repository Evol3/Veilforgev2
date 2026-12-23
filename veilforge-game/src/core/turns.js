// Bosses that change mid-fight. A boss starts plain, and takes up a new rule at 60% and again at 30% of its health.
// In a fight with a round limit it also changes when the rounds run on, so the change is seen even if its health is still high.
// One rule at a time: the new one replaces the old. A Broken boss waits until it is back on its feet, so a Break is never wasted.
// Every rule has an answer the player can find in the hand they already hold.
import {ELEMENTS} from './data.js';
export const TURN_AT=[.6,.3],TURN_ROUND=[.4,.7],THORN_M=.4,FRENZY_UP=1.3,SHELL=.5,DRAIN=1.5,CALL_HP=.35;
export const BTURNS={
mist:{n:'Hidden seam',t:'Its seam is hidden. A perfect tap on it shows the seam.',c:'#b9a7ff'},
thorn:{n:'Thorns',t:'It hits back when an attack misses its seam. Cut the seam or use an ultimate.',c:'#8fe06a'},
shift:{n:'New element',t:'Its element has changed. Look for the fighter who beats it now.',c:'#7fd4ff'},
frenzy:{n:'Frenzy',t:'It acts twice a round, but takes 30% more damage. Finish it quickly.',c:'#ff6a5c'},
shell:{n:'Stone skin',t:'It takes half damage until you Break it once.',c:'#e3c48a'},
drain:{n:'Blood hunger',t:'It heals when its blows land. A perfect block gives it nothing.',c:'#ff5f8f'},
call:{n:'Calls the fallen',t:'Its fallen soldiers stand up again with a third of their health.',c:'#ffb84d'}};
// the element that beats whatever used to beat this one. Storm and Void only have each other, so they swap
export const shiftEl=el=>{const by=e=>Object.keys(ELEMENTS).find(k=>ELEMENTS[k].beats===e),n=by(by(el));return n===el?ELEMENTS[el].beats:n};
// how many changes a boss should have made by now
export const turnsDue=(u,round,o)=>{let n=0;TURN_AT.forEach((at,i)=>{if(u.hp<=u.max*at||o.rounds&&round>Math.floor(o.rounds*TURN_ROUND[i]))n=i+1});return Math.min(n,o.turns.length)};
// which rules each story boss takes up. Chapter 1 has one change, to teach the idea
export const STORY_TURNS={'1-10':['thorn'],'2-12':['mist','call'],'3-8':['shell','frenzy'],'3-11':['mist','drain'],'4-8':['call','mist'],'5-3':['shell','thorn'],'5-10':['shell','call'],'6-2':['shift','frenzy'],'6-7':['call','thorn'],'7-3':['thorn','shift'],'7-9':['drain','shell'],'8-7':['mist','shift'],'9-6':['frenzy','shift'],'9-10':['mist','call'],'10-6':['shift','drain'],'10-10':['shell','frenzy']};
// the raid boss of the week, and the guardian of each tower army
export const RAID_TURNS=[['mist','shift'],['shift','drain'],['shell','mist'],['thorn','shell']],TOWER_TURNS=[['call','thorn'],['shell','call'],['thorn','frenzy'],['shift','drain'],['mist','frenzy']];
