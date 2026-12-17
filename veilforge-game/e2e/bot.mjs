// A robot player that only uses real clicks. skill 0 to 1 is how well it taps and charges.
export const bot=(p,adv,skill=.8)=>{const V=(f,a)=>p.evaluate(f,a),seen={acts:new Set(),films:new Set(),charged:0},shut=()=>V(()=>document.getElementById('modal').hidden);
 const click=async q=>{await p.waitForTimeout(0);await p.click(q,{timeout:8000})};
 // play until the fight is over and the result (or the next scene) is up
 const fight=async(max=9000)=>{await p.waitForFunction(()=>__vf.F.on,null,{timeout:30000});for(let i=0;i<max;i++){const s=await V(()=>{const F=__vf.F;return{m:document.body.dataset.m,on:F.on,pick:!!F.pick,chg:!!F.chg,ring:F.ring&&!F.ring.res?F.ring.t:null,film:F.ult?F.ult.id+(F.ult.mate?'+'+F.ult.mate:''):'',modal:!document.getElementById('modal').hidden}});if(s.modal||!s.on)return;if(s.film)seen.films.add(s.film);
   if(s.pick){const a=await V(()=>{const F=__vf.F,b=F.b,q=b.plan(F.actor);F.target=q.target;return q.type});seen.acts.add(a[0]==='s'?a:a.replace(/\d/,''));await click(`[data-act="${a}"]`);await adv(.02)}
   else if(s.chg){seen.charged++;for(let k=0;k<30&&await V(()=>!!__vf.F.chg);k++){if(Math.random()<skill){const o=await V(()=>{const e=document.querySelector('.orb');if(!e)return null;const r=e.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]});if(o)await p.mouse.click(...o)}await adv(.15)}}
   else if(s.ring!=null){if(s.ring<.06||Math.random()>skill&&s.ring<.2)await p.mouse.click(420,200);await adv(.04)}else await adv(s.film?.25:.08)}throw Error('fight never ended')};
 // read a scene to its end, answering any question with the first option
 const read=async()=>{for(let i=0;i<400;i++){const s=await V(()=>({on:__vf.VN.on,m:document.body.dataset.m,ask:!document.getElementById('vnq').hidden,modal:!document.getElementById('modal').hidden}));if(s.m!=='vn'||s.modal)return;if(!s.on){await p.waitForTimeout(30);continue}if(s.ask)await click('#vnq button');else await p.mouse.click(420,200);await adv(.05)}throw Error('scene never ended')};
 return{V,click,fight,read,seen,shut}};
