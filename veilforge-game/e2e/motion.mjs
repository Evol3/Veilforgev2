// A fighter with a motion sheet in battle, frame by frame: node e2e/motion.mjs [id] [w h]. Writes strips to shots/motion-<id>-*.png
import {open} from './open.mjs';const id=process.argv[2]||'ginka',{b,p,errs,adv,shot}=await open(+process.argv[3]||844,+process.argv[4]||390),V=(f,a)=>p.evaluate(f,a);let bad=0;const ok=(n,v)=>{console.log(v?'ok  ':'FAIL',n);if(!v)bad++};
const till=async(f,a,n=500)=>{for(let i=0;i<n;i++){if(await V(f,a))return true;await adv(.04)}return false};
await V(id=>{const s=__vf.S;for(const u of __vf.UNITS)s.units[u.id]={lv:20,xp:0,star:1,n:1};s.squad=[id,'kael','aoi','pell','brine'];s.story={...s.story,at:60,seen:60};s.cleared=5;s.seen={...s.seen,seam:1};__vf.S=s;__vf.UI.battle('1')},id);await p.waitForFunction(()=>__vf.F.on);
const strip=async(name,imgs,x0=.3)=>{const out=await V(async([l,x0])=>{const c=document.createElement('canvas'),k=await Promise.all(l.map(u=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src=u}))),w=480,h=Math.round(w*k[0].height/k[0].width);c.width=w*4;c.height=h*6;const g=c.getContext('2d');k.forEach((im,i)=>g.drawImage(im,im.width*x0,im.height*.12,im.width*.6,im.height*.6,i%4*w,Math.floor(i/4)*h,w,h));return c.toDataURL('image/jpeg',.85)},[imgs,x0]);(await import('node:fs')).writeFileSync(`shots/motion-${id}-${name}.jpg`,Buffer.from(out.split(',')[1],'base64'))};
for(const[name,act]of[['strike','strike'],['skill','s0'],['help','s1']]){
 const go=await till(([id])=>{const F=__vf.F;if(!F.pick)return false;F.b.all.forEach(u=>{u.hp=u.max=1e6});F.b.sp=9;if(F.actor.id===id)return true;const q=document.querySelector('[data-act=strike]:not(:disabled)');q&&q.click();return false},[id]);ok('her turn for '+name,go);if(!go)break;
 await V(a=>{const F=__vf.F;F.b.sp=9;F.hud();F.choose(a)},act);const imgs=[];for(let i=0;i<24;i++){await adv(.055);const u=await V(()=>{if(__vf.F.ring&&__vf.F.ring.t<.05&&!__vf.F.ring.res)__vf.F.tap();__t+=1;__vf.loop(__t);return __vf.G.cv.toDataURL('image/jpeg',.8)});imgs.push(u)}
 await strip(name,imgs)}
// hit lightly, hit hard, knocked down, raised again
for(const name of['light','heavy','down','rise']){await till(()=>__vf.F.pick,0,200);
 await V(([id,name])=>{const F=__vf.F,d=F.b.all.find(u=>u.id===id),a=F.b.all.find(u=>u.side!==d.side&&u.hp>0);if(name==='rise'){d.hp=d.max;return}if(name==='down')d.hp=0;F.land(a,[{k:d.k,n:100,crit:name==='heavy',down:name==='down'}],{mv:{on:'one'},dir:d.side?1:-1,type:'strike',el:[1,.6,.3]})},[id,name]);
 const imgs=[];for(let i=0;i<24;i++){await adv(.055);imgs.push(await V(()=>{__t+=1;__vf.loop(__t);return __vf.G.cv.toDataURL('image/jpeg',.8)}))}await strip(name,imgs,0)}
ok('no errors '+errs.join(),!errs.length);await b.close();process.exitCode=bad?1:0;
