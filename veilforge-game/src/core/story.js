// The story: ten chapters of fifteen parts. The words come from book.js, which tools/story/import.py makes from docs/story/chapters in the repo.
// This file decides who you fight and what a part pays. A part with a fight has words before and after it; the rest are only read.
import {STORY_TURNS} from './turns.js';
import {byId,ARMIES,HOLD} from './data.js';
import {TUNE} from './tuning.js';
import {BOOK} from './book.js';
import {noteWords} from './words.js';
import {mindOf} from './mind.js';
// Raise this when the story is replaced by a different one. Small edits don't need it
export const STORY_V=2;
// chapter-part: [army, enemies, options, stand-ins]. foot pike wall bolt skulk acol serg brute are that army's soldiers, and a ! names somebody exactly.
// boss, survive with rounds (stay standing that long), hp multiplies health. Stand-ins: a villain with no sprites yet borrows a soldier's body and keeps their own name.
// A [BATTLE] in the chapters with no line here becomes three soldiers of the army it names, or of the chapter's army, so the writers can add fights on their own
const FIGHTS={
'1-3':['ash','!pell,!aoi','hp.9'],'1-7':['ash','!puck,skulk,skulk','hp.7'],'1-10':['ash','!brine,!pell','boss survive rounds5'],
'2-3':['rime','!ylva,foot,bolt'],'2-6':['oni','!lunette,!brine'],'2-12':['oni','!vorr,foot,pike','boss'],
'3-5':['void','!seraphine,!ivyne','hp1.3'],'3-8':['ash','!kael,!jin','boss'],'3-11':['void','!nyxara,skulk,acol','boss survive rounds6'],
'4-2':['ash','brute,wall,acol,!vbolt'],'4-8':['ash','!dren,!sable,serg,wall','boss survive rounds6'],
'5-3':['rime','!mira','boss hp1.7'],'5-7':['rime','pike,wall,brute,serg'],'5-10':['rime','brute,serg,acol','boss',{brute:'Winter Regent'}],
'6-2':['ash','!rook','boss hp1.6'],'6-5':['ash','foot,pike,bolt,skulk'],'6-7':['ash','serg,brute,acol,foot','boss'],
'7-3':['thorn','serg,bolt,acol,brute','boss',{serg:'Stag Chieftain'}],'7-9':['thorn','brute,acol,wall','boss hp1.2',{brute:'Ōhiru'}],
'8-5':['ash','serg,brute,wall,foot'],'8-7':['ash','!dren','boss hp1.8'],'8-13':['ash','serg,brute,wall,foot','survive rounds6 hp1.4'],
'9-4':['oni','foot,pike,bolt,wall'],'9-6':['oni','serg,skulk,bolt','boss hp1.2',{serg:'Storm-Taishō'}],'9-10':['void','!sable,wall,bolt','boss hp.85'],
'10-3':['ash','serg,!rpike,!ofoot,!tbrute'],'10-6':['ash','brute,acol,serg','boss survive rounds6 hp1.5',{brute:'Ashen Sovereign'}],'10-10':['ash','brute,!vbrute,!oserg,!racol','boss',{brute:'Ashen Sovereign'}]};
export const CH_ARMY={1:['ash'],2:['rime','oni'],3:['ash','void'],4:['ash','void'],5:['rime'],6:['ash'],7:['thorn'],8:['ash'],9:['oni','void'],10:['ash','rime','thorn','oni','void']};
// how the air looks in each place
const AIRS={siege:'ash',wreck:'',throne:'ash',undercroft:'',grove:'petal',icethrone:'snow',snow:'snow',dockn:'rain',storm:'rain',ashen:'ash',forest:'petal',festival:'petal',hollow:'void',moonwell:'void',tower:'void',forge:'ember',city:'ember',road:'ember',roof:'petal',alley:'ember',dockship:'',raid:'ember',hall:'',office:'',moonlake:''};
// Places painted for one part of the story. The scripts call them by the nearest general place, and this puts the right one there: [chapter, first part, last part, what the script says, the painting]. One that is not in AIRS is not painted yet and is left alone
export const PAINTINGS=[[1,5,5,'academy','roof'],[1,6,7,'forge','alley'],[1,9,12,'dockn','dockship'],[1,13,14,'academyn','raid'],[4,2,11,'academy','siege'],[5,1,3,'dock','wreck'],[5,9,14,'snow','icethrone'],[6,2,2,'tower','undercroft'],[6,3,3,'tower','undercroft'],[6,5,5,'tower','ashen'],[6,7,7,'city','undercroft'],[6,9,9,'tower','undercroft'],[7,1,1,'forge','undercroft'],[7,7,14,'forest','grove'],[7,15,15,'ashen','throne'],[8,1,1,'ashen','throne'],[8,3,4,'forge','undercroft'],[8,5,5,'forge','ashen'],[8,6,13,'ashen','throne'],[9,1,1,'forge','undercroft']].filter(x=>x[4]in AIRS);
const spot=(n,j,k)=>PAINTINGS.find(x=>x[0]===n&&j>=x[1]&&j<=x[2]&&x[3]===k)?.[4]||k;
// the hero's name belongs to the player
export const NAME={g:'Itsuki',f:'Hayase'};
export const tokens=(t,n)=>{const g=n?.g||NAME.g,f=n?.f||NAME.f;return t.replace(/\{binderFull\}/g,g+' '+f).replace(/\{binderFamily\}/g,f).replace(/\{binder\}/g,g)};
export const CHAPTERS=[],SCENES=[];
const PLAIN=['foot,pike,acol','bolt,skulk,foot','wall,foot,bolt','serg,foot,pike'];
{let place='city',k=0;for(const c of BOOK){CHAPTERS.push({n:c.n,title:c.t,place:c.p,about:c.s,from:SCENES.length,size:c.l.length});let m=0;const nf=c.l.filter(l=>l.b).length;for(const[j,l]of c.l.entries()){const i=SCENES.length,id=c.n+'-'+(j+1),b={i,ch:c.n,j,title:l.t,read:!l.b,pre:[],post:[],boss:false,foes:[],opts:{}};
  const at=spot(c.n,j+1,place);for(const[side,raw]of[['pre',l.a],['post',l.b||[]]]){let bell=0;for(let[w,t,q,how,cond]of raw){if(w==='*'){bell=t==='felt'?2:1;continue}if(w==='@'){place=t;t=spot(c.n,j+1,t);if(b[side].length||side==='post')b[side].push({at:t});else b.place=t;continue}if(w==='+'){b[side].push({show:t});continue}if(w==='?'){b[side].push({ask:t,opts:q.map((x,v)=>[String(v),x])});continue}
    const o={text:t};if(w==='#')o.win=1;else if(w==='~')o.hush=1;else if(w.includes(':'))[o.who,o.n]=w.split(':');else if(byId[w]&&!HOLD.includes(w))o.who=w;else if(w)o.n=w;if(cond)o.if=cond.split('=');if(q===1)o.in=1;if(q===2)o.hush=1;if(how)o.how=how;if(bell){o.bell=bell;bell=0}b[side].push(o)}
    // a bell at the very end rings with the last line
    if(bell){const z=b[side].findLast(x=>x.text);if(z)z.bell=bell}
    if(side==='pre'){b.place??=at;b.stage=spot(c.n,j+1,place)}}
  if(l.b){const F=FIGHTS[id]||[l.e||CH_ARMY[c.n][0],PLAIN[k%4]],[army,foes,o='',as={}]=F,A=ARMIES.find(a=>a.id===army),num=x=>+(o.match(new RegExp(x+'([\\d.]+)'))?.[1]||0),boss=/boss/.test(o),sur=/survive/.test(o),lv=Math.round(c.n===1?1+m/nf*6:c.n===10?35+m/nf*5:5+(c.n-2)*3.6+m/nf*4.2);
    b.army=army;b.boss=boss;b.foes=foes.split(',').map(f=>[f[0]==='!'?f.slice(1):A.p+f,lv]);b.as=Object.fromEntries(Object.entries(as).map(([x,y])=>[A.p+x,y]));b.opts={boss,...(mindOf(c.n,boss)?{mind:mindOf(c.n,boss)}:{}),...(k?{seams:1}:{}),...(boss&&c.n>2?{ward:1}:{}),hp:(num('hp')||1)*(boss?1.3:1)*(c.n===1?.8:1.2+c.n*.03),...(num('rounds')?{rounds:num('rounds'),survive:sur}:{}),...(boss?{bossRow:1}:{}),...(sur&&boss?{hp:((num('hp')||1)*1.6)*(c.n===1?1:1.2+c.n*.03)}:{})};if(TUNE.story[id])[b.opts.hp,b.opts.atk]=TUNE.story[id];if(STORY_TURNS[id])b.opts.turns=STORY_TURNS[id];b.gems=boss?200:100;b.xp=56+k*3;m++;k++}
  else{b.gems=25;b.xp=8+Math.round(i*.3)}
  b.air=AIRS[b.stage];SCENES.push(b)}}}
export const STORY_LEN=SCENES.length;
noteWords(SCENES);
// the lines of a scene for this player, given the choices they made
export const linesFor=(lines,pick)=>lines.filter(l=>!l.if||pick[l.if[0]]===l.if[1]);
// people and places in a scene, so their pictures can load before it starts
export const castOf=b=>[...new Set([...b.pre,...b.post].map(l=>l.who||l.show).filter(w=>w&&byId[w]))];
export const placesOf=b=>[...new Set([b.place,b.stage,...[...b.pre,...b.post].map(l=>l.at)].filter(Boolean))];
