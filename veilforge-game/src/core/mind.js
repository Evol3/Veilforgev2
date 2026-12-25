// How clever the enemy is, from 0 to 4. It climbs with the story, the tower and the depth of a run, so the same soldiers become a different fight.
// Everything a clever enemy does is shown before it happens (who it goes for, what it will use, which attack it expects), and every trick has an answer.
// 0 acts on impulse. 1 weighs its moves: finishes the weak, never heals the healthy. 2 works as a team: one shared target, weaken first and strike after.
// 3 learns: the same kind of attack three times running is expected and does less, and ultimates wait until your guard is down. 4 also covers a Broken friend and hides the beat of its blows.
export const READ_AT=3,READ_OFF=.7,FOCUS=[0,0,.6,.75,.85];
export const MINDS=[null,
{n:'They think now',t:'These enemies weigh every move. They finish off whoever is weak and heal only when it helps.',tip:'Look at the small face beside an enemy. Guard or heal that fighter before the blow lands.'},
{n:'They fight as a team',t:'They choose one of you together, weaken them first and strike after.',tip:'Bulwarks draw them away. Break the enemy who strikes last and the plan falls apart.'},
{n:'They learn from you',t:'Attack the same way three times running and they expect it: it does 30% less. Their ultimates wait until your guard is down.',tip:'Mix strikes and skills. Cutting a seam always gets through.'},
{n:'They hide the beat',t:'Masters slow a blow down and then let it go. They also cover each other when one is Broken.',tip:'Watch the ring, not the fighter. It still closes at the right moment.'}];
// what a chapter's enemies know. Leaders are one step ahead of their soldiers from chapter 4
export const mindOf=(ch,boss)=>Math.min(4,(ch<2?0:ch<4?1:ch<6?2:3)+(boss&&ch>3||ch>8?1:0));
export const tierMind=x=>Math.max(0,Math.min(4,Math.floor(x)));
// what one use of a move is worth to `a`. now is false when it is only a forecast for the badge over its head
const having_=(l,s)=>l.filter(u=>u.st[s]).length;
export function worth(b,a,type,o,t){const foes=b.side(0),mine=b.side(1),L=b.mind;let v=type==='strike'?.05:0;
  if(o.m){const each=f=>{const d=a.atk*o.m*(o.hits||1)*b.edge(a.el,f.el)*(a.st.power?1.25:1)*(a.st.weak?.75:1)*(f.st.mark?1.2:1)*(f.st.guard?.65:1)*100/(100+f.def*(1-(o.pierce||0))*(f.st.crack?.6:1)*.6),left=f.hp+f.sh;return Math.min(1.1,d/left)+(d>=left?.8:0)};
    v+=o.on==='one'?each(t):o.on==='all'?foes.reduce((x,f)=>x+each(f),0)*.85:foes.reduce((x,f)=>x+each(f),0)/foes.length;
    const after=L>1?b.queue.filter(u=>u.side&&u!==a&&u.aim===t.k).length:0;for(const[s,,c]of o.fx||[])if(!t.st[s])v+=c*(.1+(s==='crack'||s==='mark'?.16*after:0))}
  if(o.heal){const need=mine.reduce((x,u)=>x+1-u.hp/u.max,0)/mine.length;v+=need>.28?.35+need*1.4:0}
  if(o.shield&&!a.sh)v+=.3;if(o.sqShield)v+=.45*mine.filter(u=>!u.sh).length/mine.length;
  for(const[s]of o.self||[])if(!a.st[s])v+=.28;for(const[s]of o.sq||[])v+=.4*(1-having_(mine,s)/mine.length);
  if(!o.m&&L>3&&mine.some(u=>u.broken))v+=.6;return v}
// an ultimate is held back once if most of the squad is behind a guard or a shield
export const waits=(b,a)=>b.mind>2&&!a.held&&!a.ward&&(l=>l.filter(u=>u.st.guard||u.sh>u.max*.08).length*2>l.length)(b.side(0));
export function think(b,a,now=true){const foes=b.side(0);if(!foes.length)return{type:'strike',target:null};const t=foes.find(f=>f.k===a.aim)||foes.reduce((x,f)=>f.hp/f.max<x.hp/x.max?f:x);if(a.st.mute)return{type:'strike',target:t.k};
  if(a.en>=100&&!waits(b,a))return{type:b.can(a,'wind')?'wind':'ult',target:t.k};
  let best={type:'strike',v:worth(b,a,'strike',b.move(a,'strike'),t)};a.kit.s.forEach((o,i)=>{if(a.cds[i]>(now?0:1))return;const v=worth(b,a,'s'+i,o,t)+.02*i;if(v>best.v)best={type:'s'+i,v}});return{type:best.type,target:t.k}}
