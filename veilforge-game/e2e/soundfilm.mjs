// Films a fighter's moves and writes down every sound with its time, so tools/sounds/score.py can lay sounds under the film: node e2e/soundfilm.mjs <out folder> <fighter> [strike,s0,s1,ult]
import fs from 'fs';import{open}from'./open.mjs';const[,,OUT,id,mv='strike,s0,s1,ult']=process.argv,FPS=30;fs.mkdirSync(OUT+'/f',{recursive:true});
const{b,p,errs,adv}=await open(844,390),V=(f,a)=>p.evaluate(f,a);const till=async(f,a,n=600)=>{for(let i=0;i<n;i++){if(await V(f,a))return true;await adv(.05);await p.waitForTimeout(2)}return false};
await V(()=>{const s=__vf.SX;s.on=true;window.heard=[];s.play=(k,vol=1,max=0,skip=0,rate=1)=>{heard.push({k:s.name(k),asked:k,t:window.__t,vol,max,skip,rate});return true};s.duck=d=>heard.push({duck:d,t:window.__t})});
await V(id=>{const s=__vf.S;for(const u of __vf.UNITS)s.units[u.id]={lv:20,xp:0,star:1,n:1};s.squad=[id,...['aoi','pell','brine'].filter(x=>x!==id)].slice(0,3);s.story={at:60,seen:60,pick:{}};s.cards={};s.cleared=15;s.seen.seam=1;__vf.S=s;__vf.UI.battle('12')},id);await p.waitForFunction(()=>__vf.F.on);
let n=0;const log=[];
const film=async s=>{for(let i=0;i<s*FPS;i++){await adv(1/FPS);await p.waitForTimeout(3);const u=await V(()=>{window.__t+=.01;__vf.loop(window.__t);return __vf.G.cv.toDataURL('image/jpeg',.9)});fs.writeFileSync(`${OUT}/f/${String(n++).padStart(5,'0')}.jpg`,Buffer.from(u.split(',')[1],'base64'))}};
for(const m of mv.split(',')){for(let i=0;i<40;i++){if(!await till(()=>!!__vf.F.pick))throw Error('no turn');if(await V(id=>__vf.F.actor.id===id,id))break;await V(()=>__vf.F.choose('strike'));await adv(.1)}
 await V(()=>{const F=__vf.F;F.b.sp=5;for(const u of F.b.all){u.hp=u.max=9e5}F.hud();heard.length=0});await adv(.2);const from=n,t0=await V(()=>window.__t);
 await V(([m,id])=>{const F=__vf.F;if(m==='ult'){F.actor.en=100;F.fire(F.actor.k)}else F.choose(m)},[m,id]);
 if(m==='ult'){await till(()=>!!__vf.F.chg);for(let i=0;i<80&&await V(()=>!!__vf.F.chg);i++){await V(()=>__vf.F.press());await adv(.05)}await V(()=>{heard.length=0});const t1=await V(()=>window.__t);await film(9);log.push({m,from,frames:n-from,t0:t1,s:await V(()=>heard.splice(0))})}
 else{await film(2.6);log.push({m,from,frames:n-from,t0,s:await V(()=>heard.splice(0))})}}
fs.writeFileSync(OUT+'/log.json',JSON.stringify(log));for(const l of log)console.log(l.m,l.frames,l.s.map(x=>x.duck?'duck':`${((x.t-l.t0)/1000).toFixed(2)} ${x.k}${x.vol!==1?'*'+x.vol:''}`).join(' | '));console.log(errs.slice(0,5));await b.close();
