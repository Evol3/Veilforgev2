// Writes down every sound a fight, the menus and a summon ask for, and says which don't exist: node e2e/heard.mjs
import {open} from './open.mjs';const{b,p,errs,adv}=await open(844,390),V=(f,a)=>p.evaluate(f,a);
await V(()=>__vf.SX.use());await p.waitForFunction(()=>__vf.SX.on&&!__vf.SX.busy,null,{timeout:60000});
await V(()=>{const s=__vf.SX,was=s.play.bind(s);window.heard=[];s.play=(k,...r)=>{const n=s.name(k),live=s.soon.filter(x=>__vf.A.ctx.currentTime-x[0]<.09).length;heard.push([n,s.n[n]?1:0,Math.round(performance.now()),live]);return was(k,...r)}});
const say=async t=>{const l=await V(()=>heard.splice(0));const m={};for(const[k,ok]of l)m[k+(ok?'':' (MISSING)')]=(m[k+(ok?'':' (MISSING)')]||0)+1;console.log('\n'+t+': '+Object.entries(m).map(([k,n])=>k+(n>1?' x'+n:'')).join(', '))};
await V(()=>{const s=__vf.S;s.gems=1e6;s.dust=1e6;s.ore=1e6;s.cleared=15;s.seen.seam=1;for(const id of['kael','aoi','ginka','nyxara','brine'])s.units[id]={lv:30,xp:0,star:0,n:9};s.squad=['kael','aoi','ginka','nyxara','brine'];__vf.S=s;__vf.UI.go('roster')});
for(const a of['menu','shut']){await V(a=>document.querySelector(`[data-a=${a}]`)?.click(),a);await p.waitForTimeout(200)}
await V(()=>__vf.ACT.det('aoi'));await p.waitForTimeout(300);await V(()=>__vf.ACT.train('aoi'));await V(()=>__vf.ACT.take());await V(()=>__vf.ACT.back());await say('Menus');
await V(()=>__vf.UI.battle('14'));await p.waitForFunction(()=>window.__vf.F.on,null,{timeout:30000});
const run=async s=>{for(let i=0;i<s/.05;i++){await adv(.05);await p.waitForTimeout(4);if(i%12===0)await V(()=>{const F=__vf.F;if(F.pick&&!F.ult){const a=F.actor;F.choose(['skill','strike'].find(t=>F.b.can(a,t)))}else if(F.ring||F.chg)F.tap?.()})}};
await run(14);await say('Fight');await V(()=>{const F=__vf.F,u=F.b.all.find(u=>u.id==='nyxara');u.en=100;u.st={};F.fire(u.k)});await run(14);await say('An ultimate');
await V(()=>{__vf.F.stop();__vf.ACT.leave();__vf.S.gems=1e6});console.log(errs);await b.close();
