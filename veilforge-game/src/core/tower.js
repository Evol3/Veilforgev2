// The Rift Tower: fifty floors, ten for each army. A floor pays once. It never resets, so there is always a next floor to try.
import {ARMIES,HOLD} from './data.js';
import {TOWER_TURNS} from './turns.js';
export const TOWER_LEN=50,FLOORS=10;
const ROWS=['foot foot','foot pike','wall bolt','skulk skulk foot','pike serg','bolt wall bolt','acol pike foot','skulk wall skulk','serg acol bolt','foot brute serg'];
const LATE={foot:'pike',bolt:'serg'};
export const armyOf=i=>ARMIES[Math.min(ARMIES.length-1,Math.floor(i/FLOORS))];
// Levels stop at 41, just over the player's own limit of 40. What the higher floors need beyond that is in tough
export function floorOf(i){const a=armyOf(i),k=i%FLOORS,t=Math.floor(i/FLOORS),boss=k===FLOORS-1,elite=k===4,lv=Math.round(3+i*.77),tough=(1+(2+i*1.32)*.05)/(1+(lv-1)*.05),jobs=ROWS[k].split(' ');
  // the army's commander guards the last floor of its ten, in place of the brute

  // each army stands deeper than the one before
  if(t&&jobs.length<3)jobs.push(['foot','skulk','bolt'][(i+t)%3]);if(t>1&&jobs.length<4)jobs.push(['foot','skulk','acol'][(i+t)%3]);
  return{i,army:a.id,boss,elite,name:`Floor ${i+1}`,foes:jobs.map(j=>[boss&&j==='brute'&&!HOLD.includes(a.boss)?a.boss:a.p+(t===3?LATE[j]||j:j),lv+(j==='brute'||j==='serg'?1:0)]),lead:boss&&!HOLD.includes(a.boss)?a.boss:a.p+(boss?'brute':jobs.includes('serg')?'serg':jobs[0]),opts:boss?{seams:1,mind:Math.min(4,t+1),hp:(.8+t*.17)*tough,atk:tough,boss:true,ward:1,turns:TOWER_TURNS[t]}:{seams:1,mind:Math.min(4,t+(elite?1:0)),hp:(1.15+t*.25)*tough,atk:tough},gems:boss?500:elite?150:60,ore:boss?120:elite?40:15,dust:boss?200:elite?80:30,tok:boss?10:0,brew:boss?1:0,xp:50+i*8}}
export function winFloor(s,i){const f=floorOf(i),first=s.tower===i;if(!first)return{save:s,first,f};return{first,f,save:{...s,tower:i+1,gems:s.gems+f.gems,ore:s.ore+f.ore,dust:s.dust+f.dust,tok:s.tok+f.tok,brew:(s.brew||0)+f.brew}}}
