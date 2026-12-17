// Pictures of the battle screen in its main states: node e2e/fightlook.mjs width height tag
import {open} from './open.mjs';import {bot} from './bot.mjs';const[w,h,tag]=[+process.argv[2]||844,+process.argv[3]||390,process.argv[4]||'f'];const{b,p,errs,adv,shot}=await open(w,h),V=(f,a)=>p.evaluate(f,a);
const till=async(f,n=400)=>{for(let i=0;i<n;i++){if(await V(f))return true;await adv(.05)}return false};
await V(()=>{const s=__vf.S;for(const u of __vf.UNITS.slice(0,17))s.units[u.id]={lv:20,xp:0,star:1,n:1};s.squad=['nyxara','kael','aoi','pell','brine'];s.story={at:60,seen:60,pick:{}};s.cleared=5;__vf.S=s;__vf.UI.battle('s37')});await p.waitForFunction(()=>__vf.F.on);
await till(()=>!!__vf.F.pick);await adv(.2);await shot(tag+'-1turn');
await V(()=>{const F=__vf.F,u=F.b.side(0);u[0].en=u[2].en=u[3].en=100;F.b.add(u[1],'burn',2,u[0]);F.b.add(u[1],'power',2);F.b.sp=5;u[4].hp*=.2;F.hud()});await till(()=>__vf.F.pick&&__vf.F.actor.id==='nyxara'||(__vf.F.pick&&(document.querySelector('[data-act=strike]').click(),false)));await adv(.2);await shot(tag+'-2ready');
// break an enemy to see the rush
await till(()=>!!__vf.F.pick);await V(()=>{const F=__vf.F,f=F.b.all.find(u=>u.k===F.target);f.hp=f.max=1e6;f.br=1;document.querySelector('[data-act=strike]').click()});await till(()=>document.getElementById('rsh').className==='on');await adv(.3);await shot(tag+'-3rush');await till(()=>__vf.F.ring);await adv(.25);await shot(tag+'-4rushtap');
// a parry
let hit=false;for(let i=0;i<600&&!hit;i++){const s=await V(()=>({pick:!!__vf.F.pick,r:__vf.F.ring&&!__vf.F.ring.res?__vf.F.ring.t:null,foe:__vf.F.actor?.side}));if(s.pick)await p.click('[data-act=strike]');if(s.r!=null&&s.foe===1&&s.r<.07){await p.mouse.click(w/2,h*.3);await adv(.12);hit=true;break}await adv(.04)}await shot(tag+'-5parry');
console.log(JSON.stringify(errs),hit);await b.close();
