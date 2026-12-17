// Film strips of attacks: node e2e/attacks.mjs tag id:move[,id:move...]     move is strike, s0, s1, s2, or land (what is left of an ultimate on the field)
import {open} from './open.mjs';const tag=process.argv[2],L=process.argv[3].split(',').map(x=>x.split(':'));const{b,p,errs,adv,shot}=await open(844,390),V=(f,a)=>p.evaluate(f,a);
const till=async(f,n=400)=>{for(let i=0;i<n;i++){if(await V(f))return true;await adv(.05)}return false};const out=[];
for(const[id,mv]of L){await V(([id,mv])=>{const s=__vf.S;for(const u of __vf.UNITS)s.units[u.id]={lv:20,xp:0,star:1,n:1};s.squad=[id,...['aoi','pell','brine'].filter(x=>x!==id)].slice(0,3);s.story={at:60,seen:60,pick:{}};s.cards={};s.cleared=15;__vf.S=s;__vf.UI.battle('12')},[id,mv]);await p.waitForFunction(()=>__vf.F.on);
 for(let i=0;i<30;i++){await till(()=>!!__vf.F.pick);if(await V(id=>__vf.F.actor.id===id,id))break;await V(()=>{__vf.F.choose('strike')});await adv(.1)}
 await V(mv=>{const F=__vf.F;F.b.sp=5;for(const u of F.b.side(1))u.hp=u.max=9e5;F.hud();F.choose(mv)},mv);for(const[i,t]of[.36,.12,.08,.1,.14,.2].entries()){await adv(t);const n=`${tag}-${id}-${mv}-${i}`;await shot(n);out.push(n)}await V(()=>{__vf.F.stop();__vf.UI.go('home')});await adv(.3)}
console.log(JSON.stringify(errs));console.log(out.join(' '));await b.close();
