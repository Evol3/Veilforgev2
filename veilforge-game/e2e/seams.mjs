// Pictures of seams, aims, the lesson and a story line: node e2e/seams.mjs width height tag
import {open} from './open.mjs';const[w,h,tag]=[+process.argv[2]||844,+process.argv[3]||390,process.argv[4]||'se'];const{b,p,errs,adv,shot}=await open(w,h),V=(f,a)=>p.evaluate(f,a);
const till=async(f,n=400)=>{for(let i=0;i<n;i++){if(await V(f))return true;await adv(.05)}console.log('never',f+'');return false};
await V(()=>{const s=__vf.S;for(const u of __vf.UNITS.slice(0,17))s.units[u.id]={lv:36,xp:0,star:1,n:1};s.squad=['nyxara','kael','aoi','pell','brine'];s.story={...s.story,at:60,seen:60};s.cleared=15;__vf.S=s;__vf.UI.battle('14')});await p.waitForFunction(()=>__vf.F.on);
await till(()=>!!document.querySelector('.smh'));await p.waitForTimeout(300);await shot(tag+'-1help');await p.click('#modal [data-a=shut]');await till(()=>!!__vf.F.pick);await adv(.3);await shot(tag+'-2turn');
for(let i=0;i<8;i++){if(await V(()=>!!document.querySelector('.hc.cuts')))break;await V(()=>{const F=__vf.F,l=F.b.side(1),i=l.findIndex(u=>u.k===F.target);F.aimAt(l[(i+1)%l.length].k)})}await shot(tag+'-3cuts');
await V(()=>{const F=__vf.F;(document.querySelector('.hc.cuts')||document.querySelector('[data-act=strike]')).click()});await till(()=>[...document.querySelectorAll('#nums .word')].some(e=>/Seam/.test(e.textContent)),200);await adv(.1);await shot(tag+'-4cut');
await till(()=>!!__vf.F.pick||!!__vf.F.ring);await V(()=>__vf.F.foe('e0'));await p.waitForTimeout(250);await shot(tag+'-5foe');await V(()=>{__vf.ACT.shut();__vf.ACT.leave()});
await V(()=>{__vf.S={...__vf.S,name:{g:'Itsuki',f:'Hayase'}};__vf.UI.fight('s2')});await till(()=>__vf.VN.on);for(let i=0;i<14&&!await V(()=>!!document.querySelector('#vnn small'));i++){await p.mouse.click(420,200);await adv(.1)}await adv(6);await p.waitForTimeout(300);await shot(tag+'-6story');
console.log(errs);await b.close();
