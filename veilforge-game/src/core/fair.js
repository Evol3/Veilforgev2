// The Longest Night: an event with a road of its own. The lamps on the mountain road have gone out, and somebody has to light them again.
// Lamps are lit by winning the fight beside them, and stay lit. Every night the wind puts three out, so there is something to do each day. Embers buy things in the event's shop.
// Enemies are always about as strong as your best five, so a new player and an old one can both finish it. src/view/fair.js draws it.
import {byId} from './data.js';
import {giveAll} from './life.js';
import {makeRng} from './gacha.js';
import {meetOf_} from './meets.js';
const utc=(y,m,d)=>Date.UTC(y,m-1,d)/864e5;
// from and to are the first and the last day
export const FAIR={id:'night26',n:'The Longest Night',from:utc(2026,12,23),to:utc(2027,1,10),wind:3};
export const fairOn=day=>day>=FAIR.from&&day<=FAIR.to,fairLeft=day=>FAIR.to-day+1;
// x along the road, y from -1 to 1. need: a node that has to be done first, wherever you come from
const fn=(id,kind,x,y,to,o={})=>({id,kind,x,y,to,...o});
export const FNODES=Object.fromEntries([fn('a0','talk',0,0,['a1']),fn('a1','lamp',1,0,['b2','c2'],{lv:0}),
 fn('b2','lamp',2,-1,['b3'],{lv:0}),fn('b3','find',3,-1,['a4'],{g:{gems:40,coins:300}}),fn('c2','lamp',2,1,['c3'],{lv:1}),fn('c3','key',3,1,['a4']),
 fn('a4','talk',4,0,['a5']),fn('a5','lamp',5,0,['b6','c6'],{lv:1}),
 fn('b6','lamp',6,-1,['b7'],{lv:1}),fn('b7','find',7,-1,['a9'],{g:{dust:200,coins:300}}),fn('c6','lamp',6,1,['c7'],{lv:2}),fn('c7','gate',7,1,['c8'],{need:'c3'}),fn('c8','find',8,1,['a9'],{g:{gems:120,shards:30}}),
 fn('a9','lamp',9,0,['a10'],{lv:2}),fn('a10','boss',10,0,['a11'],{lv:3}),fn('a11','talk',11,0,[])].map(n=>[n.id,n]));
for(const a of Object.values(FNODES))for(const b of a.to)if(!FNODES[b].to.includes(a.id))FNODES[b].back=[...(FNODES[b].back||[]),a.id];
export const nextTo=id=>[...FNODES[id].to,...(FNODES[id].back||[])];
export const LAMPS=Object.values(FNODES).filter(n=>n.kind==='lamp'||n.kind==='boss').map(n=>n.id);
export const EMB={first:60,again:30,boss:220,bossAgain:70,find:50},LAMP_GEMS=20,BOSS_GEMS=150;
export const freshFair=()=>({fair:{id:FAIR.id,at:'a0',done:[],out:[],day:0,emb:0,buy:{},pick:'',title:0}});
export const fdone=(s,id)=>s.fair.done.includes(id),flit=(s,id)=>fdone(s,id)&&!s.fair.out.includes(id);
export const litCount=s=>LAMPS.filter(id=>flit(s,id)).length;
export const fopen=(s,id)=>fdone(s,id)||id==='a0'||nextTo(id).some(x=>fdone(s,x));
// a new day: the wind takes some of the lit lamps. The great lamp at the end can go out too. After the event, left-over embers turn into coins
export function windFair(s,day){if(!fairOn(day)){return day>FAIR.to&&s.fair.emb?{...giveAll(s,{coins:s.fair.emb*3}),fair:{...s.fair,emb:0}}:s}if(day<=s.fair.day)return s;const f={...s.fair,day};if(s.fair.day){const r=makeRng(day*31),l=LAMPS.filter(id=>flit(s,id)).map(id=>[r(),id]).sort((a,b)=>a[0]-b[0]).slice(0,FAIR.wind).map(x=>x[1]);f.out=[...s.fair.out,...l]}return{...s,fair:f}}
export function fairPath(s,to){const was={[s.fair.at]:null},q=[s.fair.at];if(to===s.fair.at)return[];while(q.length){const a=q.shift();for(const b of nextTo(a)){if(b in was)continue;was[b]=a;if(b===to){const l=[];for(let x=b;x!==s.fair.at;x=was[x])l.unshift(x);return l}if(fdone(s,b))q.push(b)}}return null}
export const moveFair=(s,id)=>({...s,fair:{...s.fair,at:id}});
export const fairLv=s=>{const l=Object.values(s.units).map(u=>u.lv).sort((a,b)=>b-a).slice(0,5);return Math.max(2,Math.round(l.reduce((a,b)=>a+b,0)/l.length))};
const FSETS=[['foot','bolt','acol'],['wall','bolt','foot'],['pike','skulk','acol'],['brute','bolt','acol']];
export const FBOSS='Old Frost';
export function fairFight(s,id,day){const n=FNODES[id],L=Math.min(40,fairLv(s)+n.lv),few=Math.min(1,(Object.keys(s.units).length+1)/6),boss=n.kind==='boss',set=boss?['serg','wall','acol']:FSETS[(day+n.x+(n.y>0?1:0))%FSETS.length];return{army:'rime',foes:set.map(j=>['r'+j,L]),...(boss?{as:{rserg:FBOSS}}:{}),opts:{seams:1,mind:boss?2:1,hp:(boss?1.35:1)*few,atk:Math.max(.7,few),...(boss?{boss:true,bossRow:1,turns:['shell','call']}:{})}}}
// a won fight lights the lamp. First time pays more
export function lightLamp(s,id){const n=FNODES[id],boss=n.kind==='boss',first=!fdone(s,id);if(!first&&!s.fair.out.includes(id))return{save:s,emb:0,g:{}};const emb=boss?first?EMB.boss:EMB.bossAgain:first?EMB.first:EMB.again,g=first?{gems:boss?BOSS_GEMS:LAMP_GEMS}:{},o=giveAll(s,g);return{emb,g,first,save:{...o,fair:{...o.fair,emb:o.fair.emb+emb,done:first?[...o.fair.done,id]:o.fair.done,out:o.fair.out.filter(x=>x!==id)}}}}
// everything that isn't a fight. why it can't be opened, or what it gave
export function openFair(s,id){const n=FNODES[id];if(!n||fdone(s,id)||!fopen(s,id)||['lamp','boss'].includes(n.kind))return null;if(n.need&&!fdone(s,n.need))return null;const g=n.g||{},emb=n.kind==='find'?EMB.find:0,o=giveAll(s,g);return{g,emb,save:{...o,fair:{...o.fair,emb:o.fair.emb+emb,done:[...o.fair.done,id]}}}}
export const FSHOP=[{id:'title',n:'Title: Lamplighter',p:400,max:1},{id:'gems',g:{gems:100},p:120,max:5},{id:'brew',g:{brew:1},p:120,max:2},{id:'tok',g:{tok:5},p:150,max:2},{id:'shards',g:{shards:20},p:90,max:5},{id:'tea',g:{tea:1},p:40,max:5},{id:'dust',g:{dust:200},p:50,max:5},{id:'ore',g:{ore:80},p:50,max:5}];
export const fairStock=(s,x)=>x.max-(s.fair.buy[x.id]||0);
export function buyFair(s,id){const x=FSHOP.find(y=>y.id===id);if(!x||fairStock(s,x)<1||s.fair.emb<x.p)return null;const o=giveAll(s,x.g||{});return{...o,fair:{...o.fair,emb:o.fair.emb-x.p,title:x.id==='title'?1:o.fair.title,buy:{...o.fair.buy,[x.id]:(o.fair.buy[x.id]||0)+1}}}}
export const FTALK={
a0:meetOf_('snow','The Lamps Are Out',[['','It is the longest night of the year. Halfway up the mountain road, Akari is holding a lantern against the wind and counting under her breath.'],['wynn','Eight. All eight of them. They’ve never gone out before.'],['b','The lamps? I thought they were only for the festival.'],['wynn','They’re for the people walking home, Hoodie. There are three villages up there.'],['','Toma comes sliding down the road with snow up to his knees and half a map in his hand.'],['toma','There’s frost all over them. Not snow, frost. And there are soldiers beside the first one. White ones. They’re just standing there.']],
 'Ask what the soldiers want','Ask how to light a lamp',
 [['b','What are they waiting for?'],['toma','That’s the thing. I think they’re keeping the lamps out. One of them had his hand on the glass.']],
 [['b','How do you light one again?'],['wynn','A little oil, a little fire, and nobody hitting you while you do it. I can do the first two.']],
 [['wynn','I’ll carry the flame. You make sure I get there. If we start now, they’ll have light by morning.']]),
a4:meetOf_('snow','One Spare Lantern',[['','The road goes past a small stone hut. Smoke is coming from the chimney, and a row of children’s faces is pressed against the window.'],['toma','They were walking home when it got dark. Eleven of them! They’ve been in there since four o’clock.'],['wynn','Is anyone hurt?'],['toma','No. One of them bit me, but only because I said it was bedtime.'],['','Akari takes the spare lantern off her belt. She looks at the hut, and then she looks at the dark road going up.'],['wynn','I’ve only got one. Hoodie, where does it go?']],
 'Leave it with the children','Hang it on the road for whoever comes next',
 [['','He hangs it over the door of the hut. The whole window lights up, and somebody inside starts to sing, badly.'],['wynn','That’s the wrong song. That’s a summer song.'],['toma','Don’t tell them.']],
 [['','He hangs it on the bend, where the road is steepest. It isn’t much, but you can see it from a long way down.'],['wynn','Somebody will be glad of that tonight. They won’t even know who to thank.']],
 [['toma','Four more to go, and then the big one at the top. I drew it on the map already. Lit. For luck.']]),
a11:meetOf_('snow','Morning',[['','The great lamp catches slowly, and then all at once. Down the whole mountain, one after another, small gold lights answer it.'],['toma','You can see all of them from here. I can see the whole road!'],['','Where Old Frost stood, there is only a helmet in the snow. Akari picks it up and brushes the ice off it.'],['wynn','He was guarding the lamp. I think he’d forgotten what it was for.'],['b','Should we leave it here?'],['wynn','Put it beside the light. It’s warmer.']],
 'Stay until the sun comes up','Walk back down with the villagers',
 [['','They sit under the lamp and share one blanket and a flask of tea that tastes of lantern oil. Nobody says anything about the taste.'],['toma','This is a good one. I’m going to remember this one.']],
 [['','People come out of their doors all the way down. Someone gives them soup. Someone gives Toma a hat with ears.'],['toma','I’m never taking this off.']],
 [['wynn','The wind will be back tomorrow night. It always is. So will we, I suppose.','almost smiling']])};
export function cleanFair(s,o){const f=s.fair,x=o.fair;if(!x||x.id!==FAIR.id){if(x?.title)f.title=1;return s}const l=a=>(Array.isArray(a)?a:[]).filter((v,i,q)=>FNODES[v]&&q.indexOf(v)===i),n=(v,m)=>Number.isFinite(v)?Math.min(m,Math.max(0,Math.floor(v))):0;f.done=l(x.done);f.out=l(x.out).filter(id=>LAMPS.includes(id)&&f.done.includes(id));f.at=FNODES[x.at]&&fopen(s,x.at)?x.at:'a0';f.day=n(x.day,1e6);f.emb=n(x.emb,1e6);for(const y of FSHOP)if(x.buy?.[y.id])f.buy[y.id]=n(x.buy[y.id],y.max);f.pick=['0','1'].includes(x.pick)?x.pick:'';f.title=x.title?1:0;return s}
