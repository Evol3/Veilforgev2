// Pictures of every signature scene at three moments: node e2e/sigs.mjs
import {open} from './open.mjs';const{b,p,errs,adv,shot}=await open(844,390),V=(f,a)=>p.evaluate(f,a),L=['nyxara','kael','seraphine','vorr','shirase','renka','sable'],only=process.argv[2]?.split(',')||L;
await V(()=>__vf.UI.battle('4'));await p.waitForFunction(()=>__vf.F.on);for(let i=0;i<60&&!await V(()=>__vf.F.pick);i++)await adv(.1);
for(const id of only){await V(async id=>{const f=['jin','mira','puck'];await Promise.all([__vf.needS([id,...f,'aoi','pell','wynn']),__vf.needF([id]),__vf.need([id]),__vf.needX([id])]);document.body.dataset.cut=1;__vf.F.ult=__vf.makeUlt({id,side:0},f,[id,'aoi','pell','wynn'],null,null,__vf.sigOf_(id));const U=__vf.F.ult,s=U.shots.find(s=>s.n==='sig');U.t=s.a;U.land=99},id);let at=0;for(const[i,t]of[[1,.5],[2,1.02],[3,1.4]]){while(at<t-.001){await adv(.04);at+=.04}await shot('sig-'+id+i)}}
console.log(JSON.stringify(errs));await b.close();
